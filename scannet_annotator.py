#!/usr/bin/env python3
"""
ScanNet 2D Segmentation Annotation Tool
Uses SAM2 for interactive segmentation with positive/negative clicks
"""

import os
import sys
import json
import numpy as np
import torch
from flask import Flask, render_template, request, jsonify, send_from_directory
from pathlib import Path
import cv2
from PIL import Image
import io
import base64

# Add SAM2 to path
SAM2_PATH = Path("/root/Segment3D/2dgaussian-lang/submodules/sam2")
if str(SAM2_PATH) not in sys.path:
    sys.path.insert(0, str(SAM2_PATH))

# SAM2 imports
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

app = Flask(__name__)

# Configuration
SCANNET_DATA_DIR = Path("/root/Segment3D/2dgaussian-lang/data/scannet")
SAM2_CHECKPOINT = "/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt"
SAM2_CONFIG = "configs/sam2.1/sam2.1_hiera_l.yaml"  # Config path used by Hydra
OUTPUT_DIR = Path("/root/Segment3D/2dgaussian-lang/data/scannet_labels")

# Global variables
predictor = None
current_image = None
current_image_path = None

def init_sam2():
    """Initialize SAM2 predictor"""
    global predictor
    print(f"Loading SAM2 model from {SAM2_CHECKPOINT}")
    print(f"Using config: {SAM2_CONFIG}")
    
    # Build SAM2 model
    # Config path is relative to sam2/configs/ directory (Hydra requirement)
    sam2_model = build_sam2(
        config_file=SAM2_CONFIG,
        ckpt_path=SAM2_CHECKPOINT,
        device="cuda" if torch.cuda.is_available() else "cpu"
    )
    
    predictor = SAM2ImagePredictor(sam2_model)
    print("SAM2 model loaded successfully!")

def get_available_scenes():
    """Get list of available ScanNet scenes"""
    scenes = []
    if SCANNET_DATA_DIR.exists():
        for scene_dir in sorted(SCANNET_DATA_DIR.iterdir()):
            if scene_dir.is_dir() and scene_dir.name.startswith("scene"):
                color_dir = scene_dir / "color"
                if color_dir.exists():
                    scenes.append(scene_dir.name)
    return scenes

def get_scene_images(scene_name):
    """Get list of images for a given scene"""
    color_dir = SCANNET_DATA_DIR / scene_name / "color"
    if not color_dir.exists():
        return []
    
    images = []
    for img_file in sorted(color_dir.glob("*.jpg"), key=lambda x: int(x.stem)):
        images.append({
            "name": img_file.name,
            "path": str(img_file.relative_to(SCANNET_DATA_DIR))
        })
    return images

def mask_to_polygon(mask):
    """Convert binary mask to polygon coordinates"""
    # Find contours
    contours, _ = cv2.findContours(
        mask.astype(np.uint8), 
        cv2.RETR_EXTERNAL, 
        cv2.CHAIN_APPROX_SIMPLE
    )
    
    if len(contours) == 0:
        return []
    
    # Get the largest contour
    contour = max(contours, key=cv2.contourArea)
    
    # Simplify contour
    epsilon = 0.001 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    
    # Convert to list of [x, y] coordinates
    polygon = approx.reshape(-1, 2).tolist()
    
    return polygon

def polygon_to_mask(polygon, height, width):
    """Convert polygon coordinates to binary mask"""
    mask = np.zeros((height, width), dtype=np.uint8)
    if len(polygon) > 0:
        pts = np.array(polygon, dtype=np.int32)
        cv2.fillPoly(mask, [pts], 1)
    return mask

def encode_mask_to_base64(mask):
    """Encode mask as base64 PNG for visualization"""
    # Create RGBA image with transparent background
    h, w = mask.shape
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    
    # Set mask area to semi-transparent color
    rgba[mask > 0] = [0, 255, 0, 128]  # Green with alpha
    
    # Convert to PNG
    img = Image.fromarray(rgba, 'RGBA')
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    # Encode to base64
    img_base64 = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/png;base64,{img_base64}"

@app.route('/')
def index():
    """Main annotation interface"""
    return render_template('annotator.html')

@app.route('/api/scenes')
def get_scenes():
    """API endpoint to get available scenes"""
    scenes = get_available_scenes()
    return jsonify({"scenes": scenes})

@app.route('/api/scene/<scene_name>/images')
def get_images(scene_name):
    """API endpoint to get images for a scene"""
    images = get_scene_images(scene_name)
    return jsonify({"images": images})

@app.route('/api/image/<path:image_path>')
def serve_image(image_path):
    """Serve ScanNet images"""
    full_path = SCANNET_DATA_DIR / image_path
    if full_path.exists():
        return send_from_directory(full_path.parent, full_path.name)
    return "Image not found", 404

