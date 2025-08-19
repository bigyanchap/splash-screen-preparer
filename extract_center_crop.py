#!/usr/bin/env python3
"""
Script to extract the center 1484x1484 portion from a 2048x2048 PNG image.
This is the complement to remove_center_crop.py - it saves ONLY the center portion.

Usage:
1. Place your PNG images in the 'source' folder
2. Run the script to extract center portions from all images or specify a single image
3. Find the extracted center portions in the 'target' folder
"""

import sys
import os
import glob
from PIL import Image
import argparse


def extract_center_crop(input_path, output_path=None):
    """
    Extract the center 1484x1484 portion from a 2048x2048 PNG image.
    
    Args:
        input_path (str): Path to the input PNG image
        output_path (str): Path for the output image (optional)
    
    Returns:
        str: Path to the output image
    """
    try:
        # Open the image
        with Image.open(input_path) as img:
            # Verify image dimensions
            width, height = img.size
            print(f"Input image dimensions: {width}x{height}")
            
            if width != 2048 or height != 2048:
                print(f"Warning: Expected 2048x2048 image, got {width}x{height}")
                print("Proceeding with center crop calculation based on actual dimensions...")
            
            # Calculate crop dimensions
            # For a 2048x2048 image, center 1484x1484 starts at (282, 282)
            # (2048 - 1484) / 2 = 282
            crop_size = 1484
            border_size = (min(width, height) - crop_size) // 2
            
            # Calculate crop coordinates (left, top, right, bottom)
            left = border_size
            top = border_size
            right = left + crop_size
            bottom = top + crop_size
            
            print(f"Extracting center region: ({left}, {top}) to ({right}, {bottom})")
            print(f"Center crop size: {right-left}x{bottom-top}")
            
            # Extract the center portion
            center_crop = img.crop((left, top, right, bottom))
            
            # Generate output path if not provided
            if output_path is None:
                base, ext = os.path.splitext(input_path)
                output_path = f"{base}_center_extracted{ext}"
            
            # Save the result
            center_crop.save(output_path, 'PNG')
            print(f"Extracted center saved to: {output_path}")
            
            return output_path
            
    except FileNotFoundError:
        print(f"Error: Input file '{input_path}' not found.")
        return None
    except Exception as e:
        print(f"Error processing image: {str(e)}")
        return None


def ensure_folders():
    """Create source and target folders if they don't exist."""
    os.makedirs("source", exist_ok=True)
    os.makedirs("target", exist_ok=True)


def process_all_images():
    """Process all PNG images in the source folder."""
    ensure_folders()
    
    # Find all PNG files in source folder
    png_files = glob.glob("source/*.png")
    
    if not png_files:
        print("No PNG files found in the 'source' folder.")
        print("Please place your PNG images in the 'source' folder and try again.")
        return False
    
    print(f"Found {len(png_files)} PNG file(s) in source folder:")
    for file in png_files:
        print(f"  - {os.path.basename(file)}")
    print()
    
    success_count = 0
    for input_path in png_files:
        filename = os.path.basename(input_path)
        name, ext = os.path.splitext(filename)
        output_path = os.path.join("target", f"{name}_center_extracted{ext}")
        
        print(f"Processing: {filename}")
        result = extract_center_crop(input_path, output_path)
        if result:
            success_count += 1
        print()
    
    print(f"Successfully processed {success_count} out of {len(png_files)} images.")
    print("Center portions saved in the 'target' folder.")
    return success_count > 0


def main():
    parser = argparse.ArgumentParser(
        description="Extract center 1484x1484 portion from PNG images",
        epilog="""
Examples:
  python extract_center_crop.py                    # Extract centers from all PNG files in 'source' folder
  python extract_center_crop.py image.png          # Extract center from specific image
  python extract_center_crop.py --preview          # Preview all images in source folder
        """
    )
    parser.add_argument(
        "input", 
        nargs="?",
        help="Path to specific PNG image (optional - if not provided, processes all images in 'source' folder)"
    )
    parser.add_argument(
        "-o", "--output", 
        help="Path for the output image (optional, only used with specific input file)"
    )
    parser.add_argument(
        "--preview", 
        action="store_true", 
        help="Show preview information without processing"
    )
    
    args = parser.parse_args()
    
    # If no input specified, process all images in source folder
    if args.input is None:
        if args.preview:
            ensure_folders()
            png_files = glob.glob("source/*.png")
            if not png_files:
                print("No PNG files found in the 'source' folder.")
                return
            
            print("Preview of images in source folder:")
            for input_path in png_files:
                try:
                    with Image.open(input_path) as img:
                        width, height = img.size
                        filename = os.path.basename(input_path)
                        print(f"\n{filename}:")
                        print(f"  Dimensions: {width}x{height}")
                        print(f"  Format: {img.format}")
                        crop_size = 1484
                        border_size = (min(width, height) - crop_size) // 2
                        print(f"  Will extract center {crop_size}x{crop_size} region")
                        print(f"  Starting at position: ({border_size}, {border_size})")
                        print(f"  Final extracted size: {crop_size}x{crop_size}")
                except Exception as e:
                    print(f"  Error reading {filename}: {str(e)}")
        else:
            success = process_all_images()
            if not success:
                sys.exit(1)
        return
    
    # Process specific file
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' does not exist.")
        sys.exit(1)
    
    if args.preview:
        try:
            with Image.open(args.input) as img:
                width, height = img.size
                print(f"Input image: {args.input}")
                print(f"Dimensions: {width}x{height}")
                print(f"Format: {img.format}")
                crop_size = 1484
                border_size = (min(width, height) - crop_size) // 2
                print(f"Will extract center {crop_size}x{crop_size} region")
                print(f"Starting at position: ({border_size}, {border_size})")
                print(f"Final extracted size: {crop_size}x{crop_size}")
        except Exception as e:
            print(f"Error reading image: {str(e)}")
            sys.exit(1)
    else:
        result = extract_center_crop(args.input, args.output)
        if result is None:
            sys.exit(1)


if __name__ == "__main__":
    main()
