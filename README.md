# 🎯 ScanNet 2D Annotation Tool

**Web-based interactive annotation tool for ScanNet dataset using SAM2**

---

## 📍 Quick Navigation

| Document | Purpose |
|----------|---------|
| **[00_START_HERE.md](00_START_HERE.md)** | 👈 **Start here!** Complete introduction |
| [QUICK_START_ANNOTATOR.md](QUICK_START_ANNOTATOR.md) | Quick start guide & workflow |
| [README_ANNOTATOR.md](README_ANNOTATOR.md) | Full documentation & setup |
| [SCANNET_ANNOTATOR_SUMMARY.md](SCANNET_ANNOTATOR_SUMMARY.md) | Complete reference guide |
| [INDEX_ANNOTATOR.txt](INDEX_ANNOTATOR.txt) | File index & commands |

---

## 🚀 Quick Start (30 seconds)

```bash
# 1. Navigate to tool directory
cd /root/Segment3D/scannet_annotator_tool

# 2. Activate environment
conda activate /root/envs/2dgs-lang

# 3. Test setup (optional but recommended)
python3 test_annotator_setup.py

# 4. Start the tool
./start_annotator.sh

# 5. Open browser
# Navigate to: http://localhost:5000
```

---

## 📦 What's Inside

### Core Files
- **scannet_annotator.py** - Main Flask web application
- **templates/annotator.html** - Web interface
- **requirements_annotator.txt** - Python dependencies

### Scripts
- **start_annotator.sh** - Quick start launcher
- **test_annotator_setup.py** - Setup verification tool
- **visualize_annotations.py** - Annotation visualizer
- **annotation_stats.py** - Statistics generator

### Documentation
- **00_START_HERE.md** - Complete introduction (start here!)
- **QUICK_START_ANNOTATOR.md** - Quick start guide
- **README_ANNOTATOR.md** - Full documentation
- **SCANNET_ANNOTATOR_SUMMARY.md** - Complete reference
- **INDEX_ANNOTATOR.txt** - File index

---

## ✨ Key Features

✅ **Interactive Segmentation** - Point-and-click with SAM2  
✅ **Web Interface** - Modern, responsive design  
✅ **Multi-Object Support** - Annotate multiple objects per image  
✅ **Auto-Save** - Compatible with LERF-OVS format  
✅ **Keyboard Shortcuts** - Fast workflow (P/N/C/Ctrl+Enter/Ctrl+S)  
✅ **Resume Work** - Load existing annotations  
✅ **Visualization Tools** - Preview your annotations  
✅ **Statistics** - Track progress and coverage  

---

## 📊 Data Paths

### Input (ScanNet Data)
```
/root/Segment3D/2dgaussian-lang/data/scannet/
└── scene0000_00/
    └── color/
        ├── 0.jpg
        ├── 20.jpg
        └── ...
```

### Output (Annotations)
```
/root/Segment3D/2dgaussian-lang/data/scannet_labels/
└── scene0000_00/
    ├── 0.json
    └── gt/
        └── 0/
            ├── chair.jpg
            ├── table.jpg
            └── ...
```

### Model
```
/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt
/root/Segment3D/2dgaussian-lang/submodules/sam2/
```

---

## 🎯 Typical Workflow

1. **Start** → Run `./start_annotator.sh`
2. **Open** → Visit http://localhost:5000
3. **Select** → Choose scene from dropdown
4. **Load** → Click image thumbnail
5. **Click** → Mark object with positive clicks
6. **Refine** → Add more clicks if needed
7. **Label** → Enter category name
8. **Add** → Confirm and add object
9. **Repeat** → Annotate more objects
10. **Save** → Save all annotations

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `P` | Switch to Positive click mode |
| `N` | Switch to Negative click mode |
| `C` | Clear all clicks |
| `Ctrl+Enter` | Confirm and add object |
| `Ctrl+S` | Save annotation |

---

## 🔧 Helper Commands

```bash
# View statistics
python3 annotation_stats.py --all

# Visualize annotations
python3 visualize_annotations.py --scene scene0000_00 --output ./visualizations

# Check progress
python3 annotation_stats.py --scene scene0000_00 --compare

# Export report
python3 annotation_stats.py --all --export report.csv
```

---

## 📈 Requirements

- **Python**: 3.10+
- **CUDA**: Recommended (CPU fallback available)
- **RAM**: 8GB+
- **GPU VRAM**: 4GB+
- **Disk**: 1GB for model + space for annotations

---

## 🐛 Troubleshooting

### Quick Diagnostics
```bash
python3 test_annotator_setup.py
```

### Common Issues

**SAM2 not loading**
```bash
# Check SAM2 installation
ls -la /root/Segment3D/2dgaussian-lang/submodules/sam2/sam2/
```

**Port in use**
```bash
# Kill existing process
lsof -ti:5000 | xargs kill -9
```

**Slow predictions**
```bash
# Check CUDA
python3 -c "import torch; print(torch.cuda.is_available())"
```

---

## 📚 Documentation Hierarchy

```
START HERE
    ↓
00_START_HERE.md (Complete intro, 2-min tutorial)
    ↓
QUICK_START_ANNOTATOR.md (Quick reference, tips)
    ↓
README_ANNOTATOR.md (Full documentation)
    ↓
SCANNET_ANNOTATOR_SUMMARY.md (Complete reference)
    ↓
INDEX_ANNOTATOR.txt (File index, commands)
```

**Recommendation**: Start with `00_START_HERE.md`

---

## 💡 Pro Tips

1. **Use keyboard shortcuts** for faster workflow
2. **Save frequently** to avoid losing work
3. **Start with center click** for best results
4. **Check visualizations** regularly for quality
5. **Track progress** with stats tool

---

## 🎓 Technology Stack

- **Frontend**: HTML5 Canvas + Vanilla JavaScript
- **Backend**: Flask (Python web framework)
- **AI Model**: SAM2.1 Hiera Large
- **Data Format**: JSON + JPEG masks (LERF-OVS compatible)

---

## 📝 Version Info

- **Version**: 1.0
- **Created**: 2026-01-28
- **Status**: Production Ready ✅
- **License**: Part of Segment3D project

---

## 🎉 Ready to Start!

Everything is organized and ready to use:

1. **Read** `00_START_HERE.md` for introduction
2. **Run** `./start_annotator.sh` to launch
3. **Annotate** at http://localhost:5000
4. **Enjoy** the smooth annotation experience!

**Happy Annotating! 🚀**

---

*For detailed information, see [00_START_HERE.md](00_START_HERE.md)*

