# 发布到 PyPI 指南

## ⚠️ 安全警告

**发布前必须确保不包含任何敏感信息！**

在发布之前，请仔细阅读 [SECURITY_CHECKLIST.md](SECURITY_CHECKLIST.md) 并完成安全检查。

## 📋 发布前准备

### 1. 安全检查（必须！）

```bash
# 运行安全检查脚本
python check_before_publish.py
```

如果检查不通过，**绝对不能发布**！

### 2. 更新个人信息

在以下文件中更新你的个人信息（使用占位符，不要包含真实敏感信息）：

- **pyproject.toml**:
  - `authors`: 你的名字和邮箱（可以使用 GitHub 提供的隐私邮箱）
  - `project.urls`: GitHub 仓库地址
  
- **markdown_pdf_converter/__init__.py**:
  - `__author__`: 你的名字
  - `__email__`: 你的邮箱

- **README.md**:
  - 所有的 `yourusername` 替换为你的 GitHub 用户名
  - 所有的 `your.email@example.com` 替换为你的邮箱

- **LICENSE**:
  - 更新版权信息（可选）

### 3. 注册 PyPI 账号

1. 访问 https://pypi.org/ 注册账号
2. 验证邮箱
3. 生成 API Token（推荐）:
   - 进入 Account Settings → API tokens
   - 点击 "Add API token"
   - 选择 Scope: "Entire account" 或特定项目
   - 复制 token（注意：token 只显示一次）

## 🚀 发布步骤

### 方法一：使用 twine（推荐）

#### 1. 安装必要工具

```bash
pip install build twine
```

#### 2. 安全检查（再次确认）

```bash
# 再次运行安全检查
python check_before_publish.py

# 如果检查失败，立即停止！
```

#### 3. 构建包

```bash
cd markdown-pdf-converter
python -m build
```

这会创建：
- `dist/markdown_pdf_converter-1.0.0-py3-none-any.whl`（wheel 文件）
- `dist/markdown_pdf_converter-1.0.0.tar.gz`（源码包）

#### 4. 检查包内容（重要！）

```bash
# 检查包元数据
twine check dist/*

# 查看将要发布的文件列表（安全检查）
tar -tzf dist/*.tar.gz | head -30

# 确认没有敏感文件被包含
```

确保没有错误，且没有敏感文件被意外包含。

#### 5. 上传到测试 PyPI（可选但推荐）

```bash
twine upload --repository testpypi dist/*
```

测试地址：https://test.pypi.org/project/markdown-pdf-converter/

#### 6. 上传到正式 PyPI

```bash
twine upload dist/*
```

系统会提示输入用户名和密码：
- 用户名：`__token__`
- 密码：你的 API Token

### 方法二：使用 setuptools

```bash
# 安装依赖
pip install setuptools wheel twine

# 构建
python setup.py sdist bdist_wheel

# 上传
twine upload dist/*
```

## ✅ 发布后验证

### 1. 检查 PyPI 页面

访问：https://pypi.org/project/markdown-pdf-converter/

确认：
- 版本号正确
- README 显示正常
- 元数据完整

### 2. 测试安装

```bash
# 创建虚拟环境测试
python -m venv test_env
source test_env/bin/activate  # Linux/Mac
test_env\Scripts\activate     # Windows

# 安装
pip install markdown-pdf-converter

# 测试
md2pdf --version
python -c "from markdown_pdf_converter import MarkdownToPDFConverter; print('OK')"
```

### 3. 测试功能

```bash
# 创建测试文件
echo "# Test\n\nHello World" > test.md

# 转换
md2pdf test.md

# 检查输出
ls -la test.pdf
```

## 🔄 更新版本

### 1. 修改版本号

更新以下文件中的版本号：

- `pyproject.toml`: `version = "1.0.1"`
- `markdown_pdf_converter/__init__.py`: `__version__ = "1.0.1"`
- `markdown_pdf_converter/cli.py`: 更新 version 参数

### 2. 更新 CHANGELOG（可选）

创建 `CHANGELOG.md` 记录更新内容：

```markdown
# Changelog

## 1.0.1 (2024-01-15)
- 修复了 xxx bug
- 添加了 xxx 功能

## 1.0.0 (2024-01-01)
- 初始版本发布
```

### 3. 重新构建和上传

```bash
# 清理旧构建
rm -rf dist/ build/ *.egg-info

# 重新构建
python -m build

# 上传新版本
twine upload dist/*
```

## 🐛 常见问题

### 1. 上传失败：文件已存在

**错误信息**：`File already exists`

**解决**：PyPI 不允许重复上传相同版本。需要：
- 更新版本号后重新上传
- 或先删除旧版本（不推荐）

### 2. 构建失败：缺少依赖

**错误信息**：`No module named 'build'`

**解决**：
```bash
pip install build twine
```

### 3. 认证失败

**错误信息**：`HTTPError: 403 Forbidden`

**解决**：
- 检查 API Token 是否正确
- 确认 token 有上传权限
- 用户名必须是 `__token__`

### 4. README 格式错误

**错误信息**：`long_description_content_type` 相关错误

**解决**：确保 `pyproject.toml` 中有：
```toml
readme = "README.md"
```

### 5. 中文字体问题

如果用户报告中文显示问题，建议：
- 在文档中说明需要安装中文字体
- 提供自定义字体的示例代码

## 📚 相关链接

- PyPI: https://pypi.org/
- Test PyPI: https://test.pypi.org/
- Python Packaging Guide: https://packaging.python.org/
- Twine 文档: https://twine.readthedocs.io/

## 📝 发布清单

### 🔒 安全检查（必须）
- [ ] 阅读 [SECURITY_CHECKLIST.md](SECURITY_CHECKLIST.md)
- [ ] 运行安全检查脚本：`python check_before_publish.py`
- [ ] 确认没有敏感文件（.env, secrets, keys 等）
- [ ] 检查 .gitignore 配置正确
- [ ] 手动检查打包文件列表

### 📦 发布准备
- [ ] 更新个人信息（使用占位符，不含敏感信息）
- [ ] 更新版本号
- [ ] 更新 CHANGELOG
- [ ] 运行测试：`pytest`

### 🚀 构建和发布
- [ ] 构建包：`python -m build`
- [ ] 再次运行安全检查：`python check_before_publish.py`
- [ ] 检查包内容：`twine check dist/*` 和 `tar -tzf dist/*.tar.gz`
- [ ] 上传到 Test PyPI（可选）
- [ ] 上传到 PyPI：`twine upload dist/*`
- [ ] 验证 PyPI 页面
- [ ] 测试安装：`pip install markdown-pdf-converter`
- [ ] 打 Git 标签：`git tag v1.0.0`
- [ ] 推送标签：`git push origin v1.0.0`

### 📝 记录发布（可选但推荐）
- [ ] 记录到本地库：
  ```bash
  python ~/eclipse-workspace/github/Resume/pypi-lib-manager/add_pypi_lib.py \
    -n markdown-pdf-converter \
    -v 1.0.0 \
    -d "Markdown转PDF工具，支持中文和代码块智能换行" \
    -i "pip install markdown-pdf-converter" \
    -u "md2pdf input.md -o output.pdf"
  ```

---

**祝发布顺利！** 🎉
