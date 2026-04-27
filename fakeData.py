import os
import random
import json
from faker import Faker
from PIL import Image, ImageDraw, ImageFont
import cv2
import numpy as np

fake = Faker()

OUTPUT_DIR = "synthetic_data"
IMG_DIR = os.path.join(OUTPUT_DIR, "images")
LABELS_FILE = os.path.join(OUTPUT_DIR, "labels.json")

os.makedirs(IMG_DIR, exist_ok=True)

# Predefined categories
issues = ["water shortage", "medical emergency", "food shortage", "flood damage", "electricity issue"]
urgencies = ["low", "medium", "high"]

def generate_text():
    issue = random.choice(issues)
    urgency = random.choice(urgencies)
    location = fake.city()
    people = random.randint(10, 500)

    text = f"""
    Location: {location}
    Issue: {issue}
    Urgency: {urgency}
    People affected: {people}
    """

    label = {
        "location": location,
        "issue": issue,
        "urgency": urgency,
        "people_affected": people
    }

    return text, label

def create_image(text, idx):
    img = Image.new('RGB', (800, 400), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()

    draw.multiline_text((50, 50), text, fill=(0, 0, 0), font=font)

    img_path = os.path.join(IMG_DIR, f"{idx}.png")
    img.save(img_path)

    return img_path

def add_noise(image_path):
    img = cv2.imread(image_path)

    # Add Gaussian noise
    noise = np.random.normal(0, 25, img.shape).astype(np.uint8)
    noisy_img = cv2.add(img, noise)

    # Blur
    noisy_img = cv2.GaussianBlur(noisy_img, (5, 5), 0)

    cv2.imwrite(image_path, noisy_img)

def main(n=2000):
    all_labels = []

    for i in range(n):
        text, label = generate_text()
        img_path = create_image(text, i)
        add_noise(img_path)

        label["image"] = img_path
        all_labels.append(label)

        if i % 100 == 0:
            print(f"Generated {i} samples")

    with open(LABELS_FILE, "w") as f:
        json.dump(all_labels, f, indent=4)

    print("Done generating dataset!")

if __name__ == "__main__":
    main(2000)
