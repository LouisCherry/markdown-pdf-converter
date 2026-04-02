# Markdown PDF Converter

[![PyPI version](https://badge.fury.io/py/markdown-pdf-converter.svg)](https://badge.fury.io/py/markdown-pdf-converter)
[![Python version](https://img.shields.io/pypi/pyversions/markdown-pdf-converter.svg)](https://pypi.org/project/markdown-pdf-converter/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A Python library to convert Markdown files to PDF using the open-source Node.js library [markdown-pdf](https://github.com/alanshaw/markdown-pdf).

## ✨ Features

- 📝 **Markdown to PDF**: Convert Markdown files to beautifully formatted PDF documents
- 🇨🇳 **Chinese Support**: Full support for Chinese characters via HTML5 rendering
- 💻 **Code Highlighting**: Automatic syntax highlighting for code blocks
- 🎨 **Customizable Styles**: Support for custom CSS and HTML templates
- 🔧 **Flexible Configuration**: Paper size, orientation, margins, and more
- 🚀 **Command Line Interface**: Easy-to-use CLI for quick conversions
- 📦 **Pure Python Wrapper**: No Python dependencies, uses Node.js backend

## 📋 Prerequisites

Before using this library, you need to install:

1. **Node.js** (v12 or higher)
   - Download from: https://nodejs.org/
   - Verify: `node --version`

2. **markdown-pdf** (Node.js package)
   ```bash
   npm install -g markdown-pdf
   ```

## 📦 Installation

```bash
pip install markdown-pdf-converter
```

### Development Installation

```bash
git clone https://github.com/yourusername/markdown-pdf-converter.git
cd markdown-pdf-converter
pip install -e ".[dev]"
```

## 🚀 Quick Start

### Command Line Usage

```bash
# Basic conversion
md2pdf input.md

# Specify output file
md2pdf input.md -o output.pdf

# Use compact style for dense content
md2pdf input.md --style compact

# Custom paper format and orientation
md2pdf input.md --format A3 --orientation landscape

# Set custom border
md2pdf input.md --border 1cm
```

### Python API Usage

```python
from markdown_pdf_converter import MarkdownToPDFConverter
from markdown_pdf_converter.styles import PDFStyles

# Basic usage
converter = MarkdownToPDFConverter()
converter.convert("input.md", "output.pdf")

# With custom options
converter = MarkdownToPDFConverter()
converter.convert(
    "input.md",
    "output.pdf",
    paper_format="A4",
    paper_orientation="portrait",
    paper_border="2cm",
    render_delay=1000
)

# Use preset styles
converter = MarkdownToPDFConverter()
converter.convert("input.md", "output.pdf", **PDFStyles.compact().to_dict())
```

## 📖 Supported Markdown Features

All features supported by [markdown-pdf](https://github.com/alanshaw/markdown-pdf):

- ✅ Headers (H1, H2, H3, etc.)
- ✅ Bold and italic text
- ✅ Lists (ordered and unordered)
- ✅ Code blocks with syntax highlighting
- ✅ Inline code
- ✅ Blockquotes
- ✅ Links
- ✅ Images
- ✅ Tables
- ✅ Horizontal rules
- ✅ HTML content

## 🎨 Style Presets

### Default Style
Standard formatting suitable for most documents.

```python
from markdown_pdf_converter.styles import PDFStyles
styles = PDFStyles.default()
```

### Compact Style
Optimized for dense content like technical documentation.

```python
from markdown_pdf_converter.styles import PDFStyles
styles = PDFStyles.compact()
```

### Large Print Style
Enhanced readability with larger fonts.

```python
from markdown_pdf_converter.styles import PDFStyles
styles = PDFStyles.large_print()
```

## 🔧 Configuration Options

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `paper_format` | str | "A4" | Paper size: A3, A4, A5, Legal, Letter, Tabloid |
| `paper_orientation` | str | "portrait" | Orientation: portrait, landscape |
| `paper_border` | str | "2cm" | Page border (e.g., '2cm', '1in', '20mm') |
| `render_delay` | int | 1000 | Delay in ms before rendering |
| `load_timeout` | int | 10000 | Timeout in ms for page loading |

## 🌐 How It Works

This library is a Python wrapper around the Node.js library `markdown-pdf`:

```
Markdown → Node.js markdown-pdf → HTML5 → PhantomJS → PDF
```

The Node.js library:
1. Parses Markdown using Remarkable
2. Converts to HTML with HTML5 Boilerplate styling
3. Renders using PhantomJS
4. Outputs high-quality PDF

## 🧪 Testing

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=markdown_pdf_converter

# Run linting
black markdown_pdf_converter/
flake8 markdown_pdf_converter/
```

## 📁 Project Structure

```
markdown-pdf-converter/
├── markdown_pdf_converter/     # Main package
│   ├── __init__.py
│   ├── converter.py           # Core conversion logic
│   ├── nodejs_backend.py      # Node.js wrapper
│   ├── styles.py              # Style configuration
│   └── cli.py                 # Command line interface
├── tests/                      # Test files
├── examples/                   # Example files
├── pyproject.toml             # Package configuration
├── README.md                  # This file
└── LICENSE                    # MIT License
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built on top of [markdown-pdf](https://github.com/alanshaw/markdown-pdf) by Alan Shaw
- Uses [PhantomJS](http://phantomjs.org/) for PDF generation
- Styled with [HTML5 Boilerplate](https://html5boilerplate.com/)

## 🐛 Issues

If you encounter any issues or have suggestions, please [open an issue](https://github.com/yourusername/markdown-pdf-converter/issues).

---

**Happy Converting!** 🎉
