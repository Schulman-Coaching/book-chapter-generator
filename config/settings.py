import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    """Application settings configuration."""
    
    # DeepSeek API Configuration
    DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
    DEEPSEEK_API_URL = os.getenv('DEEPSEEK_API_URL', 'https://api.deepseek.com/v1/chat/completions')
    
    # File Processing Settings
    SUPPORTED_FORMATS = ['.pdf', '.txt', '.docx']
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    
    # Chapter Generation Settings
    CHAPTER_PROMPT_TEMPLATE = """
    Based on the following chapter outline, generate a complete draft of this chapter.
    The chapter should be well-structured, engaging, and follow the outline provided.
    
    Chapter Title: {chapter_title}
    Chapter Outline: {chapter_content}
    
    Please write the full chapter content in a narrative style, expanding on the outline points.
    Ensure the chapter flows naturally and maintains consistency with the overall book.
    """
    
    # Output Settings
    OUTPUT_DIRECTORY = 'outputs'
    CHAPTER_FILE_PREFIX = 'Chapter'
    
    # API Request Settings
    MAX_RETRIES = 3
    TIMEOUT = 30  # seconds

# Create settings instance
settings = Settings()