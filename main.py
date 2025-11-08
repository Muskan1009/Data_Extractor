# main.py
import sys
import json
from extractors.pdf_extractor import extract_from_pdf
from extractors.epub_extractor import extract_from_epub

def main(file_path):
    if file_path.endswith(".pdf"):
        result = extract_from_pdf(file_path)
    elif file_path.endswith(".epub"):
        result = extract_from_epub(file_path)
    else:
        print("❌ Unsupported file format")
        return
    
    with open("output/result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print("✅ Data extracted to output/result.json")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <file_path>")
    else:
        main(sys.argv[1])
