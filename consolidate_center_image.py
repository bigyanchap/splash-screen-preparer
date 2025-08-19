#!/usr/bin/env python3
"""
Script to consolidate 1484x1484 PNG images into the center of a 2048x2048 canvas.
This is the reverse operation of extract_center_crop.py - it places small images in the center of larger canvases.

Usage:
1. Place your 1484x1484 PNG images in the 'consolidate_source' folder
2. Run the script to consolidate all images or specify a single image
3. Find the consolidated 2048x2048 images in the 'target' folder
"""

import sys
import os
import glob
from PIL import Image
import argparse


def consolidate_center_image(base_image_path, overlay_image_path, output_path=None):
    """
    Overlay a smaller image (1484x1484) onto the center of a larger base image (2048x2048).
    
    Args:
        base_image_path (str): Path to the base/background image (larger image)
        overlay_image_path (str): Path to the overlay image (smaller image to place on top)
        output_path (str): Path for the output image (optional)
    
    Returns:
        str: Path to the output image
    """
    try:
        # Open both images
        with Image.open(base_image_path) as base_img, Image.open(overlay_image_path) as overlay_img:
            # Get dimensions
            base_width, base_height = base_img.size
            overlay_width, overlay_height = overlay_img.size
            
            print(f"Base image dimensions: {base_width}x{base_height}")
            print(f"Overlay image dimensions: {overlay_width}x{overlay_height}")
            
            # Calculate position to center the overlay on the base image
            paste_x = (base_width - overlay_width) // 2
            paste_y = (base_height - overlay_height) // 2
            
            print(f"Placing overlay at position: ({paste_x}, {paste_y})")
            
            # Create a copy of the base image to work with
            result_img = base_img.copy()
            
            # Convert overlay image to RGBA if it isn't already for proper transparency
            if overlay_img.mode != 'RGBA':
                overlay_rgba = overlay_img.convert('RGBA')
            else:
                overlay_rgba = overlay_img
            
            # Paste the overlay image onto the base image at the calculated position
            # Use the overlay image as mask for proper transparency handling
            result_img.paste(overlay_rgba, (paste_x, paste_y), overlay_rgba)
            
            # Generate output path if not provided
            if output_path is None:
                base_name, ext = os.path.splitext(os.path.basename(base_image_path))
                output_path = f"target/{base_name}_consolidated{ext}"
            
            # Save the result
            result_img.save(output_path, 'PNG')
            print(f"Consolidated image saved to: {output_path}")
            
            return output_path
            
    except FileNotFoundError as e:
        print(f"Error: File not found - {str(e)}")
        return None
    except Exception as e:
        print(f"Error processing images: {str(e)}")
        return None





def main():
    parser = argparse.ArgumentParser(
        description="Overlay smaller images onto the center of larger base images",
        epilog="""
Examples:
  python consolidate_center_image.py base.png overlay.png           # Overlay specific images
  python consolidate_center_image.py base.png overlay.png -o result.png  # Custom output
        """
    )
    parser.add_argument(
        "base_image", 
        help="Path to the base/background image (larger image)"
    )
    parser.add_argument(
        "overlay_image", 
        help="Path to the overlay image (smaller image to place on top)"
    )
    parser.add_argument(
        "-o", "--output", 
        help="Path for the output image (optional)"
    )
    parser.add_argument(
        "--preview", 
        action="store_true", 
        help="Show preview information without processing"
    )
    
    args = parser.parse_args()
    
    # Check if both input files exist
    if not os.path.exists(args.base_image):
        print(f"Error: Base image '{args.base_image}' does not exist.")
        sys.exit(1)
        
    if not os.path.exists(args.overlay_image):
        print(f"Error: Overlay image '{args.overlay_image}' does not exist.")
        sys.exit(1)
    
    if args.preview:
        try:
            with Image.open(args.base_image) as base_img, Image.open(args.overlay_image) as overlay_img:
                base_width, base_height = base_img.size
                overlay_width, overlay_height = overlay_img.size
                
                print(f"Base image: {args.base_image}")
                print(f"  Dimensions: {base_width}x{base_height}")
                print(f"  Format: {base_img.format}")
                
                print(f"\nOverlay image: {args.overlay_image}")
                print(f"  Dimensions: {overlay_width}x{overlay_height}")
                print(f"  Format: {overlay_img.format}")
                
                paste_x = (base_width - overlay_width) // 2
                paste_y = (base_height - overlay_height) // 2
                print(f"\nOverlay will be placed at position: ({paste_x}, {paste_y})")
                
        except Exception as e:
            print(f"Error reading images: {str(e)}")
            sys.exit(1)
    else:
        # Ensure target folder exists
        os.makedirs("target", exist_ok=True)
        
        result = consolidate_center_image(
            args.base_image, 
            args.overlay_image,
            args.output
        )
        if result is None:
            sys.exit(1)


if __name__ == "__main__":
    main()

