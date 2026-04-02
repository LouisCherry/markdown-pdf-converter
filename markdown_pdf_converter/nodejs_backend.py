#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Node.js markdown-pdf 后端包装器
使用 Node.js 的 markdown-pdf 库进行实际的 PDF 转换
"""

import os
import sys
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Optional, Dict, Any


class NodeJSMarkdownPDF:
    """使用 Node.js markdown-pdf 进行转换"""
    
    def __init__(self):
        self.node_script_path = Path(__file__).parent / "js_backend" / "md_to_pdf.js"
        
    def _check_nodejs(self) -> bool:
        """检查 Node.js 是否已安装"""
        try:
            subprocess.run(["node", "--version"], capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def _check_markdown_pdf(self) -> bool:
        """检查 markdown-pdf 是否已安装（全局或本地）"""
        # 检查全局安装
        try:
            result = subprocess.run(
                ["npm", "list", "-g", "markdown-pdf"],
                capture_output=True,
                text=True
            )
            if "markdown-pdf" in result.stdout:
                return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass
        
        # 检查本地安装（在包目录下）
        package_dir = Path(__file__).parent.parent
        local_node_modules = package_dir / "node_modules" / "markdown-pdf"
        if local_node_modules.exists():
            return True
            
        return False
    
    def _get_node_path(self) -> str:
        """获取 Node.js 模块路径（全局或本地）"""
        # 优先使用本地安装的模块
        package_dir = Path(__file__).parent.parent
        local_node_modules = package_dir / "node_modules"
        if (local_node_modules / "markdown-pdf").exists():
            return str(local_node_modules)
        
        # 否则使用全局模块
        return ""
    
    def _install_dependencies(self) -> bool:
        """安装必要的依赖到本地目录"""
        print("正在安装 Node.js 依赖...")
        try:
            package_dir = Path(__file__).parent.parent
            # 安装 markdown-pdf 到本地目录
            subprocess.run(
                ["npm", "install", "markdown-pdf"],
                cwd=str(package_dir),
                capture_output=True,
                check=True
            )
            return True
        except subprocess.CalledProcessError as e:
            print(f"安装依赖失败: {e}")
            return False
    
    def convert(self, input_path: str, output_path: str, options: Dict[str, Any] = None) -> bool:
        """
        将 Markdown 转换为 PDF
        
        Args:
            input_path: 输入 Markdown 文件路径
            output_path: 输出 PDF 文件路径
            options: 转换选项
            
        Returns:
            是否成功
        """
        # 检查 Node.js
        if not self._check_nodejs():
            print("❌ 错误：未安装 Node.js")
            print("请访问 https://nodejs.org/ 下载并安装 Node.js")
            return False
        
        # 检查并安装依赖
        if not self._check_markdown_pdf():
            print("⚠️ 未安装 markdown-pdf，正在安装...")
            if not self._install_dependencies():
                return False
        
        # 确保输出目录存在
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 构建命令
        cmd = [
            "node",
            "-e",
            self._generate_node_script(input_path, output_path, options or {})
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120  # 2分钟超时
            )
            
            if result.returncode == 0:
                print(f"✅ 转换成功: {output_path}")
                return True
            else:
                print(f"❌ 转换失败: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print("❌ 转换超时")
            return False
        except Exception as e:
            print(f"❌ 转换出错: {e}")
            return False
    
    def _generate_node_script(self, input_path: str, output_path: str, options: Dict[str, Any]) -> str:
        """生成 Node.js 脚本"""
        # 转义路径中的反斜杠
        input_path = input_path.replace("\\", "\\\\")
        output_path = output_path.replace("\\", "\\\\")
        
        # 获取样式选项
        paper_format = options.get('paper_format', 'A4')
        paper_orientation = options.get('paper_orientation', 'portrait')
        paper_border = options.get('paper_border', '2cm')
        render_delay = options.get('render_delay', 1000)
        
        # 获取模块路径
        node_path = self._get_node_path()
        require_path = "markdown-pdf"
        if node_path:
            # 使用本地模块
            require_path = node_path.replace("\\", "/") + "/markdown-pdf"
        
        script = f'''
const markdownpdf = require("{require_path}");
const path = require("path");

const inputPath = "{input_path}";
const outputPath = "{output_path}";

const options = {{
    paperFormat: "{paper_format}",
    paperOrientation: "{paper_orientation}",
    paperBorder: "{paper_border}",
    renderDelay: {render_delay},
    remarkable: {{
        html: true,
        breaks: true,
        xhtmlOut: false
    }}
}};

markdownpdf(options)
    .from(inputPath)
    .to(outputPath, function () {{
        console.log("PDF created successfully");
    }});
'''
        return script


def convert_with_nodejs(input_path: str, output_path: str, **options) -> bool:
    """
    使用 Node.js 后端转换 Markdown 到 PDF
    
    Args:
        input_path: 输入 Markdown 文件路径
        output_path: 输出 PDF 文件路径
        **options: 转换选项
        
    Returns:
        是否成功
    """
    converter = NodeJSMarkdownPDF()
    return converter.convert(input_path, output_path, options)
