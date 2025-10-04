# Shark Prey Fish Detection

A real-time computer vision system for detecting and counting fish species that sharks typically hunt, using YOLOv8 and OpenCV. This system helps marine biologists and researchers study shark feeding behavior, prey abundance, and marine ecosystem dynamics.

## Features

- **Real-time Prey Detection**: Live detection of shark prey species from camera or video feeds
- **Multiple Prey Species**: Support for detecting various fish species that sharks hunt
- **Ecosystem Analysis**: Automatic counting and tracking of prey fish populations
- **Behavioral Studies**: Identification of different prey fish for shark behavior research
- **Performance Metrics**: Real-time FPS and detection confidence display
- **Recording Capability**: Save annotated video output for analysis
- **Marine Biology Focus**: Specialized for shark prey identification and abundance studies

## Project Structure

```
shark_fish_detection/
├── src/
│   ├── __init__.py
│   ├── detect_fish.py          # Main detection script
│   ├── fish_detector.py        # Core detection class
│   ├── video_processor.py      # Video processing utilities
│   ├── utils.py               # Helper functions
│   └── config.py              # Configuration settings
├── models/
│   ├── yolov8_fish.pt         # Pre-trained YOLOv8 model
│   └── custom_fish_model.pt   # Custom trained model (optional)
├── data/
│   ├── sample_videos/         # Sample test videos
│   ├── images/               # Test images
│   └── datasets/             # Training datasets (if available)
├── config/
│   └── detection_config.yaml  # Detection configuration
├── output/
│   ├── videos/               # Processed video outputs
│   └── images/               # Processed image outputs
├── requirements.txt
└── README.md
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd shark_fish_detection
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

### Basic Detection from Webcam
```bash
python src/detect_fish.py --source 0
```

### Detection from Video File
```bash
python src/detect_fish.py --source data/sample_videos/underwater_video.mp4
```

### Detection with Custom Confidence Threshold
```bash
python src/detect_fish.py --source 0 --conf 0.5 --save
```

## Usage Examples

### Command Line Interface

```bash
# Real-time webcam detection
python src/detect_fish.py --source 0

# Video file processing
python src/detect_fish.py --source path/to/video.mp4

# IP camera stream
python src/detect_fish.py --source "http://192.168.1.100:8080/video"

# Batch processing with custom settings
python src/detect_fish.py --source data/sample_videos/ --conf 0.6 --iou 0.4 --save
```

### Python API

```python
from src.fish_detector import FishDetector
from src.video_processor import VideoProcessor

# Initialize detector
detector = FishDetector(model_path="models/yolov8_fish.pt")

# Process video
processor = VideoProcessor(detector)
processor.process_video("input_video.mp4", "output_video.mp4")
```

## Configuration

Edit `config/detection_config.yaml` to customize detection parameters:

```yaml
model:
  path: "models/yolov8_fish.pt"
  confidence_threshold: 0.5
  iou_threshold: 0.4

detection:
  target_species:
    - "shark"
    - "barracuda"
    - "grouper"
    - "tuna"
  
display:
  show_confidence: true
  show_count: true
  line_thickness: 2
```

## Model Information

The system uses YOLOv8 for object detection. You can use:

1. **Pre-trained COCO model**: General object detection (limited fish species)
2. **Custom fish model**: Specialized model for marine life detection
3. **Fine-tuned model**: Your own trained model for specific species

## Supported Prey Species

### 🐟 **Primary Shark Prey Fish:**
- **Tuna** (bluefin, yellowfin, skipjack)
- **Mackerel** (common shark prey)
- **Sardines** (small schooling fish)
- **Anchovies** (bait fish)
- **Herring** (schooling prey)
- **Salmon** (migratory fish)
- **Bonito** (tuna family)
- **Yellowtail** (fast-swimming prey)
- **Mahi-mahi** (dolphinfish)

### 🦭 **Marine Mammal Prey:**
- **Seals** (major shark prey)
- **Sea lions** (large marine mammals)

### 🐠 **Reef and Bottom Prey:**
- **Snapper** (reef fish)
- **Grouper** (large reef fish)
- **Sea bass** (bottom dwellers)

### 🦑 **Other Prey:**
- **Rays and skates** (cartilaginous fish)
- **Squid** (cephalopods)
- **Barracuda** (also prey when young)

## Performance

- **Real-time processing**: 30+ FPS on modern GPUs
- **CPU fallback**: 5-15 FPS on CPU-only systems
- **Memory usage**: ~2-4GB GPU memory for inference

## Requirements

- Python 3.8+
- OpenCV 4.5+
- PyTorch 1.12+
- Ultralytics YOLOv8
- CUDA (optional, for GPU acceleration)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [OpenCV](https://opencv.org/)
- Marine biology community for fish identification expertise

## Troubleshooting

### Common Issues

1. **Model not found**: Ensure model files are in the `models/` directory
2. **Camera access denied**: Check camera permissions and close other applications using the camera
3. **Low FPS**: Consider reducing input resolution or using GPU acceleration
4. **Memory errors**: Reduce batch size or input resolution

### Performance Optimization

- Use GPU acceleration with CUDA
- Optimize input resolution for your hardware
- Adjust confidence thresholds for better speed/accuracy trade-off
- Use model quantization for edge deployment
