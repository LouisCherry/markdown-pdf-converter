#!/usr/bin/env python3
"""
Example usage of markdown-pdf-converter
"""

import os
from markdown_pdf_converter import MarkdownToPDFConverter
from markdown_pdf_converter.styles import PDFStyles


def basic_conversion():
    """Basic conversion example"""
    converter = MarkdownToPDFConverter()
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "example.md")
    output_file = os.path.join(script_dir, "example_basic.pdf")
    
    converter.convert(input_file, output_file)
    print(f"✓ Basic conversion complete: {output_file}")


def compact_style_conversion():
    """Compact style conversion example"""
    converter = MarkdownToPDFConverter()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "example.md")
    output_file = os.path.join(script_dir, "example_compact.pdf")
    
    # Use compact style
    styles = PDFStyles.compact()
    converter.convert(input_file, output_file, **styles.to_dict())
    print(f"✓ Compact style conversion complete: {output_file}")


def large_print_conversion():
    """Large print style conversion example"""
    converter = MarkdownToPDFConverter()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "example.md")
    output_file = os.path.join(script_dir, "example_large.pdf")
    
    # Use large print style
    styles = PDFStyles.large_print()
    converter.convert(input_file, output_file, **styles.to_dict())
    print(f"✓ Large print conversion complete: {output_file}")


def custom_style_conversion():
    """Custom style conversion example"""
    converter = MarkdownToPDFConverter()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "example.md")
    output_file = os.path.join(script_dir, "example_custom.pdf")
    
    # Create custom styles
    styles = PDFStyles(
        title_font_size=20,
        heading_font_size=16,
        body_font_size=11,
        code_font_size=9,
        right_margin=2.5,
        left_margin=2.5,
        top_margin=2.5,
        bottom_margin=2.5
    )
    
    converter.convert(input_file, output_file, **styles.to_dict())
    print(f"✓ Custom style conversion complete: {output_file}")


if __name__ == "__main__":
    print("Running Markdown to PDF Converter Examples...\n")
    
    basic_conversion()
    compact_style_conversion()
    large_print_conversion()
    custom_style_conversion()
    
    print("\n✓ All examples completed!")
