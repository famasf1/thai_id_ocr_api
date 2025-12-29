import cv2
import os
from ThaiPersonalCardExtract import PersonalCard

# Test paths
test_image = r"D:\Work\github\thai-id-ocr-api\img\IMG_20251229_125623773.jpg"

print("=== Diagnostic Test ===")
print(f"1. File exists: {os.path.exists(test_image)}")
print(f"2. File path: {test_image}")

# Test if OpenCV can read the image
print("\n3. Testing OpenCV direct read:")
img = cv2.imread(test_image)
if img is None:
    print("   ERROR: cv2.imread returned None")
else:
    print(f"   SUCCESS: Image loaded with shape {img.shape}")

# Test if the file is readable
print("\n4. Testing file permissions:")
try:
    with open(test_image, 'rb') as f:
        data = f.read(100)
        print(f"   SUCCESS: Can read file ({len(data)} bytes read)")
except Exception as e:
    print(f"   ERROR: {e}")

# Test ThaiPersonalCardExtract
print("\n5. Testing ThaiPersonalCardExtract WITHOUT tesseract_cmd:")
try:
    reader = PersonalCard(lang="mix")
    result = reader.extract_front_info(test_image)
    print(f"   SUCCESS: {result}")
except Exception as e:
    print(f"   ERROR: {e}")

print("\n6. Testing ThaiPersonalCardExtract WITH tesseract_cmd:")
try:
    tesseract_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    reader = PersonalCard(lang="mix", tesseract_cmd=tesseract_path)
    result = reader.extract_front_info(test_image)
    print("   SUCCESS! Extracted Thai ID card data:")
    import json
    result_dict = result._asdict()
    # Print as formatted JSON (avoiding console encoding issues)
    json_str = json.dumps(result_dict, ensure_ascii=False, indent=2)
    # Save to file to see Thai characters
    with open('test_result.json', 'w', encoding='utf-8') as f:
        f.write(json_str)
    print(f"   Saved result to test_result.json")
    print(f"   Identification Number: {result.Identification_Number}")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()
