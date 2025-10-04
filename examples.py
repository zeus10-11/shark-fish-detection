"""
Example usage scripts for the Shark & Predatory Fish Detection system.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from fish_detector import FishDetector
from video_processor import VideoProcessor
from config import Config
import cv2


def example_webcam_detection():
    """Example: Real-time webcam detection."""
    print("Example: Webcam Detection")
    print("Press 'q' to quit")
    
    # Initialize components
    config = Config()
    detector = FishDetector(config=config)
    processor = VideoProcessor(detector, config)
    
    # Process webcam
    processor.process_camera(
        camera_index=0,
        display=True,
        save=False
    )


def example_video_file_detection():
    """Example: Video file detection."""
    print("Example: Video File Detection")
    
    # You would replace this with an actual video file path
    video_path = "data/sample_videos/underwater_footage.mp4"
    
    # Check if file exists
    if not Path(video_path).exists():
        print(f"Video file not found: {video_path}")
        print("Please add a video file to test with.")
        return
    
    # Initialize components
    config = Config()
    detector = FishDetector(config=config)
    processor = VideoProcessor(detector, config)
    
    # Process video file
    processor.process_video(
        source=video_path,
        display=True,
        save=True
    )


def example_batch_detection():
    """Example: Batch processing of images."""
    print("Example: Batch Image Detection")
    
    import os
    from utils import ensure_directory
    
    # Setup paths
    input_dir = "data/images"
    output_dir = "output/images"
    ensure_directory(output_dir)
    
    # Initialize detector
    config = Config()
    detector = FishDetector(config=config)
    
    # Process all images in directory
    if not Path(input_dir).exists():
        print(f"Input directory not found: {input_dir}")
        print("Please add some images to test with.")
        return
    
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(Path(input_dir).glob(f"*{ext}"))
        image_files.extend(Path(input_dir).glob(f"*{ext.upper()}"))
    
    if not image_files:
        print(f"No images found in {input_dir}")
        return
    
    print(f"Processing {len(image_files)} images...")
    
    for image_path in image_files:
        print(f"Processing: {image_path.name}")
        
        # Load image
        image = cv2.imread(str(image_path))
        if image is None:
            print(f"Failed to load: {image_path}")
            continue
        
        # Detect fish
        detections = detector.detect(image)
        
        # Draw detections
        result_image = detector.draw_detections(image, detections)
        
        # Save result
        output_path = Path(output_dir) / f"detected_{image_path.name}"
        cv2.imwrite(str(output_path), result_image)
        
        print(f"  Found {len(detections)} fish")
        print(f"  Saved: {output_path}")


def example_custom_configuration():
    """Example: Using custom configuration."""
    print("Example: Custom Configuration")
    
    # Create custom config
    config = Config()
    
    # Modify settings
    config.set('model.confidence_threshold', 0.7)  # Higher confidence
    config.set('detection.target_species', ['shark', 'barracuda'])  # Only specific species
    config.set('display.show_confidence', True)
    config.set('output.save_video', True)
    
    # Initialize with custom config
    detector = FishDetector(config=config)
    processor = VideoProcessor(detector, config)
    
    print("Custom configuration loaded:")
    print(f"  Confidence threshold: {config.confidence_threshold}")
    print(f"  Target species: {config.target_species}")
    
    # Process webcam with custom settings
    processor.process_camera(camera_index=0)


def example_model_comparison():
    """Example: Compare different YOLO models."""
    print("Example: Model Comparison")
    
    models = [
        'yolov8n.pt',  # Nano - fastest
        'yolov8s.pt',  # Small
        'yolov8m.pt',  # Medium
        'yolov8l.pt',  # Large
        'yolov8x.pt'   # Extra Large - most accurate
    ]
    
    config = Config()
    
    for model_name in models:
        print(f"\nTesting model: {model_name}")
        
        try:
            # Initialize detector with specific model
            detector = FishDetector(model_path=model_name, config=config)
            
            print(f"  Model loaded successfully: {model_name}")
            print(f"  Model classes: {len(detector.model.names) if detector.model else 'Unknown'}")
            
        except Exception as e:
            print(f"  Failed to load {model_name}: {e}")


if __name__ == "__main__":
    print("Shark & Predatory Fish Detection - Examples")
    print("==========================================")
    
    examples = {
        '1': ('Webcam Detection', example_webcam_detection),
        '2': ('Video File Detection', example_video_file_detection), 
        '3': ('Batch Image Processing', example_batch_detection),
        '4': ('Custom Configuration', example_custom_configuration),
        '5': ('Model Comparison', example_model_comparison)
    }
    
    print("\nAvailable examples:")
    for key, (name, _) in examples.items():
        print(f"  {key}: {name}")
    
    choice = input("\nSelect example (1-5) or 'q' to quit: ").strip()
    
    if choice.lower() == 'q':
        print("Goodbye!")
    elif choice in examples:
        name, func = examples[choice]
        print(f"\nRunning: {name}")
        print("-" * 40)
        func()
    else:
        print("Invalid choice!")