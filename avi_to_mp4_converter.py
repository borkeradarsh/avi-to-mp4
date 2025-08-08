#!/usr/bin/env python3
"""
AVI to MP4 Batch Converter
==========================

A Python script that batch converts all .avi video files in a given input folder to .mp4 format.

Features:
- Converts all AVI files in input directory to MP4
- Uses ffmpeg for high-quality conversion
- Shows progress bar during conversion
- Skips already converted files
- Creates output directory if it doesn't exist
- Comprehensive error handling and logging
- Provides conversion summary

Requirements:
- ffmpeg must be installed and accessible via PATH
- Python packages: tqdm

Author: adarsh borker
Date: August 2025
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path
from typing import Tuple, List
import logging
from tqdm import tqdm
import time


class AVIToMP4Converter:
    """Class to handle batch conversion of AVI files to MP4 format."""
    
    def __init__(self, input_dir: str, output_dir: str, quality: str = "medium"):
        """
        Initialize the converter.
        
        Args:
            input_dir (str): Path to directory containing AVI files
            output_dir (str): Path to directory for output MP4 files
            quality (str): Conversion quality - 'low', 'medium', 'high'
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.quality = quality
        
        # Conversion statistics
        self.converted_count = 0
        self.skipped_count = 0
        self.failed_count = 0
        self.failed_files = []
        
        # Setup logging
        self._setup_logging()
        
        # Quality presets for ffmpeg
        self.quality_presets = {
            'low': ['-crf', '28', '-preset', 'fast'],
            'medium': ['-crf', '23', '-preset', 'medium'],
            'high': ['-crf', '18', '-preset', 'slow']
        }
    
    def _setup_logging(self):
        """Setup logging configuration."""
        # Create output directory first if it doesn't exist
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Clear any existing handlers to avoid conflicts
        logging.getLogger().handlers.clear()
        
        log_file = self.output_dir / 'conversion.log'
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ],
            force=True  # Override existing configuration
        )
        self.logger = logging.getLogger(__name__)
    
    def check_ffmpeg(self) -> bool:
        """
        Check if ffmpeg is installed and accessible.
        
        Returns:
            bool: True if ffmpeg is available, False otherwise
        """
        # Add common FFmpeg paths to PATH for different operating systems
        common_paths = [
            "/usr/bin",           # Linux
            "/usr/local/bin",     # macOS/Linux
            "C:\\ffmpeg\\bin",    # Windows common location
            "C:\\Program Files\\ffmpeg\\bin",  # Windows Program Files
            "C:\\Program Files (x86)\\ffmpeg\\bin"  # Windows x86
        ]
        
        for path in common_paths:
            if path not in os.environ["PATH"]:
                os.environ["PATH"] += os.pathsep + path
        
        try:
            result = subprocess.run(
                ['ffmpeg', '-version'], 
                capture_output=True, 
                text=True, 
                check=True
            )
            self.logger.info("FFmpeg is available")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.logger.error("FFmpeg is not installed or not accessible via PATH")
            self.logger.error("Please install FFmpeg:")
            self.logger.error("  Windows: Download from https://www.gyan.dev/ffmpeg/builds/")
            self.logger.error("  macOS: brew install ffmpeg")
            self.logger.error("  Linux: sudo apt install ffmpeg")
            return False
    
    def create_output_directory(self):
        """Create output directory if it doesn't exist."""
        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            self.logger.info(f"Output directory created/verified: {self.output_dir}")
        except Exception as e:
            self.logger.error(f"Failed to create output directory: {e}")
            raise
    
    def get_avi_files(self) -> List[Path]:
        """
        Get list of all AVI files in the input directory.
        
        Returns:
            List[Path]: List of AVI file paths
        """
        if not self.input_dir.exists():
            raise FileNotFoundError(f"Input directory does not exist: {self.input_dir}")
        
        avi_files = list(self.input_dir.glob("*.avi"))
        avi_files.extend(list(self.input_dir.glob("*.AVI")))  # Case insensitive
        
        self.logger.info(f"Found {len(avi_files)} AVI files in {self.input_dir}")
        return avi_files
    
    def is_already_converted(self, avi_file: Path) -> bool:
        """
        Check if the AVI file has already been converted to MP4.
        
        Args:
            avi_file (Path): Path to the AVI file
            
        Returns:
            bool: True if MP4 version exists, False otherwise
        """
        mp4_file = self.output_dir / f"{avi_file.stem}.mp4"
        return mp4_file.exists()
    
    def convert_file(self, avi_file: Path) -> bool:
        """
        Convert a single AVI file to MP4.
        
        Args:
            avi_file (Path): Path to the AVI file to convert
            
        Returns:
            bool: True if conversion successful, False otherwise
        """
        output_file = self.output_dir / f"{avi_file.stem}.mp4"
        
        # Build ffmpeg command
        cmd = [
            'ffmpeg',
            '-i', str(avi_file),
            '-c:v', 'libx264',  # Video codec
            '-c:a', 'aac',      # Audio codec
            *self.quality_presets[self.quality],
            '-y',  # Overwrite output file if exists
            str(output_file)
        ]
        
        try:
            self.logger.info(f"Converting: {avi_file.name}")
            
            # Run ffmpeg with progress tracking
            process = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            # Verify output file was created and has reasonable size
            if output_file.exists() and output_file.stat().st_size > 0:
                self.logger.info(f"Successfully converted: {avi_file.name}")
                return True
            else:
                self.logger.error(f"Output file not created or empty: {output_file}")
                return False
                
        except subprocess.CalledProcessError as e:
            self.logger.error(f"FFmpeg error converting {avi_file.name}: {e.stderr}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error converting {avi_file.name}: {e}")
            return False
    
    def convert_batch(self):
        """Convert all AVI files in the input directory to MP4."""
        # Check prerequisites
        if not self.check_ffmpeg():
            raise RuntimeError("FFmpeg is required but not available")
        
        # Create output directory
        self.create_output_directory()
        
        # Get list of AVI files
        avi_files = self.get_avi_files()
        
        if not avi_files:
            self.logger.warning("No AVI files found in input directory")
            return
        
        self.logger.info(f"Starting batch conversion of {len(avi_files)} files")
        self.logger.info(f"Quality preset: {self.quality}")
        
        # Process files with progress bar
        with tqdm(total=len(avi_files), desc="Converting", unit="file") as pbar:
            for avi_file in avi_files:
                pbar.set_description(f"Converting {avi_file.name}")
                
                # Check if already converted
                if self.is_already_converted(avi_file):
                    self.logger.info(f"Skipping {avi_file.name} (already converted)")
                    self.skipped_count += 1
                    pbar.update(1)
                    continue
                
                # Convert file
                if self.convert_file(avi_file):
                    self.converted_count += 1
                else:
                    self.failed_count += 1
                    self.failed_files.append(avi_file.name)
                
                pbar.update(1)
        
        self._print_summary()
    
    def _print_summary(self):
        """Print conversion summary."""
        total_files = self.converted_count + self.skipped_count + self.failed_count
        
        print("\n" + "="*50)
        print("CONVERSION SUMMARY")
        print("="*50)
        print(f"Total files processed: {total_files}")
        print(f"Successfully converted: {self.converted_count}")
        print(f"Skipped (already exists): {self.skipped_count}")
        print(f"Failed: {self.failed_count}")
        
        if self.failed_files:
            print(f"\nFailed files:")
            for file in self.failed_files:
                print(f"  - {file}")
        
        print(f"\nOutput directory: {self.output_dir}")
        print("="*50)
        
        self.logger.info(f"Conversion complete. {self.converted_count} converted, "
                        f"{self.skipped_count} skipped, {self.failed_count} failed")


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Batch convert AVI files to MP4 format using FFmpeg",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python avi_to_mp4_converter.py -i ./input_videos -o ./output_videos
  python avi_to_mp4_converter.py -i "C:/Videos/AVI" -o "C:/Videos/MP4" -q high
        """
    )
    
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='Input directory containing AVI files'
    )
    
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output directory for MP4 files'
    )
    
    parser.add_argument(
        '-q', '--quality',
        choices=['low', 'medium', 'high'],
        default='medium',
        help='Conversion quality preset (default: medium)'
    )
    
    return parser.parse_args()


def main():
    """Main function."""
    try:
        args = parse_arguments()
        
        print("AVI to MP4 Batch Converter")
        print("=" * 30)
        print(f"Input directory: {args.input}")
        print(f"Output directory: {args.output}")
        print(f"Quality preset: {args.quality}")
        print()
        
        # Create converter instance
        converter = AVIToMP4Converter(
            input_dir=args.input,
            output_dir=args.output,
            quality=args.quality
        )
        
        # Start conversion
        converter.convert_batch()
        
    except KeyboardInterrupt:
        print("\nConversion interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
