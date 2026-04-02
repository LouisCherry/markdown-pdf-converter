#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Command Line Interface for Markdown to PDF Converter
Uses Node.js markdown-pdf as backend
"""

import argparse
import sys
from pathlib import Path

from .converter import MarkdownToPDFConverter
from .styles import PDFStyles


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to PDF using Node.js markdown-pdf",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  md2pdf input.md                    # Convert to input.pdf
  md2pdf input.md -o output.pdf      # Specify output file
  md2pdf input.md --style compact    # Use compact style
  md2pdf input.md --format A3        # Use A3 paper
  md2pdf input.md --border 1cm       # Set border to 1cm

Note: This tool requires Node.js and markdown-pdf to be installed.
  npm install -g markdown-pdf
        """
    )
    
    parser.add_argument("input", help="Input Markdown file path")
    parser.add_argument("-o", "--output", help="Output PDF file path")
    parser.add_argument(
        "--style",
        choices=["default", "compact", "large"],
        default="default",
        help="PDF style preset (default: default)"
    )
    parser.add_argument(
        "--format",
        choices=["A3", "A4", "A5", "Legal", "Letter", "Tabloid"],
        default="A4",
        help="Paper format (default: A4)"
    )
    parser.add_argument(
        "--orientation",
        choices=["portrait", "landscape"],
        default="portrait",
        help="Paper orientation (default: portrait)"
    )
    parser.add_argument(
        "--border",
        default="2cm",
        help="Page border (e.g., '2cm', '1in', '20mm') (default: 2cm)"
    )
    parser.add_argument(
        "--render-delay",
        type=int,
        default=1000,
        help="Render delay in milliseconds (default: 1000)"
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version="%(prog)s 2.0.0 (using Node.js markdown-pdf)"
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
        converter = MarkdownToPDFConverter()
    except Exception as e:
        print(f"Error: Failed to initialize converter: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Get style options
    if args.style == "compact":
        style_options = PDFStyles.compact().to_dict()
    elif args.style == "large":
        style_options = PDFStyles.large_print().to_dict()
    else:
        style_options = PDFStyles.default().to_dict()
    
    # Override with command line options
    style_options['paper_format'] = args.format
    style_options['paper_orientation'] = args.orientation
    style_options['paper_border'] = args.border
    style_options['render_delay'] = args.render_delay
    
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
