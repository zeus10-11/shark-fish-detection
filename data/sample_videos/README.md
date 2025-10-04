# Sample Video Sources for Testing

This directory contains sample videos for testing the shark detection system.

## Suggested Test Videos

For testing purposes, you can download videos from these sources:

### Free Underwater Footage:
1. **Pexels** (https://www.pexels.com/search/videos/underwater%20fish/)
2. **Pixabay** (https://pixabay.com/videos/search/underwater%20fish/)
3. **Videvo** (https://www.videvo.net/free-stock-video/underwater/)

### Sample Video Types:
- `shallow_water_fish.mp4` - Fish in shallow coral reef environments
- `deep_sea_footage.mp4` - Deep water marine life
- `shark_encounter.mp4` - Videos featuring sharks
- `tropical_fish.mp4` - Tropical fish species
- `predator_feeding.mp4` - Predatory fish behavior

### Video Formats Supported:
- MP4 (recommended)
- AVI
- MOV
- WMV
- MKV

### Recommended Specifications:
- Resolution: 720p or higher
- Duration: 30 seconds to 5 minutes for testing
- Frame rate: 24-30 FPS
- Clear underwater visibility

## Usage

Place your test videos in this directory and run:

```bash
python src/detect_fish.py --source data/sample_videos/your_video.mp4
```

## Copyright Notice

Ensure all videos used for testing are either:
- Royalty-free
- Creative Commons licensed  
- Self-recorded
- Properly licensed for your use case

Do not use copyrighted material without permission.