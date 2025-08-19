# Image Center Crop Tools

Three complementary Python scripts for working with the center 1484x1484 portion of 2048x2048 PNG images:

1. **`remove_center_crop.py`** - Removes the center portion, creating a "frame" effect
2. **`extract_center_crop.py`** - Extracts and saves only the center portion
3. **`consolidate_center_image.py`** - Places 1484x1484 images in the center of 2048x2048 canvas

## Setup

### 1. Install Requirements
```bash
pip install Pillow
```

### 2. Folder Structure
The scripts automatically create and use these folders:
```
BigyanWorkflowAutomate/
├── source/              # Place 2048x2048 PNG images here (for remove/extract)
├── consolidate_source/  # Place 1484x1484 PNG images here (for consolidate)
├── target/              # All processed images appear here
├── remove_center_crop.py
├── extract_center_crop.py
└── consolidate_center_image.py
```

## Usage

### Remove Center (Frame Effect)
1. **Upload Images**: Place all your PNG images in the `source` folder
2. **Run Script**: Execute the command below
3. **Get Results**: Find frame images in the `target` folder

```bash
python remove_center_crop.py
```

### Extract Center Only
1. **Upload Images**: Place all your PNG images in the `source` folder
2. **Run Script**: Execute the command below
3. **Get Results**: Find center portions in the `target` folder

```bash
python extract_center_crop.py
```

### Consolidate Center Images (Overlay)
1. **Prepare Images**: Have a base image (e.g., 2048x2048) and an overlay image (e.g., 1484x1484)
2. **Run Script**: Execute the command with both images as arguments
3. **Get Results**: Find the combined image in the `target` folder

```bash
python consolidate_center_image.py base_image.png overlay_image.png
```

### Preview Mode
See what will be processed without actually processing:
```bash
# Preview for frame creation
python remove_center_crop.py --preview

# Preview for center extraction  
python extract_center_crop.py --preview

# Preview for consolidation
python consolidate_center_image.py base_image.png overlay_image.png --preview
```

### Process Single Image
```bash
# Remove center from specific image
python remove_center_crop.py path/to/your/image.png

# Extract center from specific image
python extract_center_crop.py path/to/your/image.png

# Overlay specific images
python consolidate_center_image.py base_image.png overlay_image.png
```

### Advanced Options
```bash
# Process specific image with custom output (remove center)
python remove_center_crop.py input.png -o custom_frame.png

# Process specific image with custom output (extract center)
python extract_center_crop.py input.png -o custom_center.png

# Process specific images with custom output (overlay)
python consolidate_center_image.py base.png overlay.png -o custom_result.png

# Preview specific images
python remove_center_crop.py input.png --preview
python extract_center_crop.py input.png --preview
python consolidate_center_image.py base.png overlay.png --preview
```

## How It Works

### Remove Center Script (`remove_center_crop.py`)
- **Input**: 2048x2048 PNG images
- **Process**: Removes center 1484x1484 region (282px border on each side)
- **Output**: PNG with transparent center, keeping only the outer frame
- **Naming**: Processed images get `_center_removed` suffix

### Extract Center Script (`extract_center_crop.py`)
- **Input**: 2048x2048 PNG images  
- **Process**: Extracts center 1484x1484 region
- **Output**: 1484x1484 PNG containing only the center portion
- **Naming**: Processed images get `_center_extracted` suffix

### Consolidate Center Script (`consolidate_center_image.py`)
- **Input**: Two images - base image (larger) and overlay image (smaller)
- **Process**: Overlays the smaller image onto the center of the larger base image
- **Output**: Combined image with overlay perfectly centered on base
- **Naming**: Default naming combines both image names, or use custom output
- **Features**: Preserves both images with proper transparency handling

## Examples

### Before Processing:
```
source/
├── bg.png (2048x2048)           # Base images for overlay
├── frame.png (2048x2048)        # Base images for remove/extract
└── photo.png (2048x2048)

consolidate_source/
├── center1.png (1484x1484)      # Overlay images
├── logo.png (1484x1484)         # Overlay images  
└── splash.png (1484x1484)       # Overlay images
```

### After Processing (Remove Center):
```
target/
├── image1_center_removed.png    # Frame only (2048x2048 with transparent center)
├── image2_center_removed.png    # Frame only
└── photo_center_removed.png     # Frame only
```

### After Processing (Extract Center):
```
target/
├── image1_center_extracted.png  # Center only (1484x1484)
├── image2_center_extracted.png  # Center only  
└── photo_center_extracted.png   # Center only
```

### After Processing (Consolidate/Overlay):
```
target/
├── bg_consolidated.png          # bg.png with overlay image in center
├── frame_consolidated.png       # frame.png with overlay image in center  
└── photo_consolidated.png       # photo.png with overlay image in center
```

## Features

- ✅ Batch processing of multiple images
- ✅ Automatic folder management
- ✅ Transparent center removal
- ✅ Preview mode
- ✅ Error handling and validation
- ✅ Works with any image size (proportional center crop)
- ✅ Preserves image quality and transparency

## Troubleshooting

**No images found**: Make sure your PNG files are in the `source` folder

**Permission errors**: Ensure you have write permissions in the current directory

**Memory errors**: Large images may require more RAM - process one at a time if needed

## Output Format

The processed images will have:
- Same dimensions as input
- Transparent center region
- Preserved outer border (frame effect)
- PNG format with alpha channel support
