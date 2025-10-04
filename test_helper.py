"""
Quick test script for shark detection system.
This script helps you test the detection with various scenarios.
"""

import sys
from pathlib import Path
import time

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_detection_with_instructions():
    """Provide testing instructions for the user."""
    
    print("🦈 SHARK DETECTION TESTING GUIDE 🦈")
    print("=" * 50)
    print()
    
    print("📸 WHAT TO SHOW YOUR CAMERA:")
    print()
    
    print("1. 🐟 FISH & MARINE LIFE:")
    print("   • Search 'shark photos' on your phone/computer")
    print("   • Point camera at aquarium videos on YouTube")
    print("   • Show pictures of: barracuda, tuna, grouper")
    print("   • Try fish market photos")
    print("   • Underwater documentary screenshots")
    print()
    
    print("2. 🎯 OBJECTS THE SYSTEM CAN DETECT:")
    print("   • Fish (primary target)")
    print("   • Birds (seagulls, pelicans)")
    print("   • People (divers, swimmers)")
    print("   • Boats (fishing boats, yachts)")
    print("   • Everyday objects (for general testing)")
    print()
    
    print("3. 📱 RECOMMENDED TEST SOURCES:")
    print("   • Google Images: 'shark underwater'")
    print("   • YouTube: 'shark documentary' (pause on clear shots)")
    print("   • National Geographic marine photos")
    print("   • Aquarium live streams")
    print("   • Fish identification guides")
    print()
    
    print("4. 🎮 WHILE TESTING:")
    print("   • Press 'q' to quit")
    print("   • Press 'r' to reset detection counts")
    print("   • Press 's' to save screenshot")
    print("   • Try different angles and distances")
    print("   • Test with multiple fish in frame")
    print()
    
    print("5. 💡 TESTING TIPS:")
    print("   • Hold images steady for 2-3 seconds")
    print("   • Ensure good lighting")
    print("   • Try images of different sizes")
    print("   • Test with real aquarium fish if available")
    print("   • Point camera at fish documentaries")
    print()
    
    print("📊 WHAT TO EXPECT:")
    print("   • Green bounding boxes around detected objects")
    print("   • Confidence scores (0.0 - 1.0)")
    print("   • Species labels when detected")
    print("   • Real-time FPS counter")
    print("   • Fish count in top-left corner")
    print()
    
    print("🔍 DETECTION TARGETS:")
    targets = ['fish', 'shark', 'barracuda', 'grouper', 'tuna', 'snapper']
    for i, target in enumerate(targets, 1):
        print(f"   {i}. {target.title()}")
    
    print()
    print("🚀 Ready to test! The detection window should be open.")
    print("Try showing your camera some fish images now!")
    print()

def suggest_test_images():
    """Suggest specific test images to search for."""
    
    test_images = [
        "🦈 Great White Shark Profile",
        "🐟 School of Tuna Swimming",
        "🎣 Barracuda Close-up",
        "🐠 Tropical Reef Fish",
        "🦈 Hammerhead Shark Underwater",
        "🐟 Grouper Fish Portrait",
        "🌊 Underwater Shark Scene",
        "🐠 Aquarium Fish Tank",
        "🎣 Deep Sea Fish Collection",
        "🦈 Shark Documentary Screenshot"
    ]
    
    print("📋 SPECIFIC IMAGES TO SEARCH FOR:")
    print("=" * 40)
    
    for i, image in enumerate(test_images, 1):
        print(f"{i:2d}. {image}")
    
    print("\n💻 Where to find them:")
    print("   • Google Images")
    print("   • Bing Images") 
    print("   • YouTube (pause on good frames)")
    print("   • Wikipedia marine life pages")
    print("   • Stock photo sites")

def run_detection_with_guidance():
    """Run detection with user guidance."""
    
    print("\n🎬 STARTING DETECTION WITH GUIDANCE")
    print("=" * 45)
    
    try:
        from src.fish_detector import FishDetector
        from src.video_processor import VideoProcessor
        from src.config import Config
        
        print("✓ All modules loaded successfully")
        
        # Initialize with guidance
        config = Config()
        print(f"✓ Configuration loaded")
        print(f"  • Confidence threshold: {config.confidence_threshold}")
        print(f"  • Target species: {config.target_species}")
        
        detector = FishDetector(config=config)
        print("✓ Fish detector initialized")
        
        processor = VideoProcessor(detector, config)
        print("✓ Video processor ready")
        
        print("\n📺 Opening camera for detection...")
        print("🎯 Point your camera at fish images now!")
        
        # Start detection
        success = processor.process_camera(
            camera_index=0,
            display=True,
            save=False
        )
        
        if success:
            print("✅ Detection completed successfully!")
        else:
            print("❌ Detection failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTry running the detection manually:")
        print("python src/detect_fish.py --source 0")

if __name__ == "__main__":
    print("🦈 SHARK DETECTION TEST HELPER 🦈")
    print()
    
    choice = input("Choose an option:\n1. Show testing instructions\n2. List specific test images\n3. Run detection with guidance\n\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        test_detection_with_instructions()
    elif choice == "2":
        suggest_test_images()
    elif choice == "3":
        run_detection_with_guidance()
    else:
        print("Invalid choice. Showing instructions...")
        test_detection_with_instructions()