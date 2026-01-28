# PDF-text-extractor-with-OCR-fallback
This script processes PDF files from a specified input directory, extracts text, performs Optical Character Recognition (OCR) if direct text extraction is insufficient, cleans the extracted text, and then splits it into sentences. The cleaned and sentence-tokenized text is then saved into individual .txt files in an output directory.

Features
PDF Text Extraction: Uses pdfplumber for efficient text extraction from digital PDFs.
OCR Fallback: Automatically uses pytesseract for OCR on scanned PDFs or when direct extraction yields too little text.
Text Cleaning: Removes common PDF artifacts like headers, footers, page numbers, and table-like rows.
Sentence Tokenization: Splits the cleaned text into individual sentences using NLTK.
Batch Processing: Processes all PDF files within a specified input directory.
Requirements
To run this script, you need the following Python libraries and system packages:

pdfplumber
pdf2image
pytesseract
nltk
tesseract-ocr (system package for OCR)
Setup
Install Python Dependencies:

!pip install pdfplumber pdf2image pytesseract nltk
Install Tesseract OCR (System Package):

!sudo apt install tesseract-ocr
Download NLTK Data:

import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
Create Input and Output Directories: The script expects PDF files to be in an INPUT_DIR and will save processed text files to an OUTPUT_DIR. These directories are created automatically if they don't exist. By default, they are set to input_pdfs and output_txt respectively relative to your notebook, but you can change these in the script.

Configuration
You can configure the following variables in the script:

INPUT_DIR: Path to the directory containing your PDF files. (e.g., /content/input_pdf)
OUTPUT_DIR: Path to the directory where the processed .txt files will be saved. (e.g., /content/output_txt)
OCR_THRESHOLD: An integer representing the minimum number of characters expected from pdfplumber extraction. If the extracted text length falls below this threshold, OCR will be used as a fallback.
Usage
Place your PDF files into the specified INPUT_DIR.
Run the code cells in the notebook sequentially.
The script will process each PDF, print its progress, and save the extracted, cleaned, and sentence-tokenized text to a corresponding .txt file in the OUTPUT_DIR.
Place your PDF files into the specified INPUT_DIR.
Run the code cells in the notebook sequentially.
The script will process each PDF, print its progress, and save the extracted, cleaned, and sentence-tokenized text to a corresponding .txt file in the OUTPUT_DIR.
