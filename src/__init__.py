"""
Shark & Predatory Fish Detection Package

A real-time computer vision system for detecting and counting sharks 
and other predatory fish using YOLOv8 and OpenCV.
"""

__version__ = "1.0.0"
__author__ = "Shark Detection Team"
__email__ = "contact@sharkdetection.com"

from src.fish_detector import FishDetector
from src.video_processor import VideoProcessor
from src.config import Config

__all__ = [
    "FishDetector",
    "VideoProcessor", 
    "Config"
]
