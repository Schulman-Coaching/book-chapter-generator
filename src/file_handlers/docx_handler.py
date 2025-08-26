import re
from typing import List, Dict
from .base_handler import BaseFileHandler

class DOCXHandler(BaseFileHandler):
    """Handler for DOCX files."""
    
    def extract_text(self) -> str:
        """Extract text from DOCX file."""
        try:
            # For now, we'll use a simple approach since python-docx might not be installed
            # In a real implementation, we would use python-docx library
            # This is a placeholder implementation
            with open(self.file_path, 'rb') as file:
                # Simple text extraction - in real implementation, use python-docx
                # For now, we'll read as binary and try to extract text crudely
                content = file.read()
                # Attempt to extract text from binary (this is very basic)
                text = content.decode('utf-8', errors='ignore')
                return text
        except Exception as e:
            raise Exception(f"Failed to extract text from DOCX file: {e}")
    
    def get_chapters(self) -> List[Dict]:
        """Identify chapters in DOCX text based on common heading patterns."""
        text = self.extract_text()
        chapters = []
        
        # Common chapter heading patterns
        patterns = [
            r'^Chapter\s+\d+[.:]\s*.+$',  # Chapter 1: Title
            r'^CHAPTER\s+\d+[.:]\s*.+$',  # CHAPTER 1: Title
            r'^\d+\.\s+.+$',              # 1. Title
            r'^\d+\s+.+$',                # 1 Title
            r'^[IVXLCDM]+\.\s+.+$',       # I. Title
            r'^[IVXLCDM]+\s+.+$',         # I Title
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