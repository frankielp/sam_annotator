# 🎯 ScanNet 2D Segmentation Annotation Tool - Complete Package

## 📦 What's Included

This package provides a complete web-based annotation tool for labeling 2D segmentation masks on ScanNet data using SAM2 (Segment Anything Model 2).

### Main Components

1. **`scannet_annotator.py`** - Main Flask web application with SAM2 integration
2. **`templates/annotator.html`** - Modern, responsive web interface
3. **`start_annotator.sh`** - Quick start script
4. **`test_annotator_setup.py`** - Setup verification tool

### Helper Tools

5. **`visualize_annotations.py`** - Visualize saved annotations with overlays
6. **`annotation_stats.py`** - Generate statistics and reports
7. **`QUICK_START_ANNOTATOR.md`** - Quick start guide
8. **`README_ANNOTATOR.md`** - Full documentation

---

## 🚀 Getting Started (3 Steps)

### Step 1: Verify Setup
```bash
cd /root/Segment3D
conda activate /root/envs/2dgs-lang
python3 test_annotator_setup.py
```

### Step 2: Start Server
```bash
./start_annotator.sh
# OR
python3 scannet_annotator.py
```

### Step 3: Open Browser
Navigate to: **http://localhost:5000**

---

## 🎨 Web Interface Features

### Sidebar (Left)
- **Scene Selection**: Dropdown to choose ScanNet scene
- **Image Grid**: Thumbnails of all images in scene
- **Click Mode**: Toggle between Positive (✓) and Negative (✗)
- **Clicks List**: View and remove individual clicks
- **Object Management**: Name and save segmented objects
- **Saved Objects**: List of completed objects in current image

### Main Canvas (Right)
- **Image Display**: High-resolution image viewer
- **Interactive Segmentation**: Click to add points
- **Mask Overlay**: Real-time mask visualization (semi-transparent green)
- **Zoom & Pan**: (via browser native zoom)

### Keyboard Shortcuts
- `P` - Positive click mode
- `N` - Negative click mode
- `C` - Clear clicks
- `Ctrl+Enter` - Confirm object
- `Ctrl+S` - Save annotation

---

## 📊 Annotation Workflow

```
1. Select Scene (e.g., scene0000_00)
   ↓
2. Load Image (click thumbnail)
   ↓
3. Click Object (positive mode)
   ↓
4. Refine Mask (add more clicks)
   ↓
5. Name Object (e.g., "chair")
   ↓
6. Confirm & Add
   ↓
7. Repeat for more objects
   ↓
8. Save Annotation
   ↓
9. Next Image
```

---

## 📁 Output Structure

```
scannet_labels/
├── scene0000_00/
│   ├── 0.json                    # Metadata & polygons
│   ├── 100.json
│   ├── 200.json
│   └── gt/
│       ├── 0/                     # Masks for image 0
│       │   ├── chair.jpg
│       │   ├── table.jpg
│       │   └── monitor.jpg
│       ├── 100/
│       │   ├── desk.jpg
│       │   └── bed.jpg
│       └── 200/
│           └── cabinet.jpg
├── scene0062_00/
│   └── ...
└── scene0070_00/
    └── ...
```

### JSON Format
```json
{
    "info": {
        "name": "0.jpg",
        "width": 1280,
        "height": 720,
        "depth": 3,
        "note": ""
    },
    "objects": [
        {
            "category": "chair",
            "group": 0,
            "segmentation": [[x1,y1], [x2,y2], [x3,y3], ...]
        },
        {
            "category": "table",
            "group": 1,
            "segmentation": [[x1,y1], [x2,y2], [x3,y3], ...]
        }
    ]
}
```

---

## 🔧 Helper Tools Usage

### 1. Visualize Annotations

View saved annotations with colored overlays:

```bash
# List all annotated scenes
python3 visualize_annotations.py --list

# Visualize entire scene (saves to files)
python3 visualize_annotations.py --scene scene0000_00 --output ./visualizations

# Visualize specific image (opens window)
python3 visualize_annotations.py --scene scene0000_00 --image 0.jpg

# Save specific image visualization
python3 visualize_annotations.py --scene scene0000_00 --image 0.jpg --output ./vis
```

**Output**: Images with colored masks and labels

### 2. Annotation Statistics

Generate reports and statistics:

```bash
# Show available scenes
python3 annotation_stats.py

# Analyze specific scene
python3 annotation_stats.py --scene scene0000_00

# Compare with expected classes
python3 annotation_stats.py --scene scene0000_00 --compare

# Analyze all scenes
python3 annotation_stats.py --all

# Export statistics to CSV
python3 annotation_stats.py --all --export stats.csv
```

