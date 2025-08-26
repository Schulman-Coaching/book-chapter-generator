import os
import abc
from typing import List, Optional
from config import settings

class BaseFileHandler(abc.ABC):
    """Abstract base class for file handlers."""
    
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.validate_file()
    
    def validate_file(self) -> None:
        """Validate the file exists and is within size limits."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")
        
        file_size = os.path.getsize(self.file_path)
        if file_size > settings.MAX_FILE_SIZE:
            raise ValueError(f"File size exceeds maximum limit of {settings.MAX_FILE_SIZE} bytes")
    
    @abc.abstractmethod
    def extract_text(self) -> str:
        """Extract text content from the file."""
        pass
    
    @abc.abstractmethod
    def get_chapters(self) -> List[dict]:
        """Identify and extract chapters from the file content."""
        pass
    
    @staticmethod
    def get_handler(file_path: str) -> 'BaseFileHandler':
        """Factory method to get the appropriate file handler based on file extension."""
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            from .pdf_handler import PDFHandler
            return PDFHandler(file_path)
        elif ext == '.txt':
            from .txt_handler import TXTHandler
            return TXTHandler(file_path)
        elif ext == '.docx':
            from .docx_handler import DOCXHandler
            return DOCXHandler(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Supported formats: {settings.SUPPORTED_FORMATS}")