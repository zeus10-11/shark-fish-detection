"""
Utility functions for the Shark & Predatory Fish Detection system.
"""

import cv2
import numpy as np
import time
from typing import List, Tuple, Dict, Any
from pathlib import Path


def draw_bounding_box(image: np.ndarray, 
                     bbox: Tuple[int, int, int, int],
                     label: str,
                     confidence: float,
                     color: Tuple[int, int, int] = (0, 255, 0),
                     thickness: int = 2) -> np.ndarray:
    """
    Draw bounding box with label on image.
    
    Args:
        image: Input image
        bbox: Bounding box coordinates (x1, y1, x2, y2)  
        label: Class label
        confidence: Detection confidence
        color: Box color (B, G, R)
        thickness: Line thickness
        
    Returns:
        Image with drawn bounding box
    """
    x1, y1, x2, y2 = bbox
    
    # Draw bounding box
    cv2.rectangle(image, (x1, y1), (x2, y2), color, thickness)
    
    # Prepare label text
    label_text = f"{label}: {confidence:.2f}"
    
    # Get text size
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.6
    text_thickness = 1
    (text_width, text_height), baseline = cv2.getTextSize(
        label_text, font, font_scale, text_thickness)
    
    # Draw label background
    cv2.rectangle(image, 
                  (x1, y1 - text_height - baseline - 10),
                  (x1 + text_width, y1),
                  color, -1)
    
    # Draw label text
    cv2.putText(image, label_text,
                (x1, y1 - baseline - 5),
                font, font_scale, (255, 255, 255), text_thickness)
    
    return image


def draw_info_panel(image: np.ndarray,
                   fps: float,
                   total_count: int,
                   species_counts: Dict[str, int],
                   position: str = 'top_left') -> np.ndarray:
    """
    Draw information panel on image.
    
    Args:
        image: Input image
        fps: Current FPS
        total_count: Total fish count
        species_counts: Count per species
        position: Panel position ('top_left', 'top_right', etc.)
        
    Returns:
        Image with info panel
    """
    h, w = image.shape[:2]
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.6
    thickness = 1
    color = (255, 255, 255)
    bg_color = (0, 0, 0)
    
    # Prepare info text
    info_lines = [
        f"FPS: {fps:.1f}",
        f"Total Fish: {total_count}"
    ]
    
    # Add species counts
    for species, count in species_counts.items():
        if count > 0:
            info_lines.append(f"{species.title()}: {count}")
    
    # Calculate panel size
    line_height = 25
    max_width = 0
    for line in info_lines:
        (text_width, _), _ = cv2.getTextSize(line, font, font_scale, thickness)
        max_width = max(max_width, text_width)
    
    panel_width = max_width + 20
    panel_height = len(info_lines) * line_height + 10
    
    # Determine panel position
    if position == 'top_left':
        x_start, y_start = 10, 10
    elif position == 'top_right':
        x_start, y_start = w - panel_width - 10, 10
    elif position == 'bottom_left':
        x_start, y_start = 10, h - panel_height - 10
    else:  # bottom_right
        x_start, y_start = w - panel_width - 10, h - panel_height - 10
    
    # Draw panel background
    cv2.rectangle(image,
                  (x_start, y_start),
                  (x_start + panel_width, y_start + panel_height),
                  bg_color, -1)
    
    # Draw border
    cv2.rectangle(image,
                  (x_start, y_start),
                  (x_start + panel_width, y_start + panel_height),
                  color, 1)
    
    # Draw text lines
    for i, line in enumerate(info_lines):
        y_pos = y_start + (i + 1) * line_height
        cv2.putText(image, line,
                    (x_start + 10, y_pos),
                    font, font_scale, color, thickness)
    
    return image


def calculate_fps(frame_count: int, start_time: float) -> float:
    """Calculate current FPS."""
    elapsed_time = time.time() - start_time
    if elapsed_time > 0:
        return frame_count / elapsed_time
    return 0.0


