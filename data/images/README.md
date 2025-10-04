# Test Images for Shark Detection

This directory contains test images for the fish detection system.

## Image Sources

For testing purposes, you can use images from:

### Free Stock Photo Sites:
1. **Unsplash** (https://unsplash.com/s/photos/underwater-fish)
2. **Pexels** (https://www.pexels.com/search/underwater%20fish/)
3. **Pixabay** (https://pixabay.com/images/search/underwater%20fish/)

### Sample Image Types:
- `shark_01.jpg` - Clear shark images
- `barracuda_school.jpg` - Group of barracuda
- `tropical_reef.jpg` - Mixed tropical fish
- `deep_sea_predators.jpg` - Deep water predatory fish
- `coral_reef_life.jpg` - General reef fish

### Supported Formats:
- JPEG/JPG (recommended)
- PNG
- BMP
- TIFF

### Image Quality Guidelines:
- Resolution: 640x640 pixels or higher
- Clear visibility of fish
- Good contrast underwater
- Multiple fish species preferred for testing

## Usage

### Single Image Detection:
```bash
python examples.py
# Select option 3 for batch processing
```

### Manual Processing:
```python
from src.fish_detector import FishDetector
import cv2

detector = FishDetector()
image = cv2.imread("data/images/your_image.jpg")
detections = detector.detect(image)
result = detector.draw_detections(image, detections)
cv2.imwrite("output/images/result.jpg", result)
```

## Copyright Notice

Ensure all images used are either:
- Royalty-free
- Creative Commons licensed
- Self-captured
- Properly licensed for your use case