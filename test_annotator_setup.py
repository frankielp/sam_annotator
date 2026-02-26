#!/usr/bin/env python3
"""
Test script to verify annotation tool setup
"""

import sys
from pathlib import Path

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing imports...")
    try:
        import flask
        print("✓ Flask")
    except ImportError:
        print("✗ Flask - run: pip install flask")
        return False
    
    try:
        import numpy
        print("✓ NumPy")
    except ImportError:
        print("✗ NumPy - run: pip install numpy")
        return False
    
    try:
        import torch
        print(f"✓ PyTorch (CUDA: {torch.cuda.is_available()})")
    except ImportError:
        print("✗ PyTorch - run: pip install torch")
        return False
    
    try:
        import cv2
        print("✓ OpenCV")
    except ImportError:
        print("✗ OpenCV - run: pip install opencv-python")
        return False
    
    try:
        from PIL import Image
        print("✓ Pillow")
    except ImportError:
        print("✗ Pillow - run: pip install Pillow")
        return False
    
    return True

def test_sam2():
    """Test if SAM2 can be imported"""
    print("\nTesting SAM2...")
    
    SAM2_PATH = Path("/root/Segment3D/2dgaussian-lang/submodules/sam2")
    if not SAM2_PATH.exists():
        print(f"✗ SAM2 directory not found: {SAM2_PATH}")
        return False
    
    print(f"✓ SAM2 directory exists: {SAM2_PATH}")
    
    # Add to path
    if str(SAM2_PATH) not in sys.path:
        sys.path.insert(0, str(SAM2_PATH))
    
    try:
        from sam2.build_sam import build_sam2
        from sam2.sam2_image_predictor import SAM2ImagePredictor
        print("✓ SAM2 modules imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import SAM2: {e}")
        return False
    
    return True

def test_checkpoint():
    """Test if SAM2 checkpoint exists"""
    print("\nTesting checkpoint...")
    
    checkpoint_path = Path("/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt")
    if not checkpoint_path.exists():
        print(f"✗ Checkpoint not found: {checkpoint_path}")
        return False
    
    size_mb = checkpoint_path.stat().st_size / (1024 * 1024)
    print(f"✓ Checkpoint exists: {checkpoint_path} ({size_mb:.1f} MB)")
    return True

def test_config():
    """Test if SAM2 config exists"""
    print("\nTesting config...")
    
    config_path = Path("/root/Segment3D/2dgaussian-lang/submodules/sam2/sam2/configs/sam2.1/sam2.1_hiera_l.yaml")
    if not config_path.exists():
        print(f"✗ Config not found: {config_path}")
        return False
    
    print(f"✓ Config exists: {config_path}")
    return True

def test_scannet_data():
    """Test if ScanNet data exists"""
    print("\nTesting ScanNet data...")
    
    scannet_dir = Path("/root/Segment3D/2dgaussian-lang/data/scannet")
    if not scannet_dir.exists():
        print(f"✗ ScanNet directory not found: {scannet_dir}")
        return False
    
    print(f"✓ ScanNet directory exists: {scannet_dir}")
    
    # Count scenes
    scenes = [d for d in scannet_dir.iterdir() if d.is_dir() and d.name.startswith("scene")]
    print(f"✓ Found {len(scenes)} scenes")
    
    if scenes:
        # Check first scene
        first_scene = scenes[0]
        color_dir = first_scene / "color"
        if color_dir.exists():
            images = list(color_dir.glob("*.jpg"))
            print(f"✓ Scene {first_scene.name} has {len(images)} images")
        else:
            print(f"✗ No color directory in {first_scene.name}")
            return False
    
    return True

def test_templates():
    """Test if template file exists"""
    print("\nTesting templates...")
    
    # Get current script directory
    script_dir = Path(__file__).parent.resolve()
    template_path = script_dir / "templates" / "annotator.html"
    
    if not template_path.exists():
        print(f"✗ Template not found: {template_path}")
        return False
    
    print(f"✓ Template exists: {template_path}")
    return True

def main():
    print("="*60)
    print("ScanNet Annotation Tool - Setup Test")
    print("="*60)
    print()
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("SAM2", test_sam2()))
    results.append(("Checkpoint", test_checkpoint()))
    results.append(("Config", test_config()))
    results.append(("ScanNet Data", test_scannet_data()))
    results.append(("Templates", test_templates()))
    
    print("\n" + "="*60)
    print("Summary")
    print("="*60)
    
    all_passed = True
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status:8} - {name}")
        if not passed:
            all_passed = False
    
    print("="*60)
    
    if all_passed:
        print("\n✓ All tests passed! You can run the annotator with:")
        print("  python3 scannet_annotator.py")
        print("  or")
        print("  ./start_annotator.sh")
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()

