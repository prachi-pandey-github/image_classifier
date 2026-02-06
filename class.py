import google.generativeai as genai
from pathlib import Path
from PIL import Image
import os
import shutil
from typing import Literal
import warnings

# Suppress the deprecation warning
warnings.filterwarnings('ignore', category=FutureWarning, module='google.generativeai')


class ImageClassifier:
    """Image classifier using Gemini API to classify images as objects or junk"""
    
    def __init__(self, api_key: str):
        """
        Initialize the classifier with Gemini API key
        
        Args:
            api_key: Google Gemini API key
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
    def classify_image(self, image_path: str) -> dict:
        """
        Classify a single image as 'object' or 'junk'
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dictionary with classification result and confidence
        """
        try:
            # Open the image
            img = Image.open(image_path)
            
            # Create prompt for classification
            prompt = """Analyze this image and classify it as either 'object' or 'junk'.
            
            Classification criteria:
            - 'object': The image contains machines, manufacturing equipment, machinery products, industrial equipment,
                       tools, mechanical parts, production equipment, or any industrial/manufacturing-related items.
                       This includes: CNC machines, lathes, mills, industrial robots, manufacturing tools, mechanical components, etc.
            - 'junk': Everything else including logos, designs, graphics, text-only images, diagrams, screenshots,
                     promotional materials, blurry images, or any non-machinery content.
            
            Respond with ONLY one word: either 'object' or 'junk' (lowercase).
            """
            
            # Generate classification
            response = self.model.generate_content([prompt, img])
            
            # Parse response
            classification = response.text.strip().lower()
            
            # Validate response
            if 'object' in classification:
                result = 'object'
            elif 'junk' in classification:
                result = 'junk'
            else:
                result = 'object'  # Default to object if unclear
            
            return {
                'image': os.path.basename(image_path),
                'classification': result,
                'raw_response': response.text.strip()
            }
            
        except Exception as e:
            return {
                'image': os.path.basename(image_path),
                'classification': 'error',
                'error': str(e)
            }
    
    def classify_folder(self, folder_path: str, organize: bool = False, 
                       output_folder: str = None) -> list:
        """
        Classify all images in a folder
        
        Args:
            folder_path: Path to folder containing images
            organize: If True, move images to subfolders based on classification
            output_folder: Base folder for organized images (if organize=True)
            
        Returns:
            List of classification results
        """
        folder = Path(folder_path)
        
        # Supported image formats
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff'}
        
        # Get all image files
        image_files = [
            f for f in folder.iterdir() 
            if f.is_file() and f.suffix.lower() in image_extensions
        ]
        
        print(f"Found {len(image_files)} images to classify...")
        
        results = []
        
        for i, image_file in enumerate(image_files, 1):
            print(f"\nProcessing {i}/{len(image_files)}: {image_file.name}")
            
            result = self.classify_image(str(image_file))
            results.append(result)
            
            print(f"  → Classification: {result['classification']}")
            
            # Organize files if requested
            if organize and result['classification'] in ['object', 'junk']:
                self._organize_image(image_file, result['classification'], 
                                   output_folder or folder_path)
        
        return results
    
    def _organize_image(self, image_path: Path, classification: str, 
                       base_folder: str):
        """
        Move image to appropriate subfolder based on classification
        
        Args:
            image_path: Path to the image
            classification: Classification result ('object' or 'junk')
            base_folder: Base folder for organizing
        """
        # Create destination folder
        dest_folder = Path(base_folder) / classification
        dest_folder.mkdir(exist_ok=True)
        
        # Move file
        dest_path = dest_folder / image_path.name
        
        # Handle duplicate names
        counter = 1
        while dest_path.exists():
            stem = image_path.stem
            suffix = image_path.suffix
            dest_path = dest_folder / f"{stem}_{counter}{suffix}"
            counter += 1
        
        shutil.move(str(image_path), str(dest_path))
        print(f"  → Moved to: {dest_path}")
    
    def generate_report(self, results: list) -> dict:
        """
        Generate summary report of classification results
        
        Args:
            results: List of classification results
            
        Returns:
            Dictionary with summary statistics
        """
        total = len(results)
        objects = sum(1 for r in results if r['classification'] == 'object')
        junk = sum(1 for r in results if r['classification'] == 'junk')
        errors = sum(1 for r in results if r['classification'] == 'error')
        
        report = {
            'total_images': total,
            'objects': objects,
            'junk': junk,
            'errors': errors,
            'object_percentage': (objects / total * 100) if total > 0 else 0,
            'junk_percentage': (junk / total * 100) if total > 0 else 0
        }
        
        return report
