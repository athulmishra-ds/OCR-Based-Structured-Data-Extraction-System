import pytesseract
from PIL import Image
import re
import json

# Replace with the path where you installed Tesseract
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_structured_data(image_path):
    # 1. Load the image
    img = Image.open(image_path)
    
    # 2. Extract raw text using OCR
    raw_text = pytesseract.image_to_string(img)
    
    # 3. Simple logic to "structure" the data using Regex
    # This example looks for an Invoice Number and Date
    data = {
        "invoice_no": re.search(r"Invoice\s*#?\s*(\w+)", raw_text, re.I).group(1) if re.search(r"Invoice\s*#?\s*(\w+)", raw_text, re.I) else "Not Found",
        "date": re.search(r"(\d{2}/\d{2}/\d{4})", raw_text).group(1) if re.search(r"(\d{2}/\d{2}/\d{4})", raw_text) else "Not Found",
        "raw_content": raw_text.strip()
    }
    
    return data

if __name__ == "__main__":
    # Test it with a sample image
    result = extract_structured_data("sample_invoice.jpg")
    print(json.dumps(result, indent=4))
