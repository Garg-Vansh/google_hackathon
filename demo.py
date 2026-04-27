import easyocr
from parser import extract_fields

# Initialize OCR
reader = easyocr.Reader(['en'])


def run_demo(image_path):
    print("\n--- RUNNING DEMO ---\n")

    # OCR
    result = reader.readtext(image_path, detail=0)
    raw_text = " ".join(result)

    print("🔹 Raw Extracted Text:")
    print(raw_text)

    # Structured extraction
    structured = extract_fields(raw_text)

    print("\n🔹 Structured Output:")
    for key, value in structured.items():
        print(f"{key.upper()}: {value}")

    print("\n--- END ---\n")


if __name__ == "__main__":
    # Change image path here
    image_path = "synthetic_data/images/0.png"

    run_demo(image_path)
