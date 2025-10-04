"""
Main detection script for Shark & Predatory Fish Detection system.

Usage:
    python detect_fish.py --source 0                    # Webcam
    python detect_fish.py --source video.mp4            # Video file
    python detect_fish.py --source http://url           # IP camera
    python detect_fish.py --source 0 --save --conf 0.6  # Save with custom confidence
"""

import argparse
import sys
import os
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from src.fish_detector import FishDetector
    from src.video_processor import VideoProcessor
    from src.config import Config
    from src import utils
except ImportError as e:
    print(f"Import error: {e}")
    print("Please ensure all dependencies are installed:")
    print("pip install -r requirements.txt")
    sys.exit(1)


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Shark & Predatory Fish Detection System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Webcam detection
  python detect_fish.py --source 0
  
  # Video file detection
  python detect_fish.py --source path/to/video.mp4
  
  # IP camera stream
  python detect_fish.py --source "http://192.168.1.100:8080/video"
  
  # Batch processing with custom settings
  python detect_fish.py --source videos/ --conf 0.6 --iou 0.4 --save
  
  # Camera with recording
  python detect_fish.py --source 0 --save --output output_video.mp4

Controls:
  q - Quit
  r - Reset statistics
  s - Save screenshot
        """
    )
    
    # Input source
    parser.add_argument(
        '--source', '-s',
        type=str,
        default='0',
        help='Video source: camera index (0), video file path, or URL'
    )
    
    # Model settings
    parser.add_argument(
        '--model', '-m',
        type=str,
        default=None,
        help='Path to YOLOv8 model file'
    )
    
    parser.add_argument(
        '--conf', '-c',
        type=float,
        default=0.5,
        help='Confidence threshold (0.0-1.0)'
    )
    
    parser.add_argument(
        '--iou',
        type=float,
        default=0.4,
        help='IoU threshold for NMS (0.0-1.0)'
    )
    
    parser.add_argument(
        '--device',
        type=str,
        default='auto',
        choices=['auto', 'cpu', 'cuda', 'cuda:0', 'cuda:1'],
        help='Device to run inference on'
    )
    
    # Output settings
    parser.add_argument(
        '--save',
        action='store_true',
        help='Save output video'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Output video path'
    )
    
    parser.add_argument(
        '--no-display',
        action='store_true',
        help='Run without display (headless mode)'
    )
    
    # Detection settings
    parser.add_argument(
        '--species',
        type=str,
        nargs='+',
        default=None,
        help='Target species to detect (e.g., shark barracuda tuna)'
    )
    
    parser.add_argument(
        '--track',
        action='store_true',
        default=True,
        help='Enable object tracking'
    )
    
    parser.add_argument(
        '--no-track',
        action='store_true',
        help='Disable object tracking'
    )
    
    # Configuration
    parser.add_argument(
        '--config',
        type=str,
        default=None,
        help='Path to configuration YAML file'
    )
    
    parser.add_argument(
        '--duration',
        type=float,
        default=None,
        help='Maximum processing duration in seconds'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Verbose output'
    )
    
    return parser.parse_args()


def setup_config(args):
    """Setup configuration from arguments."""
    # Load base config
    config = Config(args.config) if args.config else Config()
    
    # Override with command line arguments
    if args.model:
        config.set('model.path', args.model)
    
    if args.conf:
        config.set('model.confidence_threshold', args.conf)
    
    if args.iou:
        config.set('model.iou_threshold', args.iou)
    
    if args.device:
        config.set('model.device', args.device)
    
    if args.species:
        config.set('detection.target_species', args.species)
    
    if args.no_track:
        config.set('detection.track_objects', False)
    elif args.track:
        config.set('detection.track_objects', True)
    
    if args.save:
        config.set('output.save_video', True)
    
    return config


def validate_source(source: str) -> str:
    """Validate and prepare video source."""
    # Check if it's a camera index
    if isinstance(source, str) and source.isdigit():
        return int(source)
    elif isinstance(source, int):
        return source
    
    # Check if it's a file path
    if os.path.isfile(source):
        return source
    
    # Check if it's a directory (for batch processing)
    if os.path.isdir(source):
        print(f"Directory processing not yet implemented: {source}")
        return None
    
    # Check if it's a URL
    if source.startswith(('http://', 'https://', 'rtsp://', 'rtmp://')):
        return source
    
    print(f"Invalid source: {source}")
    return None


def main():
    """Main function."""
    print("=== Shark & Predatory Fish Detection System ===")
    print("Press 'q' to quit, 'r' to reset statistics, 's' to save screenshot")
    print()
    
    # Parse arguments
    args = parse_arguments()
    
    if args.verbose:
        print(f"Arguments: {vars(args)}")
    
    # Validate source
    source = validate_source(args.source)
    if source is None:
        print("Error: Invalid video source")
        return 1
    
    # Setup configuration
    config = setup_config(args)
    
    if args.verbose:
        print(f"Model path: {config.model_path}")
        print(f"Confidence threshold: {config.confidence_threshold}")
        print(f"IoU threshold: {config.iou_threshold}")
        print(f"Target species: {config.target_species}")
        print(f"Device: {config.device}")
    
    try:
        # Initialize detector
        print("Initializing fish detector...")
        detector = FishDetector(
            model_path=config.model_path,
            config=config,
            device=config.device
        )
        
        # Initialize video processor
        print("Initializing video processor...")
        processor = VideoProcessor(detector, config)
        
        # Process video
        print(f"Starting detection on source: {source}")
        
        success = processor.process_video(
            source=source,
            output_path=args.output,
            display=not args.no_display,
            save=args.save
        )
        
        if success:
            print("Detection completed successfully!")
            return 0
        else:
            print("Detection failed!")
            return 1
            
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        return 0
    
    except Exception as e:
        print(f"Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)