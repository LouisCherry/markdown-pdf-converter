#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Command Line Interface for Markdown to PDF Converter
"""

import argparse
import sys
from pathlib import Path

from .converter import MarkdownToPDFConverter
from .styles import PDFStyles


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to PDF with Chinese support",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  md2pdf input.md                    # Convert to input.pdf
  md2pdf input.md -o output.pdf      # Specify output file
  md2pdf input.md --style compact    # Use compact style
  md2pdf input.md --font /path/to/font.ttf  # Use custom font
        """
    )
    
    parser.add_argument("input", help="Input Markdown file path")
    parser.add_argument("-o", "--output", help="Output PDF file path")
    parser.add_argument("--font", help="Path to custom Chinese font file")
    parser.add_argument(
        "--style",
        choices=["default", "compact", "large"],
        default="default",
        help="PDF style preset (default: default)"
    )
    parser.add_argument(
        "--title-size",
        type=int,
        help="Title font size"
    )
    parser.add_argument(
        "--body-size",
        type=int,
        help="Body font size"
    )
    parser.add_argument(
        "--margin",
        type=float,
        default=2.0,
        help="Page margin in cm (default: 2.0)"
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version="%(prog)s 1.0.0"
    )
    
    args = parser.parse_args()
    
    # Check input file
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)
    
    if not input_path.suffix.lower() in ['.md', '.markdown']:
        print(f"Warning: Input file may not be a Markdown file: {args.input}")
    
    # Create converter
    try:
        converter = MarkdownToPDFConverter(font_path=args.font)
    except Exception as e:
        print(f"Error: Failed to initialize converter: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Get style options
    style_options = {}
    
    if args.style == "compact":
        style_options = PDFStyles.compact().to_dict()
    elif args.style == "large":
        style_options = PDFStyles.large_print().to_dict()
    else:
        style_options = PDFStyles.default().to_dict()
    
    # Override with command line options
    if args.title_size:
        style_options['title_font_size'] = args.title_size
    if args.body_size:
        style_options['body_font_size'] = args.body_size
    
    style_options['right_margin'] = args.margin
    style_options['left_margin'] = args.margin
    style_options['top_margin'] = args.margin
    style_options['bottom_margin'] = args.margin
    
    # Convert
    try:
        output_path = converter.convert(
            str(input_path),
            args.output,
            **style_options
        )
        print(f"✓ Successfully converted to: {output_path}")
    except Exception as e:
        print(f"Error: Conversion failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
