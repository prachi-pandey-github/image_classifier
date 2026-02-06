import os
from classifier import ImageClassifier
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def main():
    """Main function to run the image classifier"""
    
    # Set your Gemini API key here or use environment variable
    API_KEY = os.getenv('GEMINI_API_KEY')
    
    if not API_KEY or API_KEY == 'YOUR_API_KEY_HERE':
        print("ERROR: Please set your GEMINI_API_KEY in the .env file")
        print("Visit https://aistudio.google.com/app/apikey to get your API key")
        return
    
    # Folder containing images to classify
    default_folder = os.path.join(os.path.dirname(__file__), 'extracted_images')
    print(f"Default image folder: {default_folder}")
    user_input = input(f"Press Enter to use default folder, or enter a different path: ").strip()
    IMAGE_FOLDER = user_input if user_input else default_folder
    
    # Check if folder exists
    if not os.path.exists(IMAGE_FOLDER):
        print(f"Error: Folder '{IMAGE_FOLDER}' does not exist!")
        return
    
    # Ask if user wants to organize images into subfolders
    organize = input("\nDo you want to organize images into 'object' and 'junk' subfolders? (y/n): ").lower().strip()
    organize_files = organize == 'y'
    
    # Initialize classifier
    print("\nInitializing Gemini Image Classifier...")
    classifier = ImageClassifier(api_key=API_KEY)
    
    # Classify images
    print(f"\nStarting classification of images in: {IMAGE_FOLDER}\n")
    results = classifier.classify_folder(
        folder_path=IMAGE_FOLDER,
        organize=organize_files
    )
    
    # Generate and display report
    print("\n" + "="*60)
    print("CLASSIFICATION REPORT")
    print("="*60)
    
    report = classifier.generate_report(results)
    
    print(f"\nTotal images processed: {report['total_images']}")
    print(f"Objects: {report['objects']} ({report['object_percentage']:.1f}%)")
    print(f"Junk: {report['junk']} ({report['junk_percentage']:.1f}%)")
    if report['errors'] > 0:
        print(f"Errors: {report['errors']}")
    
    # Save detailed results to JSON
    output_file = os.path.join(IMAGE_FOLDER, 'classification_results.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'report': report,
            'detailed_results': results
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\nDetailed results saved to: {output_file}")
    
    # Display individual results
    print("\n" + "-"*60)
    print("INDIVIDUAL RESULTS:")
    print("-"*60)
    for result in results:
        status = "✓" if result['classification'] in ['object', 'junk'] else "✗"
        print(f"{status} {result['image']}: {result['classification']}")
        if 'error' in result:
            print(f"  Error: {result['error']}")
    
    print("\n" + "="*60)
    print("Classification complete!")
    print("="*60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
