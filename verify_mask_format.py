#!/usr/bin/env python3
"""
Verify that saved masks are in binary black/white format
"""

import cv2
import numpy as np
from pathlib import Path
import sys

def check_mask_format(mask_path):
    """Check if mask is binary (black/white)"""
    # Load as grayscale
    mask = cv2.imread(str(mask_path), 0)
    
    if mask is None:
        print(f"✗ Could not load: {mask_path}")
        return False
    
    unique_values = np.unique(mask)
    is_binary = len(unique_values) <= 2 and 0 in unique_values and 255 in unique_values
    
    print(f"\nFile: {mask_path.name}")
    print(f"  Shape: {mask.shape}")
    print(f"  Unique values: {unique_values}")
    print(f"  Min: {mask.min()}, Max: {mask.max()}")
    print(f"  Is binary (0/255): {'✓ YES' if is_binary else '✗ NO'}")
    
    return is_binary

def main():
    # Check reference mask from LERF
    print("="*60)
    print("REFERENCE FORMAT (LERF)")
    print("="*60)
    
    ref_mask = Path("/root/Segment3D/2dgaussian-lang/data/lerf_ovs/label/instance/figurines/gt/frame_00041/green apple.jpg")
    if ref_mask.exists():
        check_mask_format(ref_mask)
    else:
        print("Reference mask not found")
    
    # Check saved masks from our tool
    print("\n" + "="*60)
    print("SAVED MASKS (Our Tool)")
    print("="*60)
    
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    
    if not labels_dir.exists():
        print("No saved annotations found yet")
        return
    
    # Find some mask files
    mask_files = list(labels_dir.glob("*/gt/*/*.jpg"))[:5]  # Check first 5
    
    if len(mask_files) == 0:
        print("No mask files found yet. Annotate some images first!")
        return
    
    all_binary = True
    for mask_file in mask_files:
        is_binary = check_mask_format(mask_file)
        if not is_binary:
            all_binary = False
    
    print("\n" + "="*60)
    print("RESULT")
    print("="*60)
    
    if all_binary:
        print("✓ All masks are in correct binary format!")
    else:
        print("✗ Some masks are not in binary format")
        print("  Re-save annotations to update format")

if __name__ == "__main__":
    main()