@app.route('/api/load_image', methods=['POST'])
def load_image():
    """Load an image into SAM2 predictor"""
    global current_image, current_image_path, predictor
    
    data = request.json
    image_path = data.get('image_path')
    
    if not image_path:
        return jsonify({"error": "No image path provided"}), 400
    
    full_path = SCANNET_DATA_DIR / image_path
    if not full_path.exists():
        return jsonify({"error": "Image not found"}), 404
    
    # Load image
    image = cv2.imread(str(full_path))
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    current_image = image
    current_image_path = image_path
    
    # Set image in predictor
    predictor.set_image(image)
    
    return jsonify({
        "success": True,
        "width": image.shape[1],
        "height": image.shape[0]
    })

@app.route('/api/predict', methods=['POST'])
def predict_mask():
    """Predict segmentation mask based on clicks"""
    global predictor, current_image
    
    if current_image is None:
        return jsonify({"error": "No image loaded"}), 400
    
    data = request.json
    positive_clicks = data.get('positive_clicks', [])
    negative_clicks = data.get('negative_clicks', [])
    
    if len(positive_clicks) == 0:
        return jsonify({"error": "Need at least one positive click"}), 400
    
    # Prepare input points and labels
    points = []
    labels = []
    
    for click in positive_clicks:
        points.append([click['x'], click['y']])
        labels.append(1)  # Positive
    
    for click in negative_clicks:
        points.append([click['x'], click['y']])
        labels.append(0)  # Negative
    
    points = np.array(points)
    labels = np.array(labels)
    
    # Predict mask
    masks, scores, logits = predictor.predict(
        point_coords=points,
        point_labels=labels,
        multimask_output=False
    )
    
    # Get the best mask
    mask = masks[0]
    score = float(scores[0])
    
    # Convert mask to polygon
    polygon = mask_to_polygon(mask)
    
    # Encode mask for visualization
    mask_base64 = encode_mask_to_base64(mask)
    
    return jsonify({
        "success": True,
        "mask": mask_base64,
        "polygon": polygon,
        "score": score
    })

@app.route('/api/save', methods=['POST'])
def save_annotation():
    """Save annotation to disk"""
    global current_image_path, current_image
    
    if current_image is None or current_image_path is None:
        return jsonify({"error": "No image loaded"}), 400
    
    data = request.json
    scene_name = data.get('scene_name')
    image_name = data.get('image_name')
    objects = data.get('objects', [])
    
    if not scene_name or not image_name:
        return jsonify({"error": "Missing scene or image name"}), 400
    
    # Create output directory
    scene_output_dir = OUTPUT_DIR / scene_name
    scene_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Prepare JSON data
    json_data = {
        "info": {
            "name": image_name,
            "width": current_image.shape[1],
            "height": current_image.shape[0],
            "depth": 3,
            "note": ""
        },
        "objects": []
    }
    
    # Add objects
    for obj in objects:
        json_data["objects"].append({
            "category": obj.get("category", "object"),
            "group": obj.get("group", 0),
            "segmentation": obj.get("polygon", [])
        })
    
    # Save JSON file
    json_filename = Path(image_name).stem + ".json"
    json_path = scene_output_dir / json_filename
    
    with open(json_path, 'w') as f:
        json.dump(json_data, f, indent=4)
    
    # Also save the mask images for each object
    gt_dir = scene_output_dir / "gt" / Path(image_name).stem
    gt_dir.mkdir(parents=True, exist_ok=True)
    
    for obj in objects:
        category = obj.get("category", "object")
        polygon = obj.get("polygon", [])
        
        if len(polygon) > 0:
            # Create binary mask from polygon (0 and 1)
            mask = polygon_to_mask(
                polygon, 
                current_image.shape[0], 
                current_image.shape[1]
            )
            
            # Convert to binary black/white image (0 = black, 255 = white)
            binary_mask = (mask * 255).astype(np.uint8)
            
            # Save as grayscale binary mask image with high quality to minimize compression artifacts
            mask_img_path = gt_dir / f"{category}.jpg"
            cv2.imwrite(str(mask_img_path), binary_mask, [cv2.IMWRITE_JPEG_QUALITY, 100])
    
    return jsonify({
        "success": True,
        "saved_path": str(json_path)
    })

@app.route('/api/load_annotation', methods=['POST'])
def load_annotation():
    """Load existing annotation for an image"""
    data = request.json
    scene_name = data.get('scene_name')
    image_name = data.get('image_name')
    
    if not scene_name or not image_name:
        return jsonify({"error": "Missing scene or image name"}), 400
    
    # Check if annotation exists
    json_filename = Path(image_name).stem + ".json"
    json_path = OUTPUT_DIR / scene_name / json_filename
    
    if not json_path.exists():
        return jsonify({"objects": []})
    
    # Load annotation
    with open(json_path, 'r') as f:
        json_data = json.load(f)
    
    # Extract objects
    objects = []
    for obj in json_data.get("objects", []):
        objects.append({
            "category": obj.get("category", "object"),
            "group": obj.get("group", 0),
            "polygon": obj.get("segmentation", [])
        })
    
    return jsonify({"objects": objects})

if __name__ == '__main__':
    # Initialize SAM2
    init_sam2()
    
    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Run Flask app
    print("\n" + "="*60)
    print("ScanNet 2D Segmentation Annotation Tool")
    print("="*60)
    print(f"Open your browser and go to: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)

