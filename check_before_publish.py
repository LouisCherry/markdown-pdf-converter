#!/usr/bin/env python3
"""
发布前安全检查脚本
检查是否包含敏感信息
"""

import os
import re
import sys
from pathlib import Path


class SecurityChecker:
    """安全检查器"""
    
    # 敏感信息模式
    SENSITIVE_PATTERNS = {
        'api_key': [
            r'api[_-]?key\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
            r'apikey\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
        ],
        'password': [
            r'password\s*[=:]\s*["\'][^"\']{8,}["\']',
            r'passwd\s*[=:]\s*["\'][^"\']{8,}["\']',
            r'pwd\s*[=:]\s*["\'][^"\']{8,}["\']',
        ],
        'secret': [
            r'secret[_-]?key\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
            r'client[_-]?secret\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
        ],
        'token': [
            r'token\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
            r'access[_-]?token\s*[=:]\s*["\'][a-zA-Z0-9_\-]{20,}["\']',
        ],
        'private_key': [
            r'private[_-]?key',
            r'ssh[_-]?key',
            r'BEGIN\s+(RSA|DSA|EC|OPENSSH)\s+PRIVATE\s+KEY',
        ],
    }
    
    # 需要跳过的目录
    SKIP_DIRS = {
        '.git', '__pycache__', 'venv', 'env', '.venv', '.env',
        'node_modules', '.idea', '.vscode', 'dist', 'build',
        '*.egg-info', '.pytest_cache', '.mypy_cache'
    }
    
    # 需要检查的文件扩展名
    CHECK_EXTENSIONS = {'.py', '.toml', '.cfg', '.ini', '.json'}
    
    # 跳过的文件名模式（文档、示例等）
    SKIP_PATTERNS = {
        'SECURITY', 'CHECKLIST', 'PUBLISH', 'README', 'CHANGELOG',
        'LICENSE', 'CONTRIBUTING', 'CODE_OF_CONDUCT'
    }
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path).resolve()
        self.issues = []
        
    def check_file(self, file_path: Path) -> list:
        """检查单个文件"""
        issues = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
        except Exception as e:
            return [(str(file_path), 0, f"无法读取文件: {e}")]
        
        for line_num, line in enumerate(lines, 1):
            for pattern_name, patterns in self.SENSITIVE_PATTERNS.items():
                for pattern in patterns:
                    if re.search(pattern, line, re.IGNORECASE):
                        # 排除注释和示例
                        stripped = line.strip()
                        if stripped.startswith('#') or stripped.startswith('//'):
                            continue
                        if 'example' in line.lower() or 'placeholder' in line.lower():
                            continue
                        if 'your_' in line.lower() or 'xxx' in line.lower():
                            continue
                            
                        issues.append((
                            str(file_path.relative_to(self.project_path)),
                            line_num,
                            f"发现可能的 {pattern_name}: {line.strip()[:80]}"
                        ))
        
        return issues
    
    def check_sensitive_files(self) -> list:
        """检查敏感文件是否存在"""
        sensitive_files = [
            '.env', '.env.local', '.env.production',
            'secrets.json', 'secrets.yaml', 'secrets.yml',
            '*.key', '*.pem', '*.p12', '*.pfx',
            'id_rsa', 'id_dsa', 'id_ecdsa', 'id_ed25519',
        ]
        
        issues = []
        for pattern in sensitive_files:
            matches = list(self.project_path.rglob(pattern))
            for match in matches:
                # 跳过 .gitignore 中应该忽略的文件
                if any(skip in str(match) for skip in self.SKIP_DIRS):
                    continue
                issues.append((
                    str(match.relative_to(self.project_path)),
                    0,
                    f"发现敏感文件: {match.name}"
                ))
        
        return issues
    
    def run_check(self) -> bool:
        """运行完整检查"""
        print("🔍 开始安全检查...\n")
        
        # 检查敏感文件
        print("📁 检查敏感文件...")
        file_issues = self.check_sensitive_files()
        self.issues.extend(file_issues)
        
        if file_issues:
            for issue in file_issues:
                print(f"  ⚠️  {issue[0]}: {issue[2]}")
        else:
            print("  ✅ 未发现敏感文件")
        
        print()
        
        # 检查代码文件
        print("📝 检查代码文件...")
        checked_files = 0
        
        for file_path in self.project_path.rglob('*'):
            # 跳过目录
            if file_path.is_dir():
                continue
            
            # 跳过不需要检查的目录
            if any(skip in str(file_path) for skip in self.SKIP_DIRS):
                continue
            
            # 只检查特定扩展名
            if file_path.suffix not in self.CHECK_EXTENSIONS:
                continue
            
            # 跳过文档和示例文件
            if 'example' in file_path.name.lower():
                continue
            if any(pattern in file_path.name.upper() for pattern in self.SKIP_PATTERNS):
                continue
            
            checked_files += 1
            file_issues = self.check_file(file_path)
            self.issues.extend(file_issues)
            
            if file_issues:
                for issue in file_issues:
                    print(f"  ⚠️  {issue[0]}:{issue[1]} - {issue[2][:100]}")
        
        print(f"  ✅ 已检查 {checked_files} 个文件")
        print()
        
        # 检查 .gitignore
        print("🔒 检查 .gitignore...")
        gitignore_path = self.project_path / '.gitignore'
        if gitignore_path.exists():
            with open(gitignore_path, 'r') as f:
                content = f.read()
            
            required_patterns = ['.env', 'venv/', '__pycache__/']
            missing = []
            for pattern in required_patterns:
                if pattern not in content:
                    missing.append(pattern)
            
            if missing:
                print(f"  ⚠️  .gitignore 缺少: {', '.join(missing)}")
                self.issues.append(('.gitignore', 0, f"缺少必要规则: {missing}"))
            else:
                print("  ✅ .gitignore 配置正确")
        else:
            print("  ❌ 缺少 .gitignore 文件")
            self.issues.append(('.gitignore', 0, "文件不存在"))
        
        print()
        
        return len(self.issues) == 0
    
    def print_summary(self):
        """打印检查摘要"""
        print("=" * 60)
        print("📊 检查摘要")
        print("=" * 60)
        
        if not self.issues:
            print("\n✅ 所有检查通过！可以安全发布。\n")
            return True
        else:
            print(f"\n❌ 发现 {len(self.issues)} 个潜在问题:\n")
            for issue in self.issues:
                print(f"  • {issue[0]}:{issue[1]} - {issue[2][:80]}")
            print("\n⚠️  请解决以上问题后再发布！\n")
            return False


def main():
    """主函数"""
    print("=" * 60)
    print("🔐 PyPI 发布前安全检查")
    print("=" * 60)
    print()
    
    checker = SecurityChecker()
    is_safe = checker.run_check()
    can_publish = checker.print_summary()
    
    if not can_publish:
        print("🛑 发布已阻止，请先修复安全问题！")
        sys.exit(1)
    else:
        print("🚀 检查通过，可以安全发布到 PyPI！")
        sys.exit(0)


if __name__ == "__main__":
    main()
