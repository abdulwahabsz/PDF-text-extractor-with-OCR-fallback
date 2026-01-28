!pip install pdfplumber pdf2image pytesseract nltk
!sudo apt install tesseract-ocr
!pip install pytesseract pdf2image

import os
import re
import pdfplumber
from pdf2image import convert_from_path
import pytesseract
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
from nltk.tokenize import sent_tokenize

INPUT_DIR = "input_pdfs"
OUTPUT_DIR = "output_txt"
OCR_THRESHOLD = 50
os.makedirs(OUTPUT_DIR, exist_ok=True)

INPUT_DIR = "/content/input_pdf"   # <-- PUT YOUR PDF FOLDER PATH HERE
OUTPUT_DIR = "/content/output_txt"  # <-- PUT YOUR OUTPUT TXT FOLDER PATH HERE

os.makedirs(OUTPUT_DIR, exist_ok=True)
# ----------------------------

# Minimum characters to skip OCR if pdfplumber fails
OCR_THRESHOLD = 50

# ----------------------------
# FUNCTIONS
# ----------------------------
def extract_text_from_pdf(pdf_path):
    """Extract text from PDF using pdfplumber"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text.strip()

def ocr_pdf(pdf_path):
    """Fallback OCR using pytesseract for scanned PDFs"""
    text = ""
    try:
        images = convert_from_path(pdf_path)
        for img in images:
            text += pytesseract.image_to_string(img)
    except Exception as e:
        print(f"OCR failed for {pdf_path}: {e}")
    return text.strip()

def clean_text(text):
    """Clean text: remove headers, tables, page numbers, short junk lines"""
    lines = text.split("\n")
    clean_lines = []
    for line in lines:
        line = line.strip()
        if len(line) == 0:
            continue
        if len(line) < 40 and line.isupper():
            continue  # remove short uppercase lines (likely headers)
        if re.search(r'\d+\s+\d+\s+\d+', line):
            continue  # remove table-like rows
        if re.fullmatch(r'\d+', line):
            continue  # remove standalone page numbers
        clean_lines.append(line)
    return " ".join(clean_lines)

def split_into_sentences(text):
    """Split text into sentences"""
    sentences = sent_tokenize(text)
    return [s.strip() for s in sentences if len(s.strip()) > 20]

# ----------------------------
# MAIN LOOP: Process all PDFs
# ----------------------------
for filename in os.listdir(INPUT_DIR):
    if filename.lower().endswith(".pdf"):
        pdf_path = os.path.join(INPUT_DIR, filename)
        print(f"Processing {filename} ...")

        # Step 1: Extract text
        raw_text = extract_text_from_pdf(pdf_path)

        # Step 2: OCR fallback if text too short
        if len(raw_text) < OCR_THRESHOLD:
            print(f"Using OCR for {filename}...")
            raw_text = ocr_pdf(pdf_path)

        # Step 3: Clean text
        cleaned_text = clean_text(raw_text)

        # Step 4: Split into sentences
        sentences = split_into_sentences(cleaned_text)

        # Step 5: Save output as .txt
        output_file = filename.replace(".pdf", ".txt")
        output_path = os.path.join(OUTPUT_DIR, output_file)
        with open(output_path, "w", encoding="utf-8") as f:
            for sentence in sentences:
                f.write(sentence + "\n")

        print(f"Saved: {output_path}\n")

print("All PDFs processed successfully!")