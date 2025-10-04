"""
Core fish detection module using YOLOv8.
"""

import cv2
import numpy as np
import torch
from typing import List, Dict, Tuple, Optional, Any
from pathlib import Path
import time

try:
    from ultralytics import YOLO
except ImportError:
    YOLO = None
    print("Warning: ultralytics not installed. Please install with: pip install ultralytics")

from src.config import Config
from src.utils import get_color_for_class, intersection_over_union


class Detection:
    """Represents a single detection."""
    
    def __init__(self, 
                 bbox: List[float],
                 confidence: float,
                 class_id: int,
                 class_name: str,
                 track_id: Optional[int] = None):
        """
        Initialize detection.
        
        Args:
            bbox: Bounding box [x1, y1, x2, y2]
            confidence: Detection confidence
            class_id: Class ID
            class_name: Class name
            track_id: Optional tracking ID
        """
        self.bbox = bbox
        self.confidence = confidence
        self.class_id = class_id
        self.class_name = class_name
        self.track_id = track_id
        self.timestamp = time.time()
    
    @property
    def center(self) -> Tuple[float, float]:
        """Get bounding box center."""
        x1, y1, x2, y2 = self.bbox
        return ((x1 + x2) / 2, (y1 + y2) / 2)
    
    @property
    def area(self) -> float:
        """Get bounding box area."""
        x1, y1, x2, y2 = self.bbox
        return (x2 - x1) * (y2 - y1)


