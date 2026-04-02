#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Styles Configuration Module

Note: When using Node.js backend, these styles are converted to markdown-pdf options.
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class PDFStyles:
    """PDF styling configuration for Node.js markdown-pdf backend"""
    
    # Page settings
    paper_format: str = "A4"  # A3, A4, A5, Legal, Letter, Tabloid
    paper_orientation: str = "portrait"  # portrait, landscape
    paper_border: str = "2cm"  # e.g., '2cm', '1in', '20mm'
    
    # Font settings (for reference, actual rendering by Node.js)
    title_font_size: int = 16
    heading_font_size: int = 13
    body_font_size: int = 9
    code_font_size: int = 8
    
    # Render settings
    render_delay: int = 1000  # milliseconds
    load_timeout: int = 10000  # milliseconds
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for use with converter"""
        return {
            'paper_format': self.paper_format,
            'paper_orientation': self.paper_orientation,
            'paper_border': self.paper_border,
            'render_delay': self.render_delay,
            'load_timeout': self.load_timeout,
        }
    
    @classmethod
    def default(cls) -> "PDFStyles":
        """Get default styles"""
        return cls()
    
    @classmethod
    def compact(cls) -> "PDFStyles":
        """Get compact styles for dense content"""
        return cls(
            paper_border="1.5cm",
            body_font_size=8,
            code_font_size=7,
        )
    
    @classmethod
    def large_print(cls) -> "PDFStyles":
        """Get large print styles for readability"""
        return cls(
            paper_border="2.5cm",
            title_font_size=20,
            heading_font_size=16,
            body_font_size=12,
            code_font_size=10,
        )
