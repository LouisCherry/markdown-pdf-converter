#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown to PDF Converter - Core Module
"""

import re
import os
from pathlib import Path
from typing import Optional, List, Dict, Any


class MarkdownToPDFConverter:
    """Markdown to PDF converter with Chinese support"""
    
    def __init__(self, font_path: Optional[str] = None):
        """
        Initialize the converter
        
        Args:
            font_path: Path to custom Chinese font file (optional)
        """
        self.font_path = font_path
        self.chinese_font = None
        self._setup_font()
    
    def _setup_font(self):
        """Setup Chinese font"""
        try:
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            
            if self.font_path and os.path.exists(self.font_path):
                # Use custom font
                pdfmetrics.registerFont(TTFont('Chinese', self.font_path))
                self.chinese_font = 'Chinese'
            else:
                # Try common Chinese font paths
                font_paths = [
                    '/System/Library/Fonts/PingFang.ttc',
                    '/System/Library/Fonts/STHeiti Light.ttc',
                    '/System/Library/Fonts/Hiragino Sans GB.ttc',
                    '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
                    '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
                    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
                ]
                
                for font_path in font_paths:
                    if os.path.exists(font_path):
                        try:
                            pdfmetrics.registerFont(TTFont('Chinese', font_path))
                            self.chinese_font = 'Chinese'
                            break
                        except:
                            continue
                
                if self.chinese_font is None:
                    self.chinese_font = 'Helvetica'
        except Exception as e:
            self.chinese_font = 'Helvetica'
    
    def convert(self, input_path: str, output_path: Optional[str] = None, **options) -> str:
        """
        Convert Markdown file to PDF
        
        Args:
            input_path: Path to input Markdown file
            output_path: Path to output PDF file (optional)
            **options: Additional conversion options
        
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
        
        # Read markdown content
        with open(input_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert to PDF
        self._create_pdf(md_content, output_path, **options)
        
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
        output_path = Path(output_path)
        self._create_pdf(md_content, output_path, **options)
        return str(output_path)
    
    def _create_pdf(self, md_content: str, output_path: Path, **options):
        """Create PDF from markdown content"""
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
            from reportlab.lib.enums import TA_LEFT, TA_CENTER
        except ImportError:
            raise ImportError("reportlab is required. Install it with: pip install reportlab")
        
        # Parse markdown
        text_content = self._markdown_to_text(md_content)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=options.get('pagesize', A4),
            rightMargin=options.get('right_margin', 2*cm),
            leftMargin=options.get('left_margin', 2*cm),
            topMargin=options.get('top_margin', 2*cm),
            bottomMargin=options.get('bottom_margin', 2*cm)
        )
        
        # Create styles
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontName=self.chinese_font,
            fontSize=options.get('title_font_size', 16),
            spaceAfter=12,
            textColor='#1a1a1a'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontName=self.chinese_font,
            fontSize=options.get('heading_font_size', 13),
            spaceAfter=10,
            textColor='#2c3e50'
        )
        
        subheading_style = ParagraphStyle(
            'CustomSubHeading',
            parent=styles['Heading3'],
            fontName=self.chinese_font,
            fontSize=options.get('subheading_font_size', 11),
            spaceAfter=8,
            textColor='#34495e'
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontName=self.chinese_font,
            fontSize=options.get('body_font_size', 9),
            spaceAfter=6,
            leading=14
        )
        
        code_style = ParagraphStyle(
            'CustomCode',
            parent=styles['Code'],
            fontName=self.chinese_font,
            fontSize=options.get('code_font_size', 8),
            spaceAfter=6,
            leading=12,
            leftIndent=20
        )
        
        # Build document content
        story = []
        lines = text_content.split('\n')
        
        in_code_block = False
        code_lines = []
        
        for line in lines:
            stripped = line.strip()
            
            # Handle code blocks
            if stripped.startswith('```'):
                if in_code_block:
                    # End of code block
                    if code_lines:
                        code_text = '\n'.join(code_lines)
                        code_text = code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                        story.append(Paragraph(code_text, code_style))
                        story.append(Spacer(1, 6))
                    code_lines = []
                    in_code_block = False
                else:
                    # Start of code block
                    in_code_block = True
                continue
            
            if in_code_block:
                code_lines.append(line)
                continue
            
            # Skip empty lines
            if not stripped:
                story.append(Spacer(1, 6))
                continue
            
            # Handle different line types
            if stripped.startswith('【标题】'):
                text = stripped[4:]
                story.append(Paragraph(text, title_style))
                story.append(Spacer(1, 12))
            elif stripped.startswith('【章节】'):
                text = stripped[4:]
                story.append(Paragraph(text, heading_style))
                story.append(Spacer(1, 8))
            elif stripped.startswith('【问题】'):
                text = stripped[4:]
                story.append(Paragraph(text, subheading_style))
                story.append(Spacer(1, 6))
            elif stripped.startswith('【代码】'):
                text = stripped[4:]
                text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                story.append(Paragraph(text, code_style))
            else:
                # Regular text
                text = stripped.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                story.append(Paragraph(text, body_style))
        
        # Build PDF
        doc.build(story)
    
    def _markdown_to_text(self, md_content: str) -> str:
        """Convert Markdown to formatted text"""
        # Remove code block markers but keep content
        md_content = re.sub(r'```(\w+)?\n', '【代码】', md_content)
        md_content = re.sub(r'```\n?', '', md_content)
        
        # Convert headers
        md_content = re.sub(r'^# (.+)$', r'【标题】\1', md_content, flags=re.MULTILINE)
        md_content = re.sub(r'^## (.+)$', r'【章节】\1', md_content, flags=re.MULTILINE)
        md_content = re.sub(r'^### (.+)$', r'【问题】\1', md_content, flags=re.MULTILINE)
        
        # Convert bold
        md_content = re.sub(r'\*\*(.+?)\*\*', r'\1', md_content)
        
        # Convert italic
        md_content = re.sub(r'\*(.+?)\*', r'\1', md_content)
        
        # Convert tables (simplified)
        md_content = re.sub(r'\|(.+?)\|', r'\1', md_content)
        md_content = re.sub(r'^[\|\-\s]+$', '', md_content, flags=re.MULTILINE)
        
        # Convert lists
        md_content = re.sub(r'^\s*[-*+]\s+', '  • ', md_content, flags=re.MULTILINE)
        md_content = re.sub(r'^\s*\d+\.\s+', '  ', md_content, flags=re.MULTILINE)
        
        # Convert blockquotes
        md_content = re.sub(r'^>\s*(.+)$', r'  [引用] \1', md_content, flags=re.MULTILINE)
        
        # Convert horizontal rules
        md_content = re.sub(r'^---+$', '\n' + '='*50 + '\n', md_content, flags=re.MULTILINE)
        
        # Convert links
        md_content = re.sub(r'\[(.+?)\]\((.+?)\)', r'\1 (\2)', md_content)
        
        # Convert inline code
        md_content = re.sub(r'`(.+?)`', r'\1', md_content)
        
        return md_content
