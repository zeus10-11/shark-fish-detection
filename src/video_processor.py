"""
Video processing module for the Shark & Predatory Fish Detection system.
"""

import cv2
import numpy as np
import time
from typing import Optional, Callable, Dict, Any
from pathlib import Path

from src.fish_detector import FishDetector
from src.config import Config
from src.utils import (
    draw_info_panel, calculate_fps, create_video_writer, 
    validate_video_source, get_video_info, ensure_directory
)


class VideoProcessor:
    """Handles video input/output and processing pipeline."""
    
    def __init__(self, 
                 detector: FishDetector,
                 config: Config = None):
        """
        Initialize video processor.
        
        Args:
            detector: Fish detector instance
            config: Configuration object
        """
        self.detector = detector
        self.config = config or Config()
        
        # Video capture/writer objects
        self.cap = None
        self.writer = None
        
        # Processing state
        self.frame_count = 0
        self.start_time = time.time()
        self.current_fps = 0.0
        
        # Settings
        self.save_output = self.config.get('output.save_video', False)
        self.output_dir = self.config.get('output.video_dir', 'output/videos')
        self.show_info_panel = True
        
        print("VideoProcessor initialized")
    
    def process_video(self,
                     source: str,
                     output_path: str = None,
                     display: bool = True,
                     save: bool = None) -> bool:
        """
        Process video from source.
        
        Args:
            source: Video source (file, camera index, URL)
            output_path: Output video path (optional)
            display: Whether to display video
            save: Whether to save output video
            
        Returns:
            True if processing successful
        """
        # Validate source
        if not validate_video_source(source):
            print(f"Error: Invalid video source: {source}")
            return False
        
        # Setup video capture
        if not self._setup_capture(source):
            return False
        
        # Setup video writer if saving
        save_video = save if save is not None else self.save_output
        if save_video:
            if not self._setup_writer(output_path, source):
                print("Warning: Could not setup video writer")
                save_video = False
        
        # Get video info
        video_info = get_video_info(source)
        print(f"Processing video: {video_info}")
        
        # Reset statistics
        self.detector.reset_statistics()
        self.frame_count = 0
        self.start_time = time.time()
        
        print("Starting video processing... Press 'q' to quit")
        
        try:
            while True:
                # Read frame
                ret, frame = self.cap.read()
                if not ret:
                    print("End of video or failed to read frame")
                    break
                
                # Process frame
                processed_frame = self._process_frame(frame)
                
                # Save frame if writer is available
                if save_video and self.writer:
                    self.writer.write(processed_frame)
                
                # Display frame
                if display:
                    cv2.imshow('Shark & Fish Detection', processed_frame)
                    
                    # Check for quit key
                    key = cv2.waitKey(1) & 0xFF
                    if key == ord('q'):
                        print("Quit key pressed")
                        break
                    elif key == ord('r'):
                        print("Resetting statistics...")
                        self.detector.reset_statistics()
                    elif key == ord('s'):
                        # Save screenshot
                        self._save_screenshot(processed_frame)
                
                self.frame_count += 1
                
                # Update FPS
                if self.frame_count % 30 == 0:  # Update every 30 frames
                    self.current_fps = calculate_fps(self.frame_count, self.start_time)
        
        except KeyboardInterrupt:
            print("\\nProcessing interrupted by user")
        
        except Exception as e:
            print(f"Error during processing: {e}")
            return False
        
        finally:
            self._cleanup()
        
        # Print final statistics
        stats = self.detector.get_statistics()
        print(f"\\nProcessing complete!")
        print(f"Total frames processed: {self.frame_count}")
        print(f"Average FPS: {calculate_fps(self.frame_count, self.start_time):.1f}")
        print(f"Total fish detected: {stats['total_detections']}")
        print(f"Species breakdown: {stats['species_counts']}")
        
        return True
    
    def process_camera(self,
                      camera_index: int = 0,
                      display: bool = True,
                      save: bool = False,
                      duration: float = None) -> bool:
        """
        Process live camera feed.
        
        Args:
            camera_index: Camera index (0 for default)
            display: Whether to display video
            save: Whether to save output
            duration: Max duration in seconds (None for unlimited)
            
        Returns:
            True if processing successful
        """
        print(f"Starting camera processing (index: {camera_index})")
        
        # Generate output path if saving
        output_path = None
        if save:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            output_path = f"{self.output_dir}/camera_{timestamp}.mp4"
        
        start_time = time.time()
        
        try:
            success = self.process_video(
                source=camera_index,
                output_path=output_path,
                display=display,
                save=save
            )
            
            # Check duration limit
            if duration and (time.time() - start_time) >= duration:
                print(f"Duration limit reached: {duration}s")
            
            return success
            
        except Exception as e:
            print(f"Error processing camera: {e}")
            return False
    
    def _setup_capture(self, source: str) -> bool:
        """Setup video capture."""
        try:
            # Convert string camera index to int
            if isinstance(source, str) and source.isdigit():
                source = int(source)
            elif isinstance(source, int):
                pass  # Already an integer
            
            self.cap = cv2.VideoCapture(source)
            
            if not self.cap.isOpened():
                print(f"Error: Could not open video source: {source}")
                return False
            
            # Set camera properties if it's a camera
            if isinstance(source, int):
                # Set resolution for camera
                target_size = self.config.input_size
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, target_size[0])
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, target_size[1])
                
                # Set FPS for camera
                target_fps = self.config.get('video.fps', 30)
                self.cap.set(cv2.CAP_PROP_FPS, target_fps)
            
            print(f"Video capture setup successful: {source}")
            return True
            
        except Exception as e:
            print(f"Error setting up capture: {e}")
            return False
    
    def _setup_writer(self, output_path: str, source: str) -> bool:
        """Setup video writer."""
        try:
            if not output_path:
                # Generate default output path
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                source_name = Path(str(source)).stem if not str(source).isdigit() else "camera"
                output_path = f"{self.output_dir}/output_{source_name}_{timestamp}.mp4"
            
            # Ensure output directory exists
            ensure_directory(Path(output_path).parent)
            
            # Get frame properties
            fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            # Create video writer
            codec = self.config.get('video.codec', 'mp4v')
            self.writer = create_video_writer(output_path, fps, (width, height), codec)
            
            if self.writer.isOpened():
                print(f"Video writer setup successful: {output_path}")
                return True
            else:
                print("Error: Video writer failed to initialize")
                return False
                
        except Exception as e:
            print(f"Error setting up video writer: {e}")
            return False
    
    def _process_frame(self, frame: np.ndarray) -> np.ndarray:
        """Process single frame."""
        # Run detection
        detections = self.detector.detect(frame)
        
        # Draw detections
        result_frame = self.detector.draw_detections(
            frame, 
            detections,
            show_confidence=self.config.get('display.show_confidence', True),
            show_tracking=self.config.get('detection.track_objects', True)
        )
        
        # Add info panel
        if self.show_info_panel:
            stats = self.detector.get_statistics()
            result_frame = draw_info_panel(
                result_frame,
                fps=self.current_fps,
                total_count=stats['total_detections'],
                species_counts=stats['species_counts'],
                position='top_left'
            )
        
        return result_frame
    
    def _save_screenshot(self, frame: np.ndarray):
        """Save screenshot of current frame."""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        screenshot_dir = self.config.get('output.image_dir', 'output/images')
        ensure_directory(screenshot_dir)
        
        screenshot_path = f"{screenshot_dir}/screenshot_{timestamp}.jpg"
        cv2.imwrite(screenshot_path, frame)
        print(f"Screenshot saved: {screenshot_path}")
    
    def _cleanup(self):
        """Cleanup resources."""
        if self.cap:
            self.cap.release()
        
        if self.writer:
            self.writer.release()
        
        cv2.destroyAllWindows()
        print("Resources cleaned up")
    
    def set_info_panel_visibility(self, visible: bool):
        """Toggle info panel visibility."""
        self.show_info_panel = visible
    
    def get_processing_stats(self) -> Dict[str, Any]:
        """Get current processing statistics."""
        return {
            'frame_count': self.frame_count,
            'current_fps': self.current_fps,
            'elapsed_time': time.time() - self.start_time,
            'detector_stats': self.detector.get_statistics()
        }