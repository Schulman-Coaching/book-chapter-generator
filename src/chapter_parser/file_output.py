import os
import logging
from typing import List, Dict
from config import settings

class FileOutput:
    """Handles output of generated chapters to separate files."""
    
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or settings.OUTPUT_DIRECTORY
        self.ensure_output_directory()
    
    def ensure_output_directory(self) -> None:
        """Create the output directory if it doesn't exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            logging.info(f"Created output directory: {self.output_dir}")
    
    def save_chapter(self, chapter_number: int, chapter_title: str, content: str) -> str:
        """Save a single chapter to a file and return the file path."""
        # Clean the chapter title for filename
        safe_title = self._sanitize_filename(chapter_title)
        filename = f"{settings.CHAPTER_FILE_PREFIX}_{chapter_number:02d}_{safe_title}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as file:
                file.write(content)
            logging.info(f"Saved chapter {chapter_number} to: {filepath}")
            return filepath
        except Exception as e:
            logging.error(f"Failed to save chapter {chapter_number}: {e}")
            raise
    
    def save_all_chapters(self, chapters: List[Dict]) -> List[str]:
        """Save all chapters to separate files and return list of file paths."""
        saved_files = []
        for i, chapter in enumerate(chapters, 1):
            filepath = self.save_chapter(i, chapter['title'], chapter['content'])
            saved_files.append(filepath)
        return saved_files
    
    def _sanitize_filename(self, filename: str) -> str:
        """Sanitize a string to be safe for use as a filename."""
        # Remove invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        
        # Replace spaces with underscores and limit length
        filename = filename.replace(' ', '_')
        filename = filename[:50]  # Limit filename length
        
        return filename