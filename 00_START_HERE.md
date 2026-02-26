# 🎯 ScanNet 2D Annotation Tool - START HERE

## ✅ What Was Created

A complete web-based annotation tool for labeling 2D segmentation masks on ScanNet data using SAM2.

```
┌─────────────────────────────────────────────────────────────┐
│                    WEB ANNOTATION TOOL                       │
│                                                              │
│  ┌──────────────┐                  ┌──────────────────────┐ │
│  │   Sidebar    │                  │   Main Canvas        │ │
│  │              │                  │                      │ │
│  │ • Scenes     │                  │  ┌────────────────┐ │ │
│  │ • Images     │                  │  │                │ │ │
│  │ • Click Mode │                  │  │  Image with    │ │ │
│  │ • Clicks     │                  │  │  SAM2 Masks    │ │ │
│  │ • Objects    │                  │  │                │ │ │
│  │ • Save       │                  │  └────────────────┘ │ │
│  └──────────────┘                  └──────────────────────┘ │
│                                                              │
│        Flask Backend + SAM2 Image Predictor                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Files Created (11 files)

### Core Application (3 files)
```
✓ scannet_annotator.py (11K)       - Flask app with SAM2 integration
✓ templates/annotator.html (23K)   - Web interface (HTML/CSS/JS)
✓ requirements_annotator.txt (80B) - Python dependencies
```

### Startup & Testing (2 files)
```
✓ start_annotator.sh (1.6K)        - Quick start script
✓ test_annotator_setup.py (5.0K)   - Setup verification
```

### Helper Tools (2 files)
```
✓ visualize_annotations.py (7.6K)  - View saved annotations
✓ annotation_stats.py (8.0K)       - Generate statistics
```

### Documentation (4 files)
```
✓ 00_START_HERE.md                 - This file (start here!)
✓ QUICK_START_ANNOTATOR.md (5.2K)  - Quick guide
✓ README_ANNOTATOR.md (3.6K)       - Full documentation
✓ SCANNET_ANNOTATOR_SUMMARY.md (13K) - Complete reference
✓ INDEX_ANNOTATOR.txt (6.4K)       - File index
```

---

## 🚀 Get Started in 30 Seconds

### 1️⃣ Test (verify everything works)
```bash
cd /root/Segment3D
conda activate /root/envs/2dgs-lang
python3 test_annotator_setup.py
```

### 2️⃣ Start (launch the web server)
```bash
./start_annotator.sh
```

### 3️⃣ Open (in your browser)
```
http://localhost:5000
```

That's it! You're ready to annotate. 🎉

---

## 🎓 Quick Tutorial (2 minutes)

### Step-by-Step First Annotation

1. **Select a Scene**
   - Open http://localhost:5000
   - Choose `scene0000_00` from dropdown
   - Images appear in grid

2. **Load an Image**
   - Click on `0.jpg` thumbnail
   - Image loads in main canvas

3. **Segment an Object**
   - Make sure "✓ Positive" is active (green)
   - Click center of a chair
   - SAM2 creates a mask automatically
   - Add more clicks if needed

4. **Label the Object**
   - Type "chair" in "Object category name"
   - Click "Confirm & Add Object"
   - Object saved!

5. **Save to Disk**
   - Click "Save Annotation" button
   - Done! ✅

**Result**: Annotation saved to `/root/Segment3D/2dgaussian-lang/data/scannet_labels/scene0000_00/0.json`

---

## 🎯 Key Features

### ✨ Interactive Segmentation
- **Positive Clicks**: Mark what you want (green circles)
- **Negative Clicks**: Mark what you don't want (red circles)
- **SAM2 Magic**: Automatic mask generation
- **Real-time Preview**: See mask as semi-transparent overlay

### 🎨 Professional Interface
- **Modern Design**: Dark theme, clean layout
- **Responsive**: Works on any screen size
- **Keyboard Shortcuts**: Fast workflow (P/N/C/Ctrl+Enter/Ctrl+S)
- **Status Feedback**: Clear messages and loading indicators

### 💾 Smart Saving
- **Auto-format**: Saves in LERF-OVS compatible format
- **Multiple Objects**: Annotate many objects per image
- **Resume Work**: Load existing annotations
- **Backup Friendly**: JSON + mask images

### 📊 Helper Tools
- **Visualize**: See your annotations with colored overlays
- **Statistics**: Track progress and coverage
- **Compare**: Check against expected classes
- **Export**: Generate CSV reports

---

## 📚 Documentation Guide

**Just starting?** → Read `QUICK_START_ANNOTATOR.md`

**Need details?** → Read `README_ANNOTATOR.md`

**Want reference?** → Read `SCANNET_ANNOTATOR_SUMMARY.md`

**Looking for files?** → Read `INDEX_ANNOTATOR.txt`

**Already know?** → Just run `./start_annotator.sh`

---

## 🔧 Technology Stack

```
Frontend:  HTML5 Canvas + Vanilla JavaScript
Backend:   Flask (Python web framework)
AI Model:  SAM2.1 Hiera Large (856MB)
Data:      ScanNet RGB-D dataset
Format:    JSON metadata + JPEG masks
```

---

## 📊 What You Get

### Input
```
ScanNet scenes with RGB images
/root/Segment3D/2dgaussian-lang/data/scannet/
└── scene0000_00/color/*.jpg
```

### Output
```
Annotated segmentation masks
/root/Segment3D/2dgaussian-lang/data/scannet_labels/
└── scene0000_00/
    ├── 0.json                      # Metadata
    └── gt/0/                       # Masks
        ├── chair.jpg
        ├── table.jpg
        └── desk.jpg
```

---

## 💡 Pro Tips

### 🚀 Speed Tips
1. Use keyboard shortcuts (P/N/C/Ctrl+Enter)
2. Start with one click, add more only if needed
3. Annotate similar objects together
4. Save after each image

### ✨ Quality Tips
1. Click in the center of objects first
2. Check edges carefully
3. Use negative clicks for exclusion
4. Consistent naming (lowercase, specific)

### 📈 Productivity Tips
1. Set daily goals (e.g., 10 images)
2. Track progress with `annotation_stats.py`
3. Visualize regularly with `visualize_annotations.py`
4. Backup weekly

---

## 🎯 Example Workflow

```
Morning Session:
  9:00 AM  - Start server: ./start_annotator.sh
  9:05 AM  - Annotate scene0000_00 (15 images)
  10:30 AM - Check progress: python3 annotation_stats.py --scene scene0000_00
  10:35 AM - Visualize: python3 visualize_annotations.py --scene scene0000_00 --output ./vis
  10:40 AM - Backup: tar -czf backup.tar.gz scannet_labels/
  
Afternoon Session:
  2:00 PM  - Continue with scene0062_00
  4:00 PM  - Generate report: python3 annotation_stats.py --all --export report.csv
  
Result: 30 images annotated, 85 objects labeled! 🎉
```

---

## ❓ Common Questions

**Q: How long does it take per image?**
A: 2-5 minutes depending on number of objects (1-5 objects typical)

**Q: Can I pause and resume?**
A: Yes! Close browser, restart later. Existing annotations auto-load.

**Q: What if I make a mistake?**
A: Remove clicks individually, or click "Clear Clicks" and start over.

**Q: Can multiple people annotate?**
A: Yes, but assign different scenes to avoid conflicts.

**Q: How do I know what to label?**
A: Check `scannet_instance_question.json` for each scene's expected classes.

**Q: Do I need a GPU?**
A: Highly recommended. CPU works but is much slower.

---

## 🐛 Troubleshooting

### Problem: "SAM2 not found"
```bash
python3 test_annotator_setup.py  # This will diagnose the issue
```

### Problem: "Slow predictions"
```bash
# Check CUDA
python3 -c "import torch; print(torch.cuda.is_available())"
```

### Problem: "Port 5000 in use"
```bash
# Kill existing process
lsof -ti:5000 | xargs kill -9
```

### Problem: "Can't save annotations"
```bash
# Create directory
mkdir -p /root/Segment3D/2dgaussian-lang/data/scannet_labels
chmod -R 755 /root/Segment3D/2dgaussian-lang/data/scannet_labels
```

---

## 🎉 Ready to Start!

Everything is set up and ready to use. Follow these steps:

1. ✅ **Read this file** (you just did!)
2. ✅ **Run test**: `python3 test_annotator_setup.py`
3. ✅ **Start server**: `./start_annotator.sh`
4. ✅ **Open browser**: http://localhost:5000
5. ✅ **Start annotating**: Select scene → Load image → Click → Label → Save

---

## 📞 Need Help?

1. **Check documentation**: Read `QUICK_START_ANNOTATOR.md`
2. **Run diagnostics**: `python3 test_annotator_setup.py`
3. **Check logs**: Look at terminal running Flask server
4. **Browser console**: Press F12 to see JavaScript errors

---

## 🎊 Have Fun Annotating!

You now have a professional-grade annotation tool at your fingertips.

**Remember**: Quality over speed. Take your time to create accurate annotations.

**Good luck with your ScanNet annotation project! 🚀**

---

*Tool created: 2026-01-28*  
*Version: 1.0*  
*Ready for production use ✅*

