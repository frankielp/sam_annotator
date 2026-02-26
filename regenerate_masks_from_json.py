#!/usr/bin/env python3
"""
Regenerate clean binary masks from JSON polygon annotations
This creates clean binary masks without JPEG compression artifacts
"""

import json
import cv2
import numpy as np
from pathlib import Path
from tqdm import tqdm
import argparse

def polygon_to_clean_mask(polygon, height, width):
    """
    Create clean binary mask from polygon coordinates
    
    Args:
        polygon: List of [x, y] coordinates
        height: Image height
        width: Image width
    
    Returns:
        Binary mask (0 or 255)
    """
    # Create empty mask
    mask = np.zeros((height, width), dtype=np.uint8)
    
    if len(polygon) > 0:
        # Convert polygon to numpy array
        pts = np.array(polygon, dtype=np.int32)
        
        # Fill polygon with 255 (white)
        cv2.fillPoly(mask, [pts], 255)
    
    return mask

def regenerate_masks_from_json(json_path, force=False):
    """
    Regenerate all mask images from a JSON annotation file
    
    Args:
        json_path: Path to JSON annotation file
        force: If True, regenerate even if masks exist
    
    Returns:
        Number of masks regenerated
    """
    try:
        # Load JSON
        with open(json_path, 'r') as f:
            data = json.load(f)
        
        # Get image info
        info = data.get('info', {})
        width = info.get('width')
        height = info.get('height')
        image_name = info.get('name')
        
        if not width or not height:
            print(f"✗ Missing image dimensions in {json_path}")
            return 0
        
        # Get objects
        objects = data.get('objects', [])
        
        if len(objects) == 0:
            return 0
        
        # Create output directory
        scene_dir = json_path.parent
        image_stem = Path(image_name).stem
        gt_dir = scene_dir / "gt" / image_stem
        gt_dir.mkdir(parents=True, exist_ok=True)
        
        masks_created = 0
        
        for obj in objects:
            category = obj.get('category', 'object')
            polygon = obj.get('segmentation', [])
            
            if len(polygon) == 0:
                continue
            
            # Output path
            mask_path = gt_dir / f"{category}.jpg"
            
            # Skip if exists and not force
            if mask_path.exists() and not force:
                continue
            
            # Create clean binary mask from polygon
            mask = polygon_to_clean_mask(polygon, height, width)
            
            # Save as grayscale JPEG
            # Use quality 100 to minimize compression artifacts
            cv2.imwrite(str(mask_path), mask, [cv2.IMWRITE_JPEG_QUALITY, 100])
            
            masks_created += 1
        
        return masks_created
        
    except Exception as e:
        print(f"✗ Error processing {json_path}: {e}")
        return 0

def verify_mask_is_clean(mask_path, threshold=0.99):
    """
    Verify that a mask is clean binary (>99% of pixels are 0 or 255)
    
    Args:
        mask_path: Path to mask file
        threshold: Minimum percentage of binary pixels
    
    Returns:
        True if mask is clean, False otherwise
    """
    mask = cv2.imread(str(mask_path), 0)
    if mask is None:
        return False
    
    total_pixels = mask.size
    binary_pixels = np.sum((mask < 10) | (mask > 245))
    
    return (binary_pixels / total_pixels) >= threshold

def main():
    parser = argparse.ArgumentParser(description='Regenerate masks from JSON annotations')
    parser.add_argument('--force', action='store_true',
                       help='Regenerate even if masks already exist')
    parser.add_argument('--verify', action='store_true',
                       help='Verify regenerated masks')
    parser.add_argument('--scene', type=str,
                       help='Process only specific scene (e.g., scene0000_00)')
    
    args = parser.parse_args()
    
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    
    if not labels_dir.exists():
        print("✗ No scannet_labels directory found")
        return
    
    # Find all JSON annotation files
    if args.scene:
        scene_dirs = [labels_dir / args.scene]
    else:
        scene_dirs = [d for d in labels_dir.iterdir() if d.is_dir()]
    
    json_files = []
    for scene_dir in scene_dirs:
        jsons = list(scene_dir.glob("*.json"))
        json_files.extend(jsons)
    
    if len(json_files) == 0:
        print("✗ No JSON annotation files found")
        return
    
    print(f"\nFound {len(json_files)} JSON annotation files")
    print("="*60)
    
    if args.force:
        print("Mode: FORCE REGENERATE (overwrite existing)")
    else:
        print("Mode: Generate missing masks only")
    
    print("\nRegenerating masks from JSON polygons...")
    
    total_masks = 0
    total_files = 0
    
    for json_file in tqdm(json_files, desc="Processing"):
        masks_created = regenerate_masks_from_json(json_file, force=args.force)
        if masks_created > 0:
            total_masks += masks_created
            total_files += 1
    
    print(f"\n{'='*60}")
    print("REGENERATION COMPLETE")
    print(f"{'='*60}")
    print(f"✓ Files processed: {total_files}")
    print(f"✓ Masks regenerated: {total_masks}")
    
    if args.verify and total_masks > 0:
        print(f"\nVerifying regenerated masks...")
        
        # Find all mask files
        all_masks = []
        for scene_dir in scene_dirs:
            gt_dir = scene_dir / "gt"
            if gt_dir.exists():
                masks = list(gt_dir.glob("*/*.jpg"))
                all_masks.extend(masks)
        
        clean_count = 0
        noisy_count = 0
        
        for mask_path in tqdm(all_masks[:50], desc="Verifying"):  # Check first 50
            if verify_mask_is_clean(mask_path):
                clean_count += 1
            else:
                noisy_count += 1
        
        print(f"\n✓ Clean binary masks: {clean_count}")
        print(f"✗ Noisy masks: {noisy_count}")
        
        if noisy_count == 0:
            print("\n🎉 All verified masks are clean binary format!")
        else:
            print(f"\n⚠️  {noisy_count} masks still have noise (may need higher JPEG quality)")
    
    print("\n💡 Tip: Newly annotated images will automatically use this format")

if __name__ == "__main__":
    main()