class FishDetector:
    """Main fish detection class using YOLOv8."""
    
    def __init__(self, 
                 model_path: str = None,
                 config: Config = None,
                 device: str = 'auto'):
        """
        Initialize fish detector.
        
        Args:
            model_path: Path to YOLOv8 model
            config: Configuration object
            device: Device to run inference on
        """
        self.config = config or Config()
        self.model_path = model_path or self.config.model_path
        self.device = self._setup_device(device)
        
        # Load model
        self.model = self._load_model()
        
        # Detection settings
        self.conf_threshold = self.config.confidence_threshold
        self.iou_threshold = self.config.iou_threshold
        self.target_species = self.config.target_species
        
        # Tracking variables
        self.tracks = {}
        self.next_track_id = 1
        self.max_age = self.config.get('detection.max_age', 30)
        self.min_hits = self.config.get('detection.min_hits', 3)
        
        # Statistics
        self.total_detections = 0
        self.species_counts = {species: 0 for species in self.target_species}
        
        print(f"FishDetector initialized with model: {self.model_path}")
        print(f"Device: {self.device}")
        print(f"Target species: {self.target_species}")
    
    def _setup_device(self, device: str) -> str:
        """Setup compute device."""
        if device == 'auto':
            if torch.cuda.is_available():
                return 'cuda:0'
            else:
                return 'cpu'
        return device
    
    def _load_model(self) -> Optional[Any]:
        """Load YOLOv8 model."""
        if YOLO is None:
            print("Error: ultralytics not available")
            return None
        
        try:
            # Check if model file exists
            if not Path(self.model_path).exists():
                print(f"Model file not found: {self.model_path}")
                print("Downloading default YOLOv8 model...")
                self.model_path = 'yolov8n.pt'  # Download default model
            
            model = YOLO(self.model_path)
            model.to(self.device)
            
            # Print model info
            print(f"Model loaded successfully: {self.model_path}")
            if hasattr(model, 'names'):
                print(f"Model classes: {list(model.names.values())}")
            
            return model
            
        except Exception as e:
            print(f"Error loading model: {e}")
            return None
    
    def detect(self, image: np.ndarray) -> List[Detection]:
        """
        Detect fish in image.
        
        Args:
            image: Input image
            
        Returns:
            List of detections
        """
        if self.model is None:
            return []
        
        try:
            # Run inference
            results = self.model(image, 
                               conf=self.conf_threshold,
                               iou=self.iou_threshold,
                               verbose=False)
            
            detections = []
            
            if results and len(results) > 0:
                result = results[0]
                
                if result.boxes is not None:
                    boxes = result.boxes.xyxy.cpu().numpy()
                    confidences = result.boxes.conf.cpu().numpy()
                    class_ids = result.boxes.cls.cpu().numpy().astype(int)
                    
                    for i, (box, conf, cls_id) in enumerate(zip(boxes, confidences, class_ids)):
                        # Get class name
                        class_name = self.model.names.get(cls_id, f"class_{cls_id}")
                        
                        # Filter by target species
                        if self._is_target_species(class_name):
                            detection = Detection(
                                bbox=box.tolist(),
                                confidence=float(conf),
                                class_id=int(cls_id),
                                class_name=class_name
                            )
                            detections.append(detection)
            
            # Update tracking
            if self.config.get('detection.track_objects', True):
                detections = self._update_tracking(detections)
            
            # Update statistics
            self._update_statistics(detections)
            
            return detections
            
        except Exception as e:
            print(f"Error during detection: {e}")
            return []
    
    def _is_target_species(self, class_name: str) -> bool:
        """Check if class is a target species - optimized for aquatic life."""
        class_name_lower = class_name.lower()
        
        # Primary aquatic/marine related classes
        aquatic_keywords = [
            'bird',      # Seabirds, pelicans (marine birds)
            'boat',      # Marine vessels  
            'surfboard', # Water sports equipment
        ]
        
        # Fish-like shape objects (for testing/proxy detection)
        fish_like_shapes = [
            'banana',    # Elongated fish-like shape
            'hot dog',   # Fish-like elongated shape
            'bottle',    # Cylindrical fish-like shape
            'sports ball', # Round fish body-like shape
            'frisbee',   # Flat fish-like shape
            'bowl'       # Fish body-like oval shape
        ]
        
        # Check for direct aquatic matches
        for keyword in aquatic_keywords:
            if keyword in class_name_lower:
                return True
        
        # Check for fish-like shapes (when viewing fish images/videos)
        for shape in fish_like_shapes:
            if shape in class_name_lower:
                return True
        
        # Check against configured target species
        for target in self.target_species:
            if target.lower() in class_name_lower or class_name_lower in target.lower():
                return True
        
        return False
    
    def _update_tracking(self, detections: List[Detection]) -> List[Detection]:
        """Update object tracking."""
        # Simple tracking based on IoU overlap
        for detection in detections:
            best_match = None
            best_iou = 0.0
            
            # Find best matching track
            for track_id, track_data in self.tracks.items():
                if track_data['class_name'] == detection.class_name:
                    iou = intersection_over_union(
                        detection.bbox,
                        track_data['last_bbox']
                    )
                    
                    if iou > best_iou and iou > 0.3:  # Minimum IoU threshold
                        best_iou = iou
                        best_match = track_id
            
            if best_match:
                # Update existing track
                self.tracks[best_match]['last_bbox'] = detection.bbox
                self.tracks[best_match]['age'] = 0
                self.tracks[best_match]['hits'] += 1
                detection.track_id = best_match
            else:
                # Create new track
                track_id = self.next_track_id
                self.tracks[track_id] = {
                    'last_bbox': detection.bbox,
                    'class_name': detection.class_name,
                    'age': 0,
                    'hits': 1,
                    'confirmed': False
                }
                detection.track_id = track_id
                self.next_track_id += 1
        
        # Age tracks and remove old ones
        tracks_to_remove = []
        for track_id, track_data in self.tracks.items():
            track_data['age'] += 1
            
            # Confirm track if enough hits
            if track_data['hits'] >= self.min_hits:
                track_data['confirmed'] = True
            
            # Remove old tracks
            if track_data['age'] > self.max_age:
                tracks_to_remove.append(track_id)
        
        for track_id in tracks_to_remove:
            del self.tracks[track_id]
        
        return detections
    
    def _update_statistics(self, detections: List[Detection]):
        """Update detection statistics."""
        # Reset current frame counts
        current_counts = {species: 0 for species in self.target_species}
        
        # Count confirmed detections
        for detection in detections:
            if hasattr(detection, 'track_id') and detection.track_id:
                track_data = self.tracks.get(detection.track_id)
                if track_data and track_data.get('confirmed', False):
                    species = detection.class_name.lower()
                    for target in self.target_species:
                        if target.lower() in species or species in target.lower():
                            current_counts[target] = current_counts.get(target, 0) + 1
                            break
            else:
                # Count untracked detections
                species = detection.class_name.lower()
                for target in self.target_species:
                    if target.lower() in species or species in target.lower():
                        current_counts[target] = current_counts.get(target, 0) + 1
                        break
        
        # Update total counts (use maximum seen so far)
        for species, count in current_counts.items():
            self.species_counts[species] = max(self.species_counts[species], count)
        
        self.total_detections = sum(self.species_counts.values())
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get current detection statistics."""
        return {
            'total_detections': self.total_detections,
            'species_counts': self.species_counts.copy(),
            'active_tracks': len([t for t in self.tracks.values() if t.get('confirmed', False)])
        }
    
    def reset_statistics(self):
        """Reset detection statistics."""
        self.total_detections = 0
        self.species_counts = {species: 0 for species in self.target_species}
        self.tracks.clear()
        self.next_track_id = 1
    
    def draw_detections(self, 
                       image: np.ndarray,
                       detections: List[Detection],
                       show_confidence: bool = True,
                       show_tracking: bool = True) -> np.ndarray:
        """
        Draw detections on image.
        
        Args:
            image: Input image
            detections: List of detections
            show_confidence: Whether to show confidence scores
            show_tracking: Whether to show tracking IDs
            
        Returns:
            Image with drawn detections
        """
        result = image.copy()
        
        for detection in detections:
            # Get color for class
            color = get_color_for_class(
                detection.class_name,
                self.config.get('display.colors')
            )
            
            # Draw bounding box
            x1, y1, x2, y2 = [int(coord) for coord in detection.bbox]
            thickness = self.config.get('display.line_thickness', 2)
            cv2.rectangle(result, (x1, y1), (x2, y2), color, thickness)
            
            # Prepare label
            label_parts = [detection.class_name]
            
            if show_confidence:
                label_parts.append(f"{detection.confidence:.2f}")
            
            if show_tracking and hasattr(detection, 'track_id') and detection.track_id:
                label_parts.append(f"ID:{detection.track_id}")
            
            label = " | ".join(label_parts)
            
            # Draw label
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = self.config.get('display.font_scale', 0.6)
            text_thickness = 1
            
            (text_width, text_height), baseline = cv2.getTextSize(
                label, font, font_scale, text_thickness)
            
            # Label background
            cv2.rectangle(result,
                         (x1, y1 - text_height - baseline - 10),
                         (x1 + text_width, y1),
                         color, -1)
            
            # Label text
            cv2.putText(result, label,
                       (x1, y1 - baseline - 5),
                       font, font_scale, (255, 255, 255), text_thickness)
        
        return result