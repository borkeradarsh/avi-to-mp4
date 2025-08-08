# AVI to MP4 Batch Converter

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![FFmpeg](https://img.shields.io/badge/requires-FFmpeg-red.svg)](https://ffmpeg.org/)

A Python script that batch converts all .avi video files in a given input folder to .mp4 format using FFmpeg.

## 🚀 Features

- ✅ **Batch conversion** - Convert all AVI files in a directory
- ✅ **Progress tracking** - Real-time progress bar with tqdm
- ✅ **Smart skipping** - Automatically skip already converted files
- ✅ **Directory management** - Creates output directory automatically
- ✅ **Quality presets** - Low, medium, and high quality options
- ✅ **Error handling** - Comprehensive error handling and logging
- ✅ **Cross-platform** - Works on Windows, macOS, and Linux
- ✅ **Detailed reporting** - Conversion summary with success/failure counts

## 📋 Prerequisites

### FFmpeg Installation

**Windows:**
```bash
# Using winget (recommended)
winget install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

### Python Dependencies

```bash
pip install -r requirements.txt
```

## 🛠️ Usage

### Command Line Interface

```bash
python avi_to_mp4_converter.py -i INPUT_DIR -o OUTPUT_DIR [OPTIONS]
```

### Arguments

| Flag | Description | Required |
|------|-------------|----------|
| `-i, --input` | Input directory containing AVI files | ✅ |
| `-o, --output` | Output directory for MP4 files | ✅ |
| `-q, --quality` | Quality preset: `low`, `medium`, `high` | ❌ (default: medium) |

### Examples

**Basic conversion:**
```bash
python avi_to_mp4_converter.py -i ./input_videos -o ./output_videos
```

**High quality conversion:**
```bash
python avi_to_mp4_converter.py -i "C:/Videos/AVI" -o "C:/Videos/MP4" -q high
```

**Cross-platform paths:**
```bash
# Windows
python avi_to_mp4_converter.py -i "D:\Videos\AVI" -o "D:\Videos\MP4"

# macOS/Linux  
python avi_to_mp4_converter.py -i ~/Videos/AVI -o ~/Videos/MP4
```

## ⚙️ Quality Presets

| Preset | CRF | Speed | Use Case |
|--------|-----|-------|----------|
| **Low** | 28 | Fast | Quick previews, larger files |
| **Medium** | 23 | Balanced | General use (recommended) |
| **High** | 18 | Slow | Best quality, smaller files |

## 📊 Sample Output

```
AVI to MP4 Batch Converter
==============================
Input directory: ./input_videos
Output directory: ./output_videos  
Quality preset: medium

Converting: 100%|████████████| 25/25 [05:32<00:00,  4.18s/file]

==================================================
CONVERSION SUMMARY
==================================================
Total files processed: 25
Successfully converted: 22
Skipped (already exists): 2
Failed: 1

Failed files:
  - corrupted_video.avi

Output directory: ./output_videos
==================================================
```

## 🧪 Testing

Run the test suite to verify everything is working:

```bash
python simple_test.py
```

## 📝 Technical Details

- **Video Codec**: H.264 (libx264)
- **Audio Codec**: AAC  
- **Container**: MP4
- **Quality Control**: CRF (Constant Rate Factor)
- **Naming**: Preserves original filename, changes extension to .mp4

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Troubleshooting

### Common Issues

**"FFmpeg is not installed or not accessible"**
- Ensure FFmpeg is installed and in your system PATH
- Test with: `ffmpeg -version`

**Permission denied errors**
- Ensure write permissions to output directory
- Try running as administrator (Windows) or with sudo (Linux/macOS)

**Conversion failures**
- Check the log file for detailed error messages
- Some AVI files may be corrupted or use unsupported codecs

## 🙏 Acknowledgments

- [FFmpeg](https://ffmpeg.org/) for the excellent video processing library
- [tqdm](https://github.com/tqdm/tqdm) for the progress bar functionality
