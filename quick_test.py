"""
Quick Detection Test - Test with objects YOLO can actually detect!
"""

def show_testable_objects():
    print("🎯 OBJECTS THE CAMERA CAN DETECT RIGHT NOW:")
    print("=" * 50)
    print()
    
    print("👤 **PEOPLE & ANIMALS** (Easy to test):")
    print("   • Show yourself to the camera (person)")
    print("   • Point camera at a dog or cat")
    print("   • Try pictures of animals on your screen")
    print()
    
    print("🍎 **FOOD ITEMS** (Great for testing):")
    print("   • Hold a banana (fish-like shape!)")
    print("   • Show an apple or orange")
    print("   • Point at a hot dog (elongated like fish)")
    print("   • Try pictures of food on your phone")
    print()
    
    print("🏀 **ROUND OBJECTS** (Shape testing):")
    print("   • Hold a sports ball")
    print("   • Show a bowl or cup")
    print("   • Point at round objects on screen")
    print()
    
    print("🛥️ **LONG OBJECTS** (Fish-like shapes):")
    print("   • Find a bottle (elongated)")
    print("   • Show a surfboard picture")
    print("   • Point at long rectangular objects")
    print()
    
    print("📱 **QUICK TESTS TO TRY RIGHT NOW:**")
    print("1. 👋 Wave your hand in front of camera (should detect 'person')")
    print("2. 🍌 Hold a banana if you have one")
    print("3. 📱 Show phone pictures of dogs, cats, or people")
    print("4. 🥤 Hold a bottle or cup")
    print("5. 🏀 Show any round sports ball")
    print()
    
    print("🔍 **WHAT TO LOOK FOR:**")
    print("   • Colored bounding boxes around objects")
    print("   • Labels like 'person', 'bottle', 'banana'")
    print("   • Confidence scores (0.25+ with new settings)")
    print("   • Real-time detection updates")
    print()
    
    print("⚡ **IMMEDIATE TEST:**")
    print("Just wave your hand or show your face to the camera!")
    print("You should see a 'person' detection box appear!")

if __name__ == "__main__":
    show_testable_objects()