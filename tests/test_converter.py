#!/usr/bin/env python3
"""
Tests for markdown-pdf-converter
"""

import os
import tempfile
import pytest
from pathlib import Path

from markdown_pdf_converter import MarkdownToPDFConverter
from markdown_pdf_converter.styles import PDFStyles


class TestMarkdownToPDFConverter:
    """Test cases for MarkdownToPDFConverter"""
    
    @pytest.fixture
    def converter(self):
        """Create a converter instance"""
        return MarkdownToPDFConverter()
    
    @pytest.fixture
    def sample_md_content(self):
        """Sample markdown content"""
        return """# Test Document

## Section 1

This is a test paragraph.

### Subsection

- Item 1
- Item 2
- Item 3

```python
def test():
    return True
```

**Bold text** and *italic text*.
"""
    
    @pytest.fixture
    def sample_md_file(self, sample_md_content):
        """Create a temporary markdown file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as f:
            f.write(sample_md_content)
            f.flush()
            yield f.name
        os.unlink(f.name)
    
    def test_converter_initialization(self, converter):
        """Test converter initialization"""
        assert converter is not None
        assert converter.chinese_font is not None
    
    def test_convert_file(self, converter, sample_md_file):
        """Test file conversion"""
        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as f:
            output_path = f.name
        
        try:
            result = converter.convert(sample_md_file, output_path)
            assert os.path.exists(result)
            assert result.endswith('.pdf')
            assert os.path.getsize(result) > 0
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_convert_string(self, converter, sample_md_content):
        """Test string conversion"""
        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as f:
            output_path = f.name
        
        try:
            result = converter.convert_string(sample_md_content, output_path)
            assert os.path.exists(result)
            assert os.path.getsize(result) > 0
        finally:
            if os.path.exists(output_path):
                os.unlink(output_path)
    
    def test_auto_output_path(self, converter, sample_md_file):
        """Test automatic output path generation"""
        result = converter.convert(sample_md_file)
        try:
            assert os.path.exists(result)
            assert result.endswith('.pdf')
        finally:
            if os.path.exists(result):
                os.unlink(result)
    
    def test_file_not_found(self, converter):
        """Test handling of non-existent input file"""
        with pytest.raises(FileNotFoundError):
            converter.convert("/nonexistent/file.md")
    
    def test_markdown_to_text(self, converter):
        """Test markdown parsing"""
        md_content = "# Title\n\nSome **bold** text."
        result = converter._markdown_to_text(md_content)
        assert "【标题】Title" in result
        assert "bold" in result


class TestPDFStyles:
    """Test cases for PDFStyles"""
    
    def test_default_styles(self):
        """Test default style creation"""
        styles = PDFStyles.default()
        assert styles.title_font_size == 16
        assert styles.body_font_size == 9
    
    def test_compact_styles(self):
        """Test compact style creation"""
        styles = PDFStyles.compact()
        assert styles.body_font_size == 8
        assert styles.code_font_size == 7
    
    def test_large_print_styles(self):
        """Test large print style creation"""
        styles = PDFStyles.large_print()
        assert styles.title_font_size == 20
        assert styles.body_font_size == 12
    
    def test_to_dict(self):
        """Test conversion to dictionary"""
        styles = PDFStyles(title_font_size=20)
        result = styles.to_dict()
        assert result['title_font_size'] == 20
        assert 'pagesize' in result
    
    def test_custom_styles(self):
        """Test custom style creation"""
        styles = PDFStyles(
            title_font_size=24,
            body_font_size=12,
            right_margin=3.0
        )
        assert styles.title_font_size == 24
        assert styles.body_font_size == 12
        assert styles.right_margin == 3.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