**Output**: Statistics on images, objects, categories, coverage

---

## 📈 Example Statistics Output

```
============================================================
Scene: scene0000_00
============================================================
Annotated Images: 15
Total Objects: 42
Unique Categories: 12

Objects per Image: 2.80 avg
Points per Object: 127.3 avg, 45 min, 312 max

Category                      Count   Images
------------------------------------------------------------
chair                            8        6
table                            6        5
monitor                          5        4
desk                             4        3
cabinet                          3        3
...

============================================================
Comparison with Expected Classes
============================================================
Expected Classes: 26
Annotated Classes: 12
Missing (14):
  - backpack
  - bicycle
  - clock
  ...
Coverage: 12/26 (46.2%)
```

---

## 🎯 Best Practices

### For High-Quality Annotations

1. **Start Center**: First click in the middle of object
2. **Add Boundaries**: Click on edges if parts are missing
3. **Use Negatives**: Remove incorrect areas with negative clicks
4. **Check Carefully**: Verify mask covers entire object
5. **Consistent Names**: Use standardized category names

### For Efficient Workflow

1. **Group Similar Objects**: Annotate all chairs, then all tables
2. **Keyboard Shortcuts**: Learn and use shortcuts
3. **Save Frequently**: Save after each image
4. **Track Progress**: Use `annotation_stats.py` regularly
5. **Visualize**: Check quality with `visualize_annotations.py`

### For Consistent Dataset

1. **Use Class List**: Reference `scannet_instance_question.json`
2. **Lowercase Names**: Always use lowercase for categories
3. **Specific Terms**: "coffee table" not "table coffee"
4. **Check Coverage**: Compare with expected classes
5. **Document Decisions**: Note any naming conventions

---

## 🔍 Technical Details

### SAM2 Integration

- **Model**: SAM2.1 Hiera Large
- **Checkpoint**: `sam2.1_hiera_large.pt` (856.5 MB)
- **Mode**: Image Predictor (not video)
- **Input**: Positive/negative clicks
- **Output**: Binary mask + confidence score

### Performance

- **First Prediction**: 5-10 seconds (model loading)
- **Subsequent Predictions**: 1-2 seconds per click
- **GPU Memory**: ~4GB VRAM
- **CPU Fallback**: Supported but slower

### Data Format

- **Compatible with**: LERF-OVS label format
- **Polygon Format**: List of [x, y] coordinates
- **Mask Format**: JPEG images with black background
- **Metadata**: JSON with full annotation details

---

## 🐛 Troubleshooting Guide

### Issue: SAM2 Not Loading

**Symptoms**: Error on startup about SAM2 imports

**Solutions**:
```bash
# Check SAM2 installation
ls -la /root/Segment3D/2dgaussian-lang/submodules/sam2/sam2/

# Verify checkpoint
ls -lh /root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt

# Test imports
python3 -c "import sys; sys.path.insert(0, '/root/Segment3D/2dgaussian-lang/submodules/sam2'); from sam2.build_sam import build_sam2; print('OK')"
```

### Issue: Slow Predictions

**Symptoms**: Each click takes 10+ seconds

**Solutions**:
```bash
# Check CUDA
python3 -c "import torch; print(f'CUDA: {torch.cuda.is_available()}, Devices: {torch.cuda.device_count()}')"

# Check GPU memory
nvidia-smi

# Reduce model size (edit scannet_annotator.py)
# Change to: sam2.1_hiera_small.pt
```

### Issue: Images Not Loading

**Symptoms**: Blank canvas or error loading images

**Solutions**:
```bash
# Verify ScanNet data
ls -la /root/Segment3D/2dgaussian-lang/data/scannet/scene0000_00/color/ | head

# Check permissions
chmod -R 755 /root/Segment3D/2dgaussian-lang/data/scannet/

# Check Flask logs in terminal
```

### Issue: Can't Save Annotations

**Symptoms**: Save button doesn't work or errors

**Solutions**:
```bash
# Create output directory
mkdir -p /root/Segment3D/2dgaussian-lang/data/scannet_labels

# Fix permissions
chmod -R 755 /root/Segment3D/2dgaussian-lang/data/scannet_labels

# Check disk space
df -h /root
```

### Issue: Port Already in Use

**Symptoms**: "Address already in use" error

