#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown to PDF Converter

A Python library to convert Markdown files to PDF.
Uses the open-source Node.js library 'markdown-pdf' as the backend.
"""

from .converter import MarkdownToPDFConverter
from .nodejs_backend import NodeJSMarkdownPDF, convert_with_nodejs

__version__ = "2.0.0"
__author__ = "louischerry"
__email__ = "louischerry@126.com"

__all__ = ["MarkdownToPDFConverter", "NodeJSMarkdownPDF", "convert_with_nodejs"]
