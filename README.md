# Book Chapter Generator

A Python-based tool that processes book outlines in various formats (PDF, TXT, DOCX) and uses the DeepSeek API to generate complete chapter drafts, saving each chapter as a separate text file.

## Features

- **Multi-format Support**: Process PDF, TXT, and DOCX files
- **Chapter Detection**: Automatic identification of chapter structures using pattern matching
- **AI-Powered Generation**: Uses DeepSeek API to generate complete chapter content
- **File Output**: Saves each chapter as a separate text file
- **CLI Interface**: Easy command-line usage with progress logging

## Installation

1. **Clone or download the project**:
   ```bash
   # If you have the project files, navigate to the directory
   cd book-chapter-generator
   ```

2. **Set up Python virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure DeepSeek API**:
   - Edit the `.env` file and add your DeepSeek API key:
     ```
     DEEPSEEK_API_KEY=your_api_key_here
     DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions
     ```

## Usage

### Basic Command
```bash
python src/main.py path/to/your/book_outline.pdf
```

### Options
- `--output-dir` or `-o`: Specify custom output directory (default: `outputs/`)
```bash
python src/main.py sample_book_outline.txt --output-dir my_chapters
```

### Example with Sample File
```bash
# Process the included sample outline
python src/main.py sample_book_outline.txt
```

### Expected Output
```
🚀 Starting Book Chapter Generator...
✅ Successfully processed 5 chapters:
   📄 outputs/Chapter_01_Introduction_to_AI.txt
   📄 outputs/Chapter_02_Machine_Learning_Basics.txt
   📄 outputs/Chapter_03_Deep_Learning_Fundamentals.txt
   📄 outputs/Chapter_04_Natural_Language_Processing.txt
   📄 outputs/Chapter_05_Future_of_AI.txt
```

## Supported File Formats

- **PDF**: Uses PyPDF2 for text extraction
- **TXT**: Plain text files with UTF-8 encoding
- **DOCX**: Microsoft Word documents (basic support)

## Chapter Detection Patterns

The tool automatically detects chapters using these patterns:
- `Chapter 1: Title`
- `CHAPTER 1: Title`
- `1. Title`
- `1 Title`
- `I. Title`
- `I Title`

## Configuration

Edit `config/settings.py` to customize:
- API settings (timeouts, retries)
- Chapter prompt templates
- File size limits
- Output directory and naming conventions

## Project Structure

```
book-chapter-generator/
├── src/
│   ├── file_handlers/          # File format processors
│   │   ├── base_handler.py     # Abstract base class
│   │   ├── pdf_handler.py      # PDF file handler
│   │   ├── txt_handler.py      # TXT file handler
│   │   └── docx_handler.py     # DOCX file handler
│   ├── api/
│   │   └── deepseek_client.py  # DeepSeek API integration
│   ├── chapter_parser/
│   │   └── file_output.py      # File output system
│   └── main.py                 # CLI interface
├── config/
│   └── settings.py             # Application settings
├── outputs/                    # Generated chapter files
├── sample_book_outline.txt     # Example input file
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
└── README.md                   # This file
```

## Troubleshooting

1. **API Key Issues**: Ensure your DeepSeek API key is valid and set in the `.env` file
2. **File Not Found**: Check that the input file path is correct
3. **Unsupported Format**: Verify the file has a supported extension (.pdf, .txt, .docx)
4. **Large Files**: Files larger than 10MB will be rejected (configurable in settings)

## Logging

The tool creates a log file `book_chapter_generator.log` with detailed processing information.

## License

This project is open source and available under the MIT License.