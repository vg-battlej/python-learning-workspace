"""
OCR and Computer Vision: Introduction
====================================

This module introduces Optical Character Recognition (OCR) and computer vision concepts.
"""

# Essential libraries for OCR and Computer Vision
try:
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    import pytesseract
    import matplotlib.pyplot as plt
    print("All CV/OCR libraries imported successfully!")
except ImportError as e:
    print(f"Missing library: {e}")
    print("Please install with:")
    print("pip install opencv-python pillow pytesseract matplotlib")
    print("Also install Tesseract OCR: https://github.com/tesseract-ocr/tesseract")

# What is OCR and Computer Vision?
print("""
OCR and Computer Vision Overview:
================================

Optical Character Recognition (OCR):
- Technology that converts images of text into machine-readable text
- Used in document digitization, license plate recognition, etc.

Computer Vision:
- Field of AI that teaches computers to interpret visual information
- Applications: facial recognition, medical imaging, autonomous vehicles

Common OCR/CV Pipeline:
1. Image Acquisition
2. Preprocessing (noise reduction, contrast enhancement)
3. Feature Extraction
4. Text Detection and Recognition
5. Post-processing (spell checking, formatting)

Popular OCR Engines:
- Tesseract (open-source, Google)
- Amazon Textract
- Google Cloud Vision API
- Microsoft Computer Vision API
""")

# Create sample text image for demonstration
print("\n--- Creating Sample Text Image ---")

def create_sample_text_image():
    """Create a sample image with text for OCR demonstration"""
    # Create a white image
    img = Image.new('RGB', (800, 300), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a common font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    # Add text to image
    text_lines = [
        "Python OCR Tutorial",
        "This is sample text for",
        "Optical Character Recognition",
        "Using Tesseract and OpenCV"
    ]
    
    y_position = 50
    for line in text_lines:
        draw.text((50, y_position), line, fill='black', font=font)
        y_position += 60
    
    # Save the image
    img_path = "sample_text.png"
    img.save(img_path)
    print(f"Sample image created: {img_path}")
    return img_path

# Create sample image
sample_image_path = create_sample_text_image()

# Basic image operations with OpenCV
print("\n--- Basic Image Operations ---")

def load_and_display_image(image_path):
    """Load and display image using OpenCV"""
    # Load image
    img = cv2.imread(image_path)
    
    if img is None:
        print(f"Could not load image: {image_path}")
        return None
    
    # Convert BGR to RGB for matplotlib
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Display image info
    print(f"Image shape: {img.shape}")
    print(f"Image size: {img.size}")
    print(f"Image dtype: {img.dtype}")
    
    # Display image
    plt.figure(figsize=(10, 6))
    plt.imshow(img_rgb)
    plt.title("Original Image")
    plt.axis('off')
    plt.show()
    
    return img

# Load sample image
original_img = load_and_display_image(sample_image_path)

# Image preprocessing for better OCR
print("\n--- Image Preprocessing ---")

def preprocess_image(img):
    """Apply preprocessing steps to improve OCR accuracy"""
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Apply threshold to get binary image
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Morphological operations to clean up
    kernel = np.ones((2, 2), np.uint8)
    cleaned = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    
    return gray, blurred, thresh, cleaned

if original_img is not None:
    gray, blurred, thresh, cleaned = preprocess_image(original_img)
    
    # Display preprocessing steps
    plt.figure(figsize=(15, 10))
    
    images = [original_img, gray, blurred, thresh, cleaned]
    titles = ['Original', 'Grayscale', 'Blurred', 'Threshold', 'Cleaned']
    
    for i, (img, title) in enumerate(zip(images, titles)):
        plt.subplot(2, 3, i+1)
        if len(img.shape) == 3:
            plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        else:
            plt.imshow(img, cmap='gray')
        plt.title(title)
        plt.axis('off')
    
    plt.tight_layout()
    plt.show()

# Basic OCR with Tesseract
print("\n--- OCR with Tesseract ---")

def perform_ocr(img, config=''):
    """Perform OCR on image using Tesseract"""
    try:
        # Extract text
        text = pytesseract.image_to_string(img, config=config)
        
        # Get detailed data
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config=config)
        
        return text, data
    except Exception as e:
        print(f"OCR Error: {e}")
        print("Make sure Tesseract is installed and in PATH")
        return None, None

# Demonstrate OCR on preprocessed image
if original_img is not None:
    print("OCR on original image:")
    text_original, data_original = perform_ocr(original_img)
    if text_original:
        print("Extracted text:")
        print(text_original)
        print("-" * 50)
    
    print("OCR on preprocessed image:")
    text_processed, data_processed = perform_ocr(cleaned)
    if text_processed:
        print("Extracted text:")
        print(text_processed)

