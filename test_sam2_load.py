#!/usr/bin/env python3
"""Quick test to verify SAM2 loads correctly"""

import sys
from pathlib import Path

# Add SAM2 to path
SAM2_PATH = Path("/root/Segment3D/2dgaussian-lang/submodules/sam2")
if str(SAM2_PATH) not in sys.path:
    sys.path.insert(0, str(SAM2_PATH))

import torch
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor

print("Testing SAM2 loading...")
print(f"CUDA available: {torch.cuda.is_available()}")
print()

SAM2_CHECKPOINT = "/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt"
SAM2_CONFIG = "configs/sam2.1/sam2.1_hiera_l.yaml"  # Match format from HF_MODEL_ID_TO_FILENAMES

try:
    print(f"Loading model from: {SAM2_CHECKPOINT}")
    print(f"Using config: {SAM2_CONFIG}")
    print()
    
    sam2_model = build_sam2(
        config_file=SAM2_CONFIG,
        ckpt_path=SAM2_CHECKPOINT,
        device="cuda" if torch.cuda.is_available() else "cpu"
    )
    
    predictor = SAM2ImagePredictor(sam2_model)
    
    print("✓ SAM2 loaded successfully!")
    print(f"✓ Predictor ready: {type(predictor).__name__}")
    print()
    print("Tool is ready to run!")
    
except Exception as e:
    print(f"✗ Error loading SAM2: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

