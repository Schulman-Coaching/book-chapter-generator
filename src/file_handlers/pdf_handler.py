import re
from typing import List, Dict
from PyPDF2 import PdfReader
from .base_handler import BaseFileHandler

class PDFHandler(BaseFileHandler):
    """Handler for PDF files."""
    
    def extract_text(self) -> str:
        """Extract text from PDF file."""
        try:
            reader = PdfReader(self.file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {e}")
    
    def get_chapters(self) -> List[Dict]:
        """Identify chapters in PDF text based on common heading patterns."""
        text = self.extract_text()
        chapters = []
        
        # Common chapter heading patterns
        patterns = [
            r'^Chapter\s+\d+[.:]\s*.+$',  # Chapter 1: Title
            r'^CHAPTER\s+\d+[.:]\s*.+$',  # CHAPTER 1: Title
            r'^\\d+\\.\\s+.+$',           # 1. Title
            r'^\\d+\\s+.+$',              # 1 Title
            r'^[IVXLCDM]+\\.\\s+.+$',     # I. Title
            r'^[IVXLCDM]+\\s+.+$',        # I Title
        ]
        
        lines = text.split('\n')
        current_chapter = None
        content_lines = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check if line matches any chapter pattern
            is_chapter = False
            for pattern in patterns:
                if re.match(pattern, line, re.IGNORECASE):
                    is_chapter = True
                    break
            
            if is_chapter:
                # Save previous chapter if exists
                if current_chapter and content_lines:
                    chapters.append({
                        'title': current_chapter,
                        'content': '\n'.join(content_lines).strip()
                    })
                
                # Start new chapter
                current_chapter = line
                content_lines = []
            else:
                # Add content to current chapter
                content_lines.append(line)
        
        # Add the last chapter
        if current_chapter and content_lines:
            chapters.append({
                'title': current_chapter,
                'content': '\n'.join(content_lines).strip()
            })
        
        return chapters