**Solutions**:
```bash
# Find and kill existing process
lsof -ti:5000 | xargs kill -9

# Or use different port (edit scannet_annotator.py line ~380)
# Change: app.run(host='0.0.0.0', port=5001, debug=True)
```

---

## 📚 File Reference

### Created Files

| File | Purpose | Usage |
|------|---------|-------|
| `scannet_annotator.py` | Main application | `python3 scannet_annotator.py` |
| `templates/annotator.html` | Web interface | Auto-loaded by Flask |
| `start_annotator.sh` | Startup script | `./start_annotator.sh` |
| `test_annotator_setup.py` | Setup verification | `python3 test_annotator_setup.py` |
| `visualize_annotations.py` | Visualization tool | `python3 visualize_annotations.py --help` |
| `annotation_stats.py` | Statistics tool | `python3 annotation_stats.py --help` |
| `requirements_annotator.txt` | Dependencies | `pip install -r requirements_annotator.txt` |
| `QUICK_START_ANNOTATOR.md` | Quick guide | Read for quick start |
| `README_ANNOTATOR.md` | Full documentation | Read for details |
| `SCANNET_ANNOTATOR_SUMMARY.md` | This file | Overview |

### Data Directories

| Directory | Contents |
|-----------|----------|
| `/root/Segment3D/2dgaussian-lang/data/scannet/` | Input: ScanNet scenes |
| `/root/Segment3D/2dgaussian-lang/data/scannet_labels/` | Output: Annotations |
| `/root/Segment3D/2dgaussian-lang/checkpoints/` | SAM2 model weights |
| `/root/Segment3D/2dgaussian-lang/submodules/sam2/` | SAM2 source code |

---

## 🎓 Learning Resources

### SAM2 (Segment Anything 2)
- Paper: https://ai.meta.com/research/publications/sam-2-segment-anything-in-images-and-videos/
- GitHub: https://github.com/facebookresearch/segment-anything-2
- Demo: https://sam2.metademolab.com/

### ScanNet Dataset
- Website: http://www.scan-net.org/
- Paper: https://arxiv.org/abs/1702.04405
- GitHub: https://github.com/ScanNet/ScanNet

### Flask Web Framework
- Docs: https://flask.palletsprojects.com/
- Quickstart: https://flask.palletsprojects.com/quickstart/

---

## 💡 Tips for Large-Scale Annotation

### Planning
1. **Estimate Time**: ~2-5 minutes per image (depending on object count)
2. **Set Goals**: Annotate N images per session
3. **Track Progress**: Use `annotation_stats.py` daily
4. **Backup Data**: Regularly backup `scannet_labels/` directory

### Quality Control
1. **Regular Checks**: Visualize every 10th image
2. **Consistency**: Review category names weekly
3. **Coverage**: Compare with expected classes
4. **Peer Review**: Have others check samples

### Team Annotation
1. **Assign Scenes**: Different annotators for different scenes
2. **Style Guide**: Document naming conventions
3. **Regular Meetings**: Discuss edge cases
4. **Merge Carefully**: Combine annotation folders

---

## 📝 Example Commands Cheatsheet

```bash
# Setup & Testing
python3 test_annotator_setup.py

# Start Annotation
./start_annotator.sh

# Check Progress
python3 annotation_stats.py --all

# Visualize Scene
python3 visualize_annotations.py --scene scene0000_00 --output ./vis

# Compare Coverage
python3 annotation_stats.py --scene scene0000_00 --compare

# Export Report
python3 annotation_stats.py --all --export report.csv

# Count Annotations
find /root/Segment3D/2dgaussian-lang/data/scannet_labels -name "*.json" | wc -l

# Backup Annotations
tar -czf annotations_backup_$(date +%Y%m%d).tar.gz \
    /root/Segment3D/2dgaussian-lang/data/scannet_labels/
```

---

## 🎉 You're All Set!

Your annotation tool is ready to use. Follow these steps:

1. ✅ **Verify**: Run `python3 test_annotator_setup.py`
2. ✅ **Start**: Run `./start_annotator.sh`
3. ✅ **Annotate**: Open http://localhost:5000 and start labeling
4. ✅ **Check**: Use helper tools to verify quality
5. ✅ **Iterate**: Continue until dataset is complete

**Happy Annotating! 🚀**

---

## 📧 Support

For issues or questions:
1. Check this documentation
2. Review `README_ANNOTATOR.md`
3. Run `test_annotator_setup.py` for diagnostics
4. Check Flask logs in terminal

---

**Version**: 1.0  
**Created**: 2026-01-28  
**Project**: Segment3D - ScanNet 2D Annotation Tool

