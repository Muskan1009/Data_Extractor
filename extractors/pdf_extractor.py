# extractors/pdf_extractor.py
import pdfplumber
import json

def extract_from_pdf(file_path):
    data = {
        "metadata": {},
        "pages": []
    }

    with pdfplumber.open(file_path) as pdf:
        data["metadata"]["page_count"] = len(pdf.pages)
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            tables = page.extract_tables()
            data["pages"].append({
                "page_number": i,
                "text": text.strip() if text else "",
                "tables": tables or []
            })
    
    return data


if __name__ == "__main__":
    file = "sample.pdf"
    result = extract_from_pdf(file)
    with open("output/result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print("✅ Data extracted and saved to output/result.json")
