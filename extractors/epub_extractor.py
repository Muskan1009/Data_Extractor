# extractors/epub_extractor.py
from ebooklib import epub
from bs4 import BeautifulSoup
import json

def extract_from_epub(file_path):
    book = epub.read_epub(file_path)
    data = {
        "metadata": {
            "title": book.get_metadata('DC', 'title'),
            "author": book.get_metadata('DC', 'creator')
        },
        "chapters": []
    }

    for item in book.get_items():
        if item.get_type() == 9:  # DOCUMENT
            soup = BeautifulSoup(item.get_body_content(), "html.parser")
            chapter_text = soup.get_text()
            data["chapters"].append({
                "chapter_title": item.get_name(),
                "content": chapter_text.strip()
            })
    
    return data


if __name__ == "__main__":
    file = "sample.epub"
    result = extract_from_epub(file)
    with open("output/result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=4)
    print("✅ EPUB data saved to output/result.json")
