#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Styles Configuration Module
"""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass
class PDFStyles:
    """PDF styling configuration"""
    
    # Page settings
    page_size: str = "A4"  # A4, Letter, Legal
    right_margin: float = 2.0  # cm
    left_margin: float = 2.0  # cm
    top_margin: float = 2.0  # cm
    bottom_margin: float = 2.0  # cm
    
    # Font settings
    font_name: Optional[str] = None  # Auto-detect if None
    title_font_size: int = 16
    heading_font_size: int = 13
    subheading_font_size: int = 11
    body_font_size: int = 9
    code_font_size: int = 8
    
    # Color settings
    title_color: str = "#1a1a1a"
    heading_color: str = "#2c3e50"
    subheading_color: str = "#34495e"
    body_color: str = "#000000"
    code_color: str = "#333333"
    
    # Spacing settings
    title_spacing: int = 12
    heading_spacing: int = 8
    subheading_spacing: int = 6
    paragraph_spacing: int = 6
    line_spacing: int = 14
    code_line_spacing: int = 12
    
    # Code block settings
    code_indent: int = 20
    code_background: Optional[str] = None  # "#f5f5f5"
    
    def to_dict(self) -> dict:
        """Convert to dictionary for use with converter"""
        return {
            'pagesize': self.page_size,
            'right_margin': self.right_margin,
            'left_margin': self.left_margin,
            'top_margin': self.top_margin,
            'bottom_margin': self.bottom_margin,
            'title_font_size': self.title_font_size,
            'heading_font_size': self.heading_font_size,
            'subheading_font_size': self.subheading_font_size,
            'body_font_size': self.body_font_size,
            'code_font_size': self.code_font_size,
        }
    
    @classmethod
    def default(cls) -> "PDFStyles":
        """Get default styles"""
        return cls()
    
    @classmethod
    def compact(cls) -> "PDFStyles":
        """Get compact styles for dense content"""
        return cls(
            body_font_size=8,
            code_font_size=7,
            line_spacing=12,
            paragraph_spacing=4,
        )
    
    @classmethod
    
    def large_print(cls) -> "PDFStyles":
        """Get large print styles for readability"""
        return cls(
            title_font_size=20,
            heading_font_size=16,
            subheading_font_size=14,
            body_font_size=12,
            code_font_size=10,
            line_spacing=18,
            paragraph_spacing=8,
        )