def resize_image(image: np.ndarray, 
                target_size: Tuple[int, int],
                keep_aspect_ratio: bool = True) -> np.ndarray:
    """
    Resize image to target size.
    
    Args:
        image: Input image
        target_size: Target (width, height)
        keep_aspect_ratio: Whether to maintain aspect ratio
        
    Returns:
        Resized image
    """
    if keep_aspect_ratio:
        h, w = image.shape[:2]
        target_w, target_h = target_size
        
        # Calculate scaling factor
        scale = min(target_w / w, target_h / h)
        new_w = int(w * scale)
        new_h = int(h * scale)
        
        # Resize image
        resized = cv2.resize(image, (new_w, new_h))
        
        # Create padded image
        result = np.zeros((target_h, target_w, 3), dtype=np.uint8)
        y_offset = (target_h - new_h) // 2
        x_offset = (target_w - new_w) // 2
        result[y_offset:y_offset + new_h, x_offset:x_offset + new_w] = resized
        
        return result
    else:
        return cv2.resize(image, target_size)


def validate_video_source(source: str) -> bool:
    """
    Validate video source.
    
    Args:
        source: Video source (file path, camera index, or URL)
        
    Returns:
        True if source is valid
    """
    try:
        # Try to open source
        cap = cv2.VideoCapture(source)
        if cap.isOpened():
            cap.release()
            return True
        return False
    except:
        return False


def get_video_info(source: str) -> Dict[str, Any]:
    """
    Get video source information.
    
    Args:
        source: Video source
        
    Returns:
        Dictionary with video info
    """
    cap = cv2.VideoCapture(source)
    
    if not cap.isOpened():
        return {}
    
    info = {
        'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        'fps': cap.get(cv2.CAP_PROP_FPS),
        'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
        'duration': 0
    }
    
    if info['fps'] > 0 and info['frame_count'] > 0:
        info['duration'] = info['frame_count'] / info['fps']
    
    cap.release()
    return info


def create_video_writer(output_path: str,
                       fps: float,
                       frame_size: Tuple[int, int],
                       codec: str = 'mp4v') -> cv2.VideoWriter:
    """
    Create video writer object.
    
    Args:
        output_path: Output video path
        fps: Output FPS
        frame_size: Frame size (width, height)
        codec: Video codec
        
    Returns:
        VideoWriter object
    """
    # Ensure output directory exists
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Define codec
    fourcc = cv2.VideoWriter_fourcc(*codec)
    
    # Create video writer
    writer = cv2.VideoWriter(output_path, fourcc, fps, frame_size)
    
    return writer


def format_time(seconds: float) -> str:
    """Format time in seconds to HH:MM:SS format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def ensure_directory(path: str) -> None:
    """Ensure directory exists, create if not."""
    Path(path).mkdir(parents=True, exist_ok=True)


def get_color_for_class(class_name: str, 
                       color_map: Dict[str, List[int]] = None) -> Tuple[int, int, int]:
    """
    Get color for class name.
    
    Args:
        class_name: Class name
        color_map: Optional custom color mapping
        
    Returns:
        BGR color tuple
    """
    default_colors = {
        'shark': (0, 0, 255),      # Red
        'barracuda': (0, 165, 255), # Orange
        'grouper': (0, 255, 0),     # Green  
        'tuna': (255, 0, 255),      # Magenta
        'fish': (255, 255, 0),     # Cyan
        'default': (255, 255, 255)  # White
    }
    
    if color_map:
        color = color_map.get(class_name)
        if color:
            return tuple(color[:3])  # Ensure BGR format
    
    return default_colors.get(class_name, default_colors['default'])


def intersection_over_union(box1: List[float], box2: List[float]) -> float:
    """
    Calculate Intersection over Union (IoU) of two bounding boxes.
    
    Args:
        box1: First bounding box [x1, y1, x2, y2]
        box2: Second bounding box [x1, y1, x2, y2]
        
    Returns:
        IoU value
    """
    # Calculate intersection area
    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])
    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])
    
    if x2 <= x1 or y2 <= y1:
        return 0.0
    
    intersection = (x2 - x1) * (y2 - y1)
    
    # Calculate union area
    area1 = (box1[2] - box1[0]) * (box1[3] - box1[1])
    area2 = (box2[2] - box2[0]) * (box2[3] - box2[1])
    union = area1 + area2 - intersection
    
    return intersection / union if union > 0 else 0.0