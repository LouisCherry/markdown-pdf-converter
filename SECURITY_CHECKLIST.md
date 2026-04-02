# 发布前安全检查清单

## ⚠️ 重要提醒

在发布到 PyPI 之前，必须确保不包含任何敏感信息！

## 🔍 敏感信息类型

### 绝对禁止包含的信息：
- [ ] **API Keys** - 任何服务的 API 密钥
- [ ] **密码** - 数据库密码、服务密码等
- [ ] **私钥** - SSH 密钥、SSL 证书等
- [ ] **Token** - 访问令牌、JWT 等
- [ ] **个人身份信息** - 真实姓名、身份证号、地址等
- [ ] **内部网络信息** - IP 地址、内网域名等
- [ ] **公司敏感信息** - 商业机密、内部文档等

### 需要检查的文件类型：
- [ ] `.env` 文件
- [ ] 配置文件（config.ini, settings.py 等）
- [ ] 日志文件（*.log）
- [ ] 数据库文件（*.db, *.sqlite）
- [ ] 临时文件（*.tmp, *.temp）
- [ ] IDE 配置文件（.idea/, .vscode/）
- [ ] 虚拟环境目录（venv/, env/）
- [ ] 缓存文件（__pycache__/）

## ✅ 发布前检查步骤

### 1. 检查代码中的敏感信息

```bash
# 搜索可能的敏感信息模式
grep -r "password" --include="*.py" .
grep -r "secret" --include="*.py" .
grep -r "api_key" --include="*.py" .
grep -r "token" --include="*.py" .
grep -r "private_key" --include="*.py" .
```

### 2. 检查配置文件

```bash
# 检查是否有配置文件包含真实数据
find . -name "*.ini" -o -name "*.conf" -o -name "*.cfg" -o -name ".env*"
```

### 3. 检查将要打包的文件

```bash
# 查看将要被打包的文件
python -m build --sdist
tar -tzf dist/*.tar.gz | head -50
```

### 4. 使用检查脚本

```bash
python check_before_publish.py
```

## 🛡️ 预防措施

### 1. 使用 .gitignore

确保 `.gitignore` 包含以下内容：

```gitignore
# 敏感信息
.env
.env.local
.env.*.local
secrets.json
config.local.py
*.key
*.pem
*.p12

# 虚拟环境
venv/
env/
ENV/

# IDE
.idea/
.vscode/
*.swp

# 缓存
__pycache__/
*.pyc

# 日志
*.log

# 数据库
*.db
*.sqlite
```

### 2. 使用环境变量

不要在代码中硬编码敏感信息：

```python
# ❌ 错误
API_KEY = "sk-1234567890abcdef"

# ✅ 正确
import os
API_KEY = os.environ.get("API_KEY")
```

### 3. 使用配置文件模板

提供配置文件模板而不是真实配置：

```python
# config.template.py
API_KEY = "your_api_key_here"
DATABASE_URL = "your_database_url_here"
```

## 🚨 如果发现敏感信息

### 立即采取的措施：

1. **不要惊慌**
2. **不要提交到版本控制**
3. **从代码中删除敏感信息**
4. **如果已提交，需要轮换（revoke）相关凭证**
5. **清理 Git 历史（如果已推送）**

### 清理 Git 历史的命令：

```bash
# 从 Git 历史中完全删除文件
git filter-branch --force --index-filter \
'git rm --cached --ignore-unmatch 文件名' \
--prune-empty --tag-name-filter cat -- --all

# 强制推送
git push origin --force --all
```

## 📋 最终检查清单

发布前必须确认：

- [ ] 代码中不包含任何密码或密钥
- [ ] 不包含个人敏感信息
- [ ] 不包含公司内部信息
- [ ] `.gitignore` 配置正确
- [ ] 运行了检查脚本且通过
- [ ] 检查了将要打包的文件列表
- [ ] 在干净的环境中测试安装

## 📞 需要帮助？

如果发现敏感信息或不确定是否安全，请寻求专业帮助！

---

**记住：安全永远是第一位的！** 🔒