# OCR with confidence scores
print("\n--- OCR with Confidence Scores ---")

def ocr_with_confidence(img):
    """Extract text with confidence scores"""
    try:
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        
        # Extract words with confidence > threshold
        confidence_threshold = 60
        words = []
        
        for i in range(len(data['text'])):
            if int(data['conf'][i]) > confidence_threshold:
                word = data['text'][i].strip()
                if word:  # Skip empty strings
                    words.append({
                        'text': word,
                        'confidence': data['conf'][i],
                        'bbox': (data['left'][i], data['top'][i], 
                                data['width'][i], data['height'][i])
                    })
        
        return words
    except Exception as e:
        print(f"Error: {e}")
        return []

if original_img is not None:
    words_with_conf = ocr_with_confidence(cleaned)
    
    print("Words with confidence scores:")
    for word_info in words_with_conf[:10]:  # Show first 10 words
        print(f"'{word_info['text']}' - Confidence: {word_info['confidence']}%")

# Visualize OCR results
print("\n--- Visualizing OCR Results ---")

def visualize_ocr_results(img, words_data):
    """Draw bounding boxes around detected words"""
    img_with_boxes = img.copy()
    
    for word_info in words_data:
        x, y, w, h = word_info['bbox']
        
        # Draw rectangle around word
        cv2.rectangle(img_with_boxes, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Add confidence score
        conf_text = f"{word_info['confidence']}%"
        cv2.putText(img_with_boxes, conf_text, (x, y-10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    
    return img_with_boxes

if original_img is not None and words_with_conf:
    img_with_boxes = visualize_ocr_results(original_img, words_with_conf)
    
    plt.figure(figsize=(12, 8))
    plt.imshow(cv2.cvtColor(img_with_boxes, cv2.COLOR_BGR2RGB))
    plt.title("OCR Results with Bounding Boxes")
    plt.axis('off')
    plt.show()

# Advanced OCR techniques
print("\n--- Advanced OCR Techniques ---")

def advanced_preprocessing(img):
    """Advanced preprocessing techniques"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Adaptive threshold (better for varying lighting)
    adaptive_thresh = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
    )
    
    # Deskewing (correct rotation)
    def deskew(image):
        coords = np.column_stack(np.where(image > 0))
        angle = cv2.minAreaRect(coords)[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        (h, w) = image.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(image, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        return rotated
    
    deskewed = deskew(adaptive_thresh)
    
    return adaptive_thresh, deskewed

if original_img is not None:
    adaptive, deskewed = advanced_preprocessing(original_img)
    
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 3, 1)
    plt.imshow(cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB))
    plt.title('Original')
    plt.axis('off')
    
    plt.subplot(1, 3, 2)
    plt.imshow(adaptive, cmap='gray')
    plt.title('Adaptive Threshold')
    plt.axis('off')
    
    plt.subplot(1, 3, 3)
    plt.imshow(deskewed, cmap='gray')
    plt.title('Deskewed')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

# OCR for different languages
print("\n--- Multi-language OCR ---")

def multilang_ocr(img, languages='eng'):
    """Perform OCR with different language models"""
    try:
        # Available languages: eng, deu, fra, spa, chi_sim, etc.
        config = f'-l {languages}'
        text = pytesseract.image_to_string(img, config=config)
        return text
    except Exception as e:
        print(f"Multi-language OCR error: {e}")
        return None

# Common OCR challenges and solutions
print("""
Common OCR Challenges and Solutions:
===================================

1. Poor Image Quality:
   - Solution: Preprocessing (blur, sharpen, denoise)

2. Low Contrast:
   - Solution: Histogram equalization, adaptive thresholding

3. Skewed Text:
   - Solution: Deskewing algorithms

4. Multiple Fonts/Sizes:
   - Solution: Train custom models, use ensemble methods

5. Background Noise:
   - Solution: Morphological operations, edge detection

6. Handwritten Text:
   - Solution: Specialized models (LSTM, CNN), data augmentation

7. Multiple Languages:
   - Solution: Language detection, multi-language models

Best Practices:
- Always preprocess images
- Use appropriate Tesseract configuration
- Validate results with confidence scores
- Post-process with spell checking
- Consider context-specific models
""")

print("\n--- Exercises ---")
# TODO: Create OCR for different document types (receipts, forms)
# TODO: Implement automatic document orientation detection
# TODO: Build a simple document scanner app