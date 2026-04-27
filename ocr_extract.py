import easyocr
import json

# Initialize OCR reader
reader = easyocr.Reader(['en'])

# Load labels
with open("synthetic_data/labels.json") as f:
    labels = json.load(f)

results = []

for item in labels[:100]:
    image_path = item["image"]

    # Run OCR
    ocr_result = reader.readtext(image_path, detail=0)
    extracted_text = " ".join(ocr_result)

    results.append({
        "image": image_path,
        "ground_truth": item,
        "extracted_text": extracted_text
    })

    print(f"Processed: {image_path}")

# Save results
with open("ocr_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("OCR extraction complete")
