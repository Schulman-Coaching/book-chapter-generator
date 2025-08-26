#!/usr/bin/env python3
"""
Book Chapter Generator - Main CLI Interface
Processes book outlines and generates complete chapter drafts using DeepSeek API.
"""

import argparse
import logging
import sys
from pathlib import Path

# Add the src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

from file_handlers.base_handler import BaseFileHandler
from api.deepseek_client import DeepSeekClient
from chapter_parser.file_output import FileOutput
from config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('book_chapter_generator.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class BookChapterGenerator:
    """Main class for processing book outlines and generating chapters."""
    
    def __init__(self):
        self.deepseek_client = DeepSeekClient()
        self.file_output = FileOutput()
    
    def process_file(self, file_path: str) -> None:
        """Process a single file and generate chapters."""
        try:
            logger.info(f"Processing file: {file_path}")
            
            # Get appropriate file handler
            handler = BaseFileHandler.get_handler(file_path)
            
            # Extract chapters from the file
            chapters = handler.get_chapters()
            logger.info(f"Found {len(chapters)} chapters in the file")
            
            if not chapters:
                logger.warning("No chapters found in the file")
                return
            
            # Generate content for each chapter
            generated_chapters = []
            for i, chapter in enumerate(chapters, 1):
                logger.info(f"Generating content for chapter {i}: {chapter['title']}")
                
                try:
                    generated_content = self.deepseek_client.generate_chapter_content(
                        chapter['title'], chapter['content']
                    )
                    
                    generated_chapters.append({
                        'title': chapter['title'],
                        'content': generated_content
                    })
                    
                    logger.info(f"Successfully generated chapter {i}")
                    
                except Exception as e:
                    logger.error(f"Failed to generate chapter {i}: {e}")
                    # Continue with next chapter even if one fails
            
            # Save all generated chapters to files
            if generated_chapters:
                saved_files = self.file_output.save_all_chapters(generated_chapters)
                logger.info(f"Successfully saved {len(saved_files)} chapter files")
                
                print(f"\n✅ Successfully processed {len(saved_files)} chapters:")
                for file_path in saved_files:
                    print(f"   📄 {file_path}")
            else:
                logger.warning("No chapters were successfully generated")
                print("❌ No chapters were generated due to errors")
                
        except Exception as e:
            logger.error(f"Failed to process file {file_path}: {e}")
            print(f"❌ Error processing file: {e}")
            sys.exit(1)

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Book Chapter Generator - Process book outlines and generate complete chapter drafts"
    )
    
    parser.add_argument(
        'file_path',
        help="Path to the book outline file (PDF, TXT, or DOCX)"
    )
    
    parser.add_argument(
        '--output-dir',
        '-o',
        help="Output directory for generated chapter files (default: outputs/)"
    )
    
    args = parser.parse_args()
    
    # Validate file exists
    if not Path(args.file_path).exists():
        print(f"❌ File not found: {args.file_path}")
        sys.exit(1)
    
    # Initialize and run the generator
    generator = BookChapterGenerator()
    
    if args.output_dir:
        generator.file_output = FileOutput(args.output_dir)
    
    print("🚀 Starting Book Chapter Generator...")
    generator.process_file(args.file_path)

if __name__ == "__main__":
    main()