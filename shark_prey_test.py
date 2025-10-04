"""
Shark Prey Detection Test Helper
This script helps you test the detection system with images of fish that sharks typically hunt.
"""

import sys
from pathlib import Path

def shark_prey_testing_guide():
    """Guide for testing shark prey detection."""
    
    print("🦈🐟 SHARK PREY DETECTION TESTING GUIDE 🐟🦈")
    print("=" * 60)
    print()
    
    print("🎯 **WHAT THIS SYSTEM DETECTS:**")
    print("Fish and marine animals that sharks typically hunt and eat")
    print()
    
    print("🐟 **SMALL SCHOOLING PREY FISH** (Primary shark food):")
    print("   📸 Search for these images:")
    print("   • 'school of sardines swimming'")
    print("   • 'anchovy bait ball underwater'") 
    print("   • 'herring school migration'")
    print("   • 'mackerel fishing catch'")
    print("   • 'small fish market display'")
    print()
    
    print("🐠 **MEDIUM PELAGIC PREY** (Open ocean targets):")
    print("   📸 Search for these images:")
    print("   • 'yellowfin tuna swimming'")
    print("   • 'skipjack tuna school'")
    print("   • 'bonito fish catch'")
    print("   • 'yellowtail fish underwater'")
    print("   • 'mahi mahi dolphinfish'")
    print("   • 'salmon migration underwater'")
    print()
    
    print("🏊 **MARINE MAMMAL PREY** (Major shark targets):")
    print("   📸 Search for these images:")
    print("   • 'seal swimming underwater'")
    print("   • 'sea lion colony beach'")
    print("   • 'harbor seal portrait'")
    print("   • 'elephant seal diving'")
    print()
    
    print("🪨 **REEF AND BOTTOM PREY** (Coastal targets):")
    print("   📸 Search for these images:")
    print("   • 'red snapper fish'")
    print("   • 'grouper fish underwater'")
    print("   • 'sea bass fishing'")
    print("   • 'reef fish coral'")
    print()
    
    print("🦑 **OTHER SHARK PREY** (Diverse diet):")
    print("   📸 Search for these images:")
    print("   • 'stingray underwater sand'")
    print("   • 'skate fish bottom'")
    print("   • 'squid tentacles'")
    print("   • 'young barracuda fish'")
    print()
    
    print("📍 **BEST PLACES TO FIND TEST IMAGES:**")
    print("   🌐 Google Images + search terms above")
    print("   📺 YouTube: 'shark feeding documentary'")
    print("   🐟 Fish market photos")
    print("   🏛️ National Geographic marine life")
    print("   🐠 Aquarium fish videos")
    print("   📚 Marine biology textbooks online")
    print("   🎣 Fishing website photos")
    print()
    
    print("🎬 **GREAT VIDEO SOURCES FOR TESTING:**")
    print("   • 'Shark Week feeding footage'")
    print("   • 'Tuna fishing boat videos'")
    print("   • 'Sardine run documentary'")
    print("   • 'Seal colony underwater'")
    print("   • 'Fish market Japan tuna auction'")
    print("   • 'Aquarium feeding time videos'")
    print()
    
    print("🔬 **MARINE BIOLOGY CONTEXT:**")
    print("   This system helps study:")
    print("   • Prey abundance in shark habitats")
    print("   • Seasonal prey migration patterns")
    print("   • Ecosystem health indicators")
    print("   • Shark feeding behavior research")
    print("   • Marine food web analysis")
    print()
    
    print("💡 **TESTING STRATEGY:**")
    print("   1. Start with SCHOOLING FISH (easiest to detect)")
    print("   2. Try LARGE SINGLE FISH (tuna, salmon)")
    print("   3. Test MARINE MAMMALS (seals)")
    print("   4. Experiment with REEF FISH")
    print("   5. Try BOTTOM DWELLERS (rays, skates)")
    print()
    
    print("🎮 **DETECTION CONTROLS:**")
    print("   • Press 'q' - Quit detection")
    print("   • Press 'r' - Reset prey counts")
    print("   • Press 's' - Save screenshot")
    print()
    
    print("📊 **WHAT YOU'LL SEE:**")
    print("   • Different colored boxes for different prey types:")
    print("     - 🔵 Blue/Cyan: Small schooling fish")
    print("     - 🟢 Green: Medium pelagic fish") 
    print("     - 🟠 Orange/Red: Reef and bottom fish")
    print("     - 🟤 Brown: Marine mammals")
    print("     - ⚪ White: Generic fish")
    print("   • Confidence scores (higher = more certain)")
    print("   • Real-time prey count")
    print("   • Species identification labels")
    print()
    
    print("🚀 **READY TO START PREY DETECTION!**")
    print("Find some fish images and point your camera at them!")

def quick_prey_searches():
    """Quick search terms for testing."""
    
    searches = [
        "🐟 'school of tuna underwater'",
        "🦭 'seal swimming ocean'", 
        "🐠 'sardine bait ball'",
        "🐟 'mackerel fishing boat'",
        "🦑 'stingray sand bottom'",
        "🐠 'yellowtail fish sushi'",
        "🐟 'salmon jumping upstream'",
        "🦭 'sea lion diving'",
        "🐠 'anchovy school feeding'",
        "🐟 'mahi mahi fishing'"
    ]
    
    print("⚡ QUICK PREY DETECTION TESTS:")
    print("=" * 40)
    print("Copy these searches into Google Images:")
    print()
    
    for i, search in enumerate(searches, 1):
        print(f"{i:2d}. {search}")
    
    print()
    print("🎯 Pick 2-3 searches, find clear images, and test!")

if __name__ == "__main__":
    print("🦈 SHARK PREY DETECTION SYSTEM 🐟")
    print()
    
    choice = input("Choose option:\n1. Full testing guide\n2. Quick search terms\n3. Start detection now\n\nEnter 1-3: ").strip()
    
    if choice == "1":
        shark_prey_testing_guide()
    elif choice == "2":
        quick_prey_searches()
    elif choice == "3":
        print("🚀 Starting shark prey detection...")
        print("Point your camera at fish images!")
    else:
        print("🐟 Showing quick searches...")
        quick_prey_searches()