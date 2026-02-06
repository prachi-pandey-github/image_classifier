"""
Quick example of using the Image Classifier
"""

from classifier import ImageClassifier

# Your API key (get it from https://makersuite.google.com/app/apikey)
API_KEY = "your-api-key-here"

# Folder with your images
IMAGE_FOLDER = r"C:\path\to\your\images"

# Initialize classifier
classifier = ImageClassifier(api_key=API_KEY)

# Example 1: Classify a single image
print("Example 1: Single Image Classification")
result = classifier.classify_image(IMAGE_FOLDER + "\\sample.jpg")
print(f"Result: {result}\n")

# Example 2: Classify all images in a folder (without organizing)
print("Example 2: Classify folder without organizing")
results = classifier.classify_folder(
    folder_path=IMAGE_FOLDER,
    organize=False
)

# Example 3: Classify and organize into subfolders
print("\nExample 3: Classify and organize into subfolders")
results = classifier.classify_folder(
    folder_path=IMAGE_FOLDER,
    organize=True  # This will create 'object' and 'junk' subfolders
)

# Generate report
report = classifier.generate_report(results)
print(f"\nReport:")
print(f"Total: {report['total_images']}")
print(f"Objects: {report['objects']} ({report['object_percentage']:.1f}%)")
print(f"Junk: {report['junk']} ({report['junk_percentage']:.1f}%)")
