"""
Configuration module for Shark & Predatory Fish Detection system.
"""

import os
import yaml
from typing import Dict, List, Any
from pathlib import Path


class Config:
    """Configuration manager for the fish detection system."""
    
    def __init__(self, config_path: str = None):
        """
        Initialize configuration.
        
        Args:
            config_path: Path to configuration YAML file
        """
        self.config_path = config_path or self._get_default_config_path()
        self.config = self._load_config()
        
    def _get_default_config_path(self) -> str:
        """Get default configuration file path."""
        current_dir = Path(__file__).parent.parent
        return str(current_dir / "config" / "detection_config.yaml")
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as file:
                    return yaml.safe_load(file)
            else:
                return self._get_default_config()
        except Exception as e:
            print(f"Error loading config: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration settings."""
        return {
            'model': {
                'path': 'models/yolov8n.pt',  # Default YOLOv8 nano model
                'confidence_threshold': 0.5,
                'iou_threshold': 0.4,
                'device': 'auto',  # 'auto', 'cpu', 'cuda:0'
                'half_precision': False
            },
            'detection': {
                'target_species': [
                    'fish',  # Generic fish class from COCO
                    'shark',
                    'barracuda', 
                    'grouper',
                    'tuna'
                ],
                'track_objects': True,
                'max_age': 30,  # Max frames to keep track
                'min_hits': 3   # Min detections before confirming track
            },
            'video': {
                'input_size': [640, 640],  # [width, height]
                'fps': 30,
                'codec': 'mp4v',
                'quality': 90
            },
            'display': {
                'show_confidence': True,
                'show_count': True,
                'show_fps': True,
                'line_thickness': 2,
                'font_scale': 0.6,
                'colors': {
                    'shark': [0, 0, 255],      # Red
                    'barracuda': [255, 165, 0], # Orange  
                    'grouper': [0, 255, 0],     # Green
                    'tuna': [255, 0, 255],      # Magenta
                    'fish': [0, 255, 255]      # Cyan
                }
            },
            'output': {
                'save_video': False,
                'save_images': False,
                'output_dir': 'output',
                'video_dir': 'output/videos',
                'image_dir': 'output/images'
            }
        }
    
    def get(self, key: str, default=None):
        """Get configuration value by key."""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """Set configuration value by key."""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def save(self, path: str = None):
        """Save configuration to file."""
        save_path = path or self.config_path
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        try:
            with open(save_path, 'w', encoding='utf-8') as file:
                yaml.dump(self.config, file, default_flow_style=False, indent=2)
            print(f"Configuration saved to {save_path}")
        except Exception as e:
            print(f"Error saving config: {e}")
    
    @property
    def model_path(self) -> str:
        """Get model path."""
        return self.get('model.path', 'models/yolov8n.pt')
    
    @property
    def confidence_threshold(self) -> float:
        """Get confidence threshold."""
        return self.get('model.confidence_threshold', 0.5)
    
    @property
    def iou_threshold(self) -> float:
        """Get IoU threshold."""
        return self.get('model.iou_threshold', 0.4)
    
    @property
    def target_species(self) -> List[str]:
        """Get target species list."""
        return self.get('detection.target_species', ['fish'])
    
    @property
    def input_size(self) -> List[int]:
        """Get input size."""
        return self.get('video.input_size', [640, 640])
    
    @property
    def device(self) -> str:
        """Get device setting."""
        return self.get('model.device', 'auto')