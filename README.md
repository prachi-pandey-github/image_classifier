# Image Classifier using Gemini API

This project uses Google's Gemini API to automatically classify images in a folder as either "objects" or "junk".

## Features

- Classifies images using Gemini's vision capabilities
- Supports multiple image formats (JPG, PNG, GIF, BMP, WEBP, TIFF)
- Option to automatically organize images into subfolders
- Generates detailed classification reports
- Saves results to JSON for further analysis

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the API key

### 3. Set API Key

You can set your API key in two ways:

**Option A: Environment Variable (Recommended)**
```bash
# Windows PowerShell
$env:GEMINI_API_KEY="your-api-key-here"

# Windows CMD
set GEMINI_API_KEY=your-api-key-here
```

**Option B: Direct in main.py**
Edit `main.py` and replace `YOUR_API_KEY_HERE` with your actual API key.

## Usage

### Run the classifier

```bash
python main.py
```

The script will:
1. Ask for the folder path containing your images
2. Ask if you want to organize images into subfolders
3. Process all images and classify them
4. Generate a report and save results

### Using as a module

```python
from class_module import ImageClassifier

# Initialize
classifier = ImageClassifier(api_key="your-api-key")

# Classify single image
result = classifier.classify_image("path/to/image.jpg")
print(result)

# Classify entire folder
results = classifier.classify_folder(
    folder_path="path/to/images",
    organize=True  # Optional: organize into subfolders
)

# Generate report
report = classifier.generate_report(results)
print(report)
```

## Classification Criteria

**Objects**: Clear, identifiable items that are well-lit, in focus, and contain meaningful content (products, tools, furniture, etc.)

**Junk**: Blurry, unclear, corrupted images, random noise, accidental photos, or images that appear to be mistakes

## Output

- Classification results are displayed in the console
- Detailed results saved to `classification_results.json` in the image folder
- If organizing is enabled, images are moved to `object/` and `junk/` subfolders

## Example Output

```
Found 25 images to classify...

Processing 1/25: product1.jpg
  → Classification: object

Processing 2/25: screenshot_blur.png
  → Classification: junk

============================================================
CLASSIFICATION REPORT
============================================================

Total images processed: 25
Objects: 18 (72.0%)
Junk: 7 (28.0%)
Errors: 0

Detailed results saved to: classification_results.json
```

## Supported Image Formats

- JPG/JPEG
- PNG
- GIF
- BMP
- WEBP
- TIFF

## Notes

- Make sure you have a valid Gemini API key
- Large images may take longer to process
- API usage is subject to Google's rate limits and pricing
