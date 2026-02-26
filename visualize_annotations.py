#!/usr/bin/env python3
"""
Visualization tool for saved annotations
Shows the original image with overlaid segmentation masks
"""

import json
import cv2
import numpy as np
from pathlib import Path
import argparse
import random

def load_annotation(json_path):
    """Load annotation from JSON file"""
    with open(json_path, 'r') as f:
        return json.load(f)

def polygon_to_mask(polygon, height, width):
    """Convert polygon to binary mask"""
    mask = np.zeros((height, width), dtype=np.uint8)
    if len(polygon) > 0:
        pts = np.array(polygon, dtype=np.int32)
        cv2.fillPoly(mask, [pts], 255)
    return mask

def generate_color(seed):
    """Generate a random color based on seed"""
    random.seed(seed)
    return [random.randint(50, 255) for _ in range(3)]

def visualize_annotation(image_path, json_path, output_path=None):
    """Visualize annotation on image"""
    
    # Load image
    image = cv2.imread(str(image_path))
    if image is None:
        print(f"Error: Could not load image {image_path}")
        return False
    
    height, width = image.shape[:2]
    
    # Load annotation
    annotation = load_annotation(json_path)
    objects = annotation.get('objects', [])
    
    if len(objects) == 0:
        print(f"Warning: No objects in annotation {json_path}")
        return False
    
    # Create overlay
    overlay = image.copy()
    mask_overlay = np.zeros_like(image)
    
    print(f"\nImage: {image_path.name}")
    print(f"Size: {width}x{height}")
    print(f"Objects: {len(objects)}")
    print("-" * 50)
    
    for idx, obj in enumerate(objects):
        category = obj.get('category', 'unknown')
        polygon = obj.get('segmentation', [])
        
        if len(polygon) == 0:
            print(f"  {idx+1}. {category} - Empty polygon")
            continue
        
        # Generate color for this object
        color = generate_color(category)
        
        # Create mask
        mask = polygon_to_mask(polygon, height, width)
        
        # Draw filled polygon on mask overlay
        mask_colored = np.zeros_like(image)
        mask_colored[mask > 0] = color
        mask_overlay = cv2.addWeighted(mask_overlay, 1.0, mask_colored, 0.6, 0)
        
        # Draw polygon outline
        pts = np.array(polygon, dtype=np.int32)
        cv2.polylines(overlay, [pts], True, color, 2)
        
        # Draw label
        if len(polygon) > 0:
            centroid_x = int(np.mean([p[0] for p in polygon]))
            centroid_y = int(np.mean([p[1] for p in polygon]))
            
            # Draw text background
            text = f"{idx+1}:{category}"
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.6
            thickness = 2
            (text_w, text_h), _ = cv2.getTextSize(text, font, font_scale, thickness)
            
            cv2.rectangle(overlay, 
                         (centroid_x - 5, centroid_y - text_h - 5),
                         (centroid_x + text_w + 5, centroid_y + 5),
                         (0, 0, 0), -1)
            
            cv2.putText(overlay, text, (centroid_x, centroid_y),
                       font, font_scale, (255, 255, 255), thickness)
        
        # Print stats
        mask_area = np.sum(mask > 0)
        mask_percentage = (mask_area / (height * width)) * 100
        print(f"  {idx+1}. {category:20s} - {len(polygon):4d} points - {mask_percentage:5.2f}% of image")
    
    # Blend mask overlay with image
    result = cv2.addWeighted(overlay, 0.7, mask_overlay, 0.3, 0)
    
    # Save or display
    if output_path:
        cv2.imwrite(str(output_path), result)
        print(f"\nSaved visualization to: {output_path}")
    else:
        # Display
        window_name = f"Annotation: {image_path.name}"
        cv2.imshow(window_name, result)
        print("\nPress any key to close...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    return True

def visualize_scene(scene_name, output_dir=None):
    """Visualize all annotations in a scene"""
    
    scannet_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet")
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    
    scene_labels = labels_dir / scene_name
    scene_images = scannet_dir / scene_name / "color"
    
    if not scene_labels.exists():
        print(f"Error: No annotations found for {scene_name}")
        return
    
    if not scene_images.exists():
        print(f"Error: No images found for {scene_name}")
        return
    
    # Find all annotation files
    json_files = sorted(scene_labels.glob("*.json"))
    
    if len(json_files) == 0:
        print(f"No annotation files found in {scene_labels}")
        return
    
    print(f"\nFound {len(json_files)} annotated images in {scene_name}")
    print("=" * 60)
    
    # Create output directory if needed
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process each annotation
    for json_file in json_files:
        image_name = json_file.stem + ".jpg"
        image_path = scene_images / image_name
        
        if not image_path.exists():
            print(f"Warning: Image not found: {image_path}")
            continue
        
        output_path = None
        if output_dir:
            output_path = output_dir / f"{json_file.stem}_vis.jpg"
        
        visualize_annotation(image_path, json_file, output_path)
        print()

def main():
    parser = argparse.ArgumentParser(description='Visualize ScanNet annotations')
    parser.add_argument('--scene', type=str, help='Scene name (e.g., scene0000_00)')
    parser.add_argument('--image', type=str, help='Specific image name (e.g., 0.jpg)')
    parser.add_argument('--output', type=str, help='Output directory for visualizations')
    parser.add_argument('--list', action='store_true', help='List available scenes')
    
    args = parser.parse_args()
    
    labels_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")
    
    if args.list:
        # List available scenes
        if not labels_dir.exists():
            print("No annotations found")
            return
        
        scenes = sorted([d.name for d in labels_dir.iterdir() if d.is_dir()])
        print("\nAvailable annotated scenes:")
        print("-" * 40)
        for scene in scenes:
            json_count = len(list((labels_dir / scene).glob("*.json")))
            print(f"  {scene:20s} - {json_count:3d} images")
        print()
        return
    
    if not args.scene:
        print("Error: Please specify --scene or use --list to see available scenes")
        parser.print_help()
        return
    
    if args.image:
        # Visualize specific image
        scene_labels = labels_dir / args.scene
        scene_images = Path("/root/Segment3D/2dgaussian-lang/data/scannet") / args.scene / "color"
        
        json_path = scene_labels / (Path(args.image).stem + ".json")
        image_path = scene_images / args.image
        
        if not json_path.exists():
            print(f"Error: Annotation not found: {json_path}")
            return
        
        if not image_path.exists():
            print(f"Error: Image not found: {image_path}")
            return
        
        output_path = None
        if args.output:
            output_dir = Path(args.output)
            output_dir.mkdir(parents=True, exist_ok=True)
            output_path = output_dir / f"{Path(args.image).stem}_vis.jpg"
        
        visualize_annotation(image_path, json_path, output_path)
    else:
        # Visualize entire scene
        visualize_scene(args.scene, args.output)

if __name__ == "__main__":
    main()

