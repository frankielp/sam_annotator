#!/bin/bash

# ScanNet Annotation Tool Startup Script

echo "=========================================="
echo "ScanNet 2D Annotation Tool"
echo "=========================================="
echo ""

# Check if running from correct directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Check if dependencies are installed
echo "Checking dependencies..."
python3 -c "import flask, numpy, torch, cv2, PIL" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Missing dependencies. Installing..."
    pip install -r requirements_annotator.txt
fi

# Check CUDA availability
echo ""
echo "Checking CUDA..."
python3 -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"

# Check if SAM2 checkpoint exists
CHECKPOINT="/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt"
if [ ! -f "$CHECKPOINT" ]; then
    echo ""
    echo "WARNING: SAM2 checkpoint not found at:"
    echo "$CHECKPOINT"
    echo ""
fi

# Check if ScanNet data exists
SCANNET_DIR="/root/Segment3D/2dgaussian-lang/data/scannet"
if [ ! -d "$SCANNET_DIR" ]; then
    echo ""
    echo "WARNING: ScanNet data directory not found at:"
    echo "$SCANNET_DIR"
    echo ""
fi

echo ""
echo "=========================================="
echo "Starting annotation server..."
echo "Open browser at: http://localhost:5000"
echo "Press Ctrl+C to stop"
echo "=========================================="
echo ""

# Run the annotation tool
python3 scannet_annotator.py

