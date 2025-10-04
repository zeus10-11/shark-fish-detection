"""
Aquatic Life Detection System
Specialized system for detecting fish and marine life using YOLOv8.
"""

import sys
from pathlib import Path
import cv2
import numpy as np

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def setup_aquatic_detection():
    """Setup detection system optimized for aquatic life."""
    
    print("🐠 AQUATIC LIFE DETECTION SYSTEM 🐠")
    print("=" * 50)
    print()
    
    print("🎯 DETECTION STRATEGY:")
    print("Since COCO model has limited fish classes, we'll:")
    print("1. Use VERY low confidence threshold (0.15)")
    print("2. Detect objects that might be fish-like")
    print("3. Focus on marine/aquatic environments")
    print("4. Classify based on shape and context")
    print()
    
    print("🐟 WHAT THIS SYSTEM WILL DETECT:")
    print("• Birds (seabirds, marine birds)")
    print("• Boats (marine vessels)")
    print("• Surfboards (water sports)")
    print("• Round objects (fish body shapes)")
    print("• Elongated objects (fish-like shapes)")
    print()
    
    print("📸 BEST TESTING APPROACH:")
    print("1. 🎥 YouTube: Search 'aquarium fish swimming'")
    print("2. 🌊 Ocean documentaries with marine life")
    print("3. 🐠 Fish tank videos")
    print("4. 🦅 Seabird footage (pelicans, gulls)")
    print("5. 🛥️ Boat/marina videos")
    print()
    
    print("🎬 RECOMMENDED TEST VIDEOS:")
    print("• 'Tropical fish aquarium 4K'")
    print("• 'Coral reef fish documentary'") 
    print("• 'Pelican fishing underwater'")
    print("• 'Marina boat harbor'")
    print("• 'Underwater sea life footage'")
    print()
    
    print("💡 TESTING TIP:")
    print("Point your camera at videos playing on another screen!")
    print("This works much better than static images.")
    print()

def run_aquatic_detection():
    """Run the aquatic detection system."""
    
    import subprocess
    import sys
    
    print("🚀 STARTING AQUATIC DETECTION...")
    print("Settings: Ultra-sensitive for fish-like objects")
    print()
    
    # Run with very low confidence for better aquatic detection
    cmd = [
        "C:/Users/HP/OneDrive/Documents/GitHub/shark/shark_fish_detection/.venv/Scripts/python.exe",
        "src/detect_fish.py",
        "--source", "0",
        "--conf", "0.15",  # Very low confidence
        "--verbose"
    ]
    
    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n🛑 Detection stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")

def create_fish_detection_guide():
    """Create testing guide for fish detection."""
    
    guide = """
🐠 FISH DETECTION TESTING GUIDE 🐠
==================================

🎯 IMMEDIATE ACTIONS:
1. Open YouTube on another device/screen
2. Search: "tropical fish aquarium HD"
3. Play a fish tank video
4. Point your camera at the video
5. Look for detection boxes around moving objects

📺 BEST VIDEO SEARCHES:
• "4K aquarium fish swimming"
• "coral reef fish documentary" 
• "tropical fish tank relaxing"
• "underwater ocean life"
• "pelican diving for fish"

🔍 WHAT TO EXPECT:
• The system will detect moving objects
• Fish might be classified as "bird" or generic objects
• Look for bounding boxes around fish-like movements
• Low confidence scores (0.15+) but still valid detections

⚙️ SYSTEM SETTINGS:
• Ultra-low confidence threshold (0.15)
• Optimized for aquatic environments  
• Detects fish-like shapes and movements
• Best with video content (not static images)

🎮 CONTROLS:
• Press 'q' - Quit
• Press 'r' - Reset counts
• Press 's' - Save screenshot

💡 PRO TIP:
The system works much better with moving fish in videos
than with static fish photos!
"""
    
    print(guide)

if __name__ == "__main__":
    print("🐠 AQUATIC LIFE DETECTION SYSTEM 🐠")
    print()
    
    choice = input("Choose option:\n1. Setup guide\n2. Testing guide\n3. Start detection\n\nEnter 1-3: ").strip()
    
    if choice == "1":
        setup_aquatic_detection()
    elif choice == "2":
        create_fish_detection_guide()
    elif choice == "3":
        run_aquatic_detection()
    else:
        print("🐟 Starting detection with aquatic optimization...")
        run_aquatic_detection()