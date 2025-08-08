#!/usr/bin/env python3
"""
Validation script for the AVI to MP4 converter.
This script checks if all requirements are met before running the converter.
"""

import sys
import os
import subprocess
from pathlib import Path

# Add the current directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def test_ffmpeg_availability():
    """Test if FFmpeg is available."""
    print("Testing FFmpeg availability...")
    
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'], 
            capture_output=True, 
            text=True, 
            check=True
        )
        print("✅ FFmpeg is available and ready for use")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  FFmpeg is not available")
        print("   Install FFmpeg to enable video conversion:")
        print("   Windows: Download from https://ffmpeg.org/download.html")
        print("   macOS: brew install ffmpeg")
        print("   Linux: sudo apt install ffmpeg")
        return False


def test_python_dependencies():
    """Test if required Python packages are available."""
    print("Testing Python dependencies...")
    
    try:
        import tqdm
        print("✅ tqdm package is available")
        return True
    except ImportError:
        print("⚠️  tqdm package is not installed")
        print("   Install with: pip install tqdm")
        return False


def test_script_syntax():
    """Test if the main script has valid syntax."""
    print("Testing script syntax...")
    
    script_path = Path("avi_to_mp4_converter.py")
    if not script_path.exists():
        print("❌ Main script not found")
        return False
    
    try:
        with open(script_path, 'r', encoding='utf-8') as f:
            code = f.read()
        
        compile(code, script_path, 'exec')
        print("✅ Script syntax is valid")
        return True
    except SyntaxError as e:
        print(f"❌ Syntax error in script: {e}")
        return False


def test_help_command():
    """Test the help command of the main script."""
    print("Testing help command...")
    
    try:
        result = subprocess.run(
            [sys.executable, "avi_to_mp4_converter.py", "--help"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0 and "usage:" in result.stdout.lower():
            print("✅ Help command works correctly")
            return True
        else:
            print("⚠️  Help command failed or returned unexpected output")
            return False
            
    except subprocess.TimeoutExpired:
        print("⚠️  Help command timed out")
        return False
    except Exception as e:
        print(f"⚠️  Error testing help command: {e}")
        return False


def show_usage_examples():
    """Show usage examples."""
    print("\n" + "="*50)
    print("USAGE EXAMPLES")
    print("="*50)
    print()
    print("Command line usage:")
    print("python avi_to_mp4_converter.py -i INPUT_DIR -o OUTPUT_DIR")
    print()
    print("With quality setting:")
    print("python avi_to_mp4_converter.py -i INPUT_DIR -o OUTPUT_DIR -q high")
    print()
    print("Windows batch file (double-click convert.bat):")
    print("Will prompt for directories and settings")
    print()
    print("Example directories:")
    print('python avi_to_mp4_converter.py -i "C:/Videos/AVI" -o "C:/Videos/MP4"')
    print()


def main():
    """Run all tests."""
    print("AVI to MP4 Converter - Quick Test")
    print("=" * 40)
    print()
    
    all_passed = True
    
    # Run tests
    if not test_python_dependencies():
        all_passed = False
    
    if not test_script_syntax():
        all_passed = False
    
    if not test_help_command():
        all_passed = False
    
    ffmpeg_ok = test_ffmpeg_availability()
    if not ffmpeg_ok:
        all_passed = False
    
    print()
    print("=" * 40)
    print("TEST SUMMARY")
    print("=" * 40)
    
    if all_passed:
        print("✅ All tests passed! The converter is ready to use.")
    else:
        print("⚠️  Some tests failed. See messages above for required fixes.")
    
    if ffmpeg_ok:
        show_usage_examples()
    else:
        print("\n⚠️  Install FFmpeg first, then re-run this test.")
    
    print("=" * 40)
    
    return all_passed


if __name__ == "__main__":
    success = main()
    input("\nPress Enter to exit...")
    sys.exit(0 if success else 1)
