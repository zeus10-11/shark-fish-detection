"""
Setup script for the Shark & Predatory Fish Detection system.
"""

import os
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible."""
    major, minor = sys.version_info[:2]
    if major < 3 or (major == 3 and minor < 8):
        print(f"Error: Python 3.8+ required, found {major}.{minor}")
        return False
    print(f"✓ Python {major}.{minor} is compatible")
    return True


def create_virtual_environment():
    """Create virtual environment if it doesn't exist."""
    venv_path = Path('.venv')
    
    if venv_path.exists():
        print("✓ Virtual environment already exists")
        return True
    
    try:
        print("Creating virtual environment...")
        subprocess.run([sys.executable, '-m', 'venv', '.venv'], check=True)
        print("✓ Virtual environment created")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to create virtual environment: {e}")
        return False


def get_pip_command():
    """Get the correct pip command for the platform."""
    if sys.platform == 'win32':
        return ['.venv\\Scripts\\pip.exe']
    else:
        return ['.venv/bin/pip']


def install_requirements():
    """Install Python requirements."""
    requirements_file = Path('requirements.txt')
    
    if not requirements_file.exists():
        print("✗ requirements.txt not found")
        return False
    
    try:
        print("Installing requirements...")
        pip_cmd = get_pip_command()
        subprocess.run(pip_cmd + ['install', '-r', 'requirements.txt'], check=True)
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install requirements: {e}")
        return False


def download_default_model():
    """Download default YOLOv8 model."""
    models_dir = Path('models')
    models_dir.mkdir(exist_ok=True)
    
    model_path = models_dir / 'yolov8n.pt'
    
    if model_path.exists():
        print("✓ Default model already exists")
        return True
    
    try:
        print("Downloading default YOLOv8 model...")
        
        # The model will be downloaded automatically by ultralytics on first use
        # We'll create a simple script to trigger the download
        download_script = '''
import sys
sys.path.append("src")
from fish_detector import FishDetector
from config import Config

config = Config()
detector = FishDetector(model_path="yolov8n.pt", config=config)
print("Model downloaded successfully!")
'''
        
        # Write temporary script
        temp_script = Path('temp_download.py')
        with open(temp_script, 'w') as f:
            f.write(download_script)
        
        # Run the script with the virtual environment Python
        if sys.platform == 'win32':
            python_cmd = ['.venv\\Scripts\\python.exe']
        else:
            python_cmd = ['.venv/bin/python']
        
        subprocess.run(python_cmd + [str(temp_script)], check=True)
        
        # Clean up
        temp_script.unlink()
        
        print("✓ Default model downloaded")
        return True
        
    except Exception as e:
        print(f"Warning: Could not download model automatically: {e}")
        print("The model will be downloaded on first use")
        return True


def create_directories():
    """Create necessary directories."""
    directories = [
        'data/sample_videos',
        'data/images', 
        'data/datasets',
        'output/videos',
        'output/images',
        'models',
        'logs'
    ]
    
    for dir_path in directories:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    
    print("✓ Directory structure created")
    return True


def create_sample_files():
    """Create sample configuration and script files."""
    # Create a sample test script
    test_script = Path('test_installation.py')
    
    test_content = '''#!/usr/bin/env python3
"""
Test script to verify installation.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def test_imports():
    """Test if all modules can be imported."""
    try:
        from config import Config
        print("✓ Config module imported")
        
        from utils import draw_bounding_box
        print("✓ Utils module imported")
        
        from fish_detector import FishDetector
        print("✓ FishDetector imported")
        
        from video_processor import VideoProcessor
        print("✓ VideoProcessor imported")
        
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_dependencies():
    """Test if key dependencies are available."""
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__}")
        
        import numpy as np
        print(f"✓ NumPy {np.__version__}")
        
        import torch
        print(f"✓ PyTorch {torch.__version__}")
        
        try:
            from ultralytics import YOLO
            print("✓ Ultralytics YOLO available")
        except ImportError:
            print("⚠ Ultralytics not available - will be installed on first use")
        
        return True
    except ImportError as e:
        print(f"✗ Dependency error: {e}")
        return False

def test_config():
    """Test configuration loading."""
    try:
        from config import Config
        config = Config()
        print(f"✓ Configuration loaded")
        print(f"  Model path: {config.model_path}")
        print(f"  Confidence threshold: {config.confidence_threshold}")
        print(f"  Target species: {config.target_species}")
        return True
    except Exception as e:
        print(f"✗ Configuration error: {e}")
        return False

if __name__ == "__main__":
    print("=== Shark Detection Installation Test ===")
    print()
    
    all_tests_passed = True
    
    print("Testing imports...")
    if not test_imports():
        all_tests_passed = False
    
    print("\\nTesting dependencies...")
    if not test_dependencies():
        all_tests_passed = False
    
    print("\\nTesting configuration...")
    if not test_config():
        all_tests_passed = False
    
    print("\\n" + "="*45)
    if all_tests_passed:
        print("✓ All tests passed! Installation is ready.")
        print()
        print("To start using the system:")
        print("  python src/detect_fish.py --source 0")
        print("  or")
        print("  python examples.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        sys.exit(1)
'''
    
    with open(test_script, 'w') as f:
        f.write(test_content)
    
    print("✓ Test script created")
    return True


def main():
    """Main setup function."""
    print("=== Shark & Predatory Fish Detection Setup ===")
    print()
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Create virtual environment
    if not create_virtual_environment():
        return False
    
    # Install requirements
    if not install_requirements():
        return False
    
    # Create directories
    if not create_directories():
        return False
    
    # Create sample files
    if not create_sample_files():
        return False
    
    # Try to download model (optional)
    download_default_model()
    
    print()
    print("=" * 50)
    print("✓ Setup completed successfully!")
    print()
    print("Next steps:")
    print("1. Activate virtual environment:")
    if sys.platform == 'win32':
        print("   .venv\\Scripts\\activate")
    else:
        print("   source .venv/bin/activate")
    
    print("2. Test installation:")
    print("   python test_installation.py")
    
    print("3. Start detection:")
    print("   python src/detect_fish.py --source 0")
    
    print("4. Or run examples:")
    print("   python examples.py")
    
    return True


if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)