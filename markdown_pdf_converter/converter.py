#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown to PDF Converter - Core Module
使用 Node.js markdown-pdf 开源库作为后端
"""

import os
from pathlib import Path
from typing import Optional, Dict, Any

from .nodejs_backend import NodeJSMarkdownPDF


class MarkdownToPDFConverter:
    """Markdown to PDF converter using Node.js markdown-pdf"""
    
    def __init__(self, font_path: Optional[str] = None):
        """
        Initialize the converter
        
        Args:
            font_path: Path to custom Chinese font file (optional, reserved for future use)
        """
        self.font_path = font_path
        self.backend = NodeJSMarkdownPDF()
    
    def convert(self, input_path: str, output_path: Optional[str] = None, **options) -> str:
        """
        Convert Markdown file to PDF
        
        Args:
            input_path: Path to input Markdown file
            output_path: Path to output PDF file (optional)
            **options: Additional conversion options
                - paper_format: 'A3', 'A4', 'A5', 'Legal', 'Letter' (default: 'A4')
                - paper_orientation: 'portrait' or 'landscape' (default: 'portrait')
                - paper_border: border size like '2cm', '1in' (default: '2cm')
                - render_delay: delay in ms before rendering (default: 1000)
        
        Returns:
            Path to the generated PDF file
        """
        input_path = Path(input_path)
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        
        if output_path is None:
            output_path = input_path.with_suffix('.pdf')
        else:
            output_path = Path(output_path)
        
        # Convert options to Node.js backend format
        backend_options = {
            'paper_format': options.get('paper_format', 'A4'),
            'paper_orientation': options.get('paper_orientation', 'portrait'),
            'paper_border': options.get('paper_border', '2cm'),
            'render_delay': options.get('render_delay', 1000),
        }
        
        # Perform conversion
        success = self.backend.convert(str(input_path), str(output_path), backend_options)
        
        if not success:
            raise RuntimeError("PDF conversion failed")
        
        return str(output_path)
    
    def convert_string(self, md_content: str, output_path: str, **options) -> str:
        """
        Convert Markdown string to PDF
        
        Args:
            md_content: Markdown content as string
            output_path: Path to output PDF file
            **options: Additional conversion options
        
        Returns:
            Path to the generated PDF file
        """
        # Write content to temporary file
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as f:
            f.write(md_content)
            temp_input = f.name
        
        try:
            return self.convert(temp_input, output_path, **options)
        finally:
            # Clean up temporary file
            os.unlink(temp_input)
