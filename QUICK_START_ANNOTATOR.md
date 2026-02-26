# Quick Start Guide - ScanNet 2D Annotator

## 🚀 Launch the Tool

```bash
cd /root/Segment3D
./start_annotator.sh
```

Or manually:
```bash
conda activate /root/envs/2dgs-lang
python3 scannet_annotator.py
```

Then open: **http://localhost:5000**

---

## 📋 Annotation Workflow

### 1️⃣ Select Scene
- Choose a scene from the dropdown (e.g., `scene0000_00`)
- Images will load in the grid

### 2️⃣ Load Image
- Click on any image thumbnail to load it
- The image appears in the main canvas

### 3️⃣ Segment Object
1. Make sure **Positive** mode is active (green button)
2. Click on the object you want to segment
3. SAM2 will generate a mask automatically
4. Add more positive clicks to include missing parts
5. Switch to **Negative** mode if needed to exclude areas

### 4️⃣ Label Object
1. Enter the object name in "Object category name" field
   - Example: `chair`, `table`, `monitor`, etc.
2. Click **"Confirm & Add Object"** button
3. Object is added to the "Saved Objects" list

### 5️⃣ Add More Objects (Optional)
- Repeat steps 3-4 for each object in the image
- You can annotate multiple objects in one image

### 6️⃣ Save Annotation
- Click **"Save Annotation"** button
- Files are saved to: `/root/Segment3D/2dgaussian-lang/data/scannet_labels/`

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| **P** | Switch to Positive click mode |
| **N** | Switch to Negative click mode |
| **C** | Clear all clicks |
| **Ctrl+Enter** | Confirm and add object |
| **Ctrl+S** | Save annotation |

---

## 💡 Tips & Best Practices

### For Best Segmentation Quality:
1. **Start with center click**: Click in the middle of the object first
2. **Add boundary clicks**: If parts are missing, click on those areas
3. **Use negative clicks**: Remove wrongly included areas
4. **Be patient**: Let SAM2 process each click (takes ~1-2 seconds)

### For Consistent Labels:
- Use lowercase for category names
- Be consistent with naming (e.g., always use "coffee table" not "table coffee")
- Reference the scene's class list from `scannet_instance_question.json`

### For Efficient Workflow:
- Annotate similar objects together (all chairs, then all tables)
- Save frequently (especially after completing each image)
- Use keyboard shortcuts to speed up annotation

---

## 📁 Output Structure

After saving, files are organized as:

```
scannet_labels/
└── scene0000_00/
    ├── 0.json                    # Annotation metadata
    ├── 100.json
    └── gt/
        ├── 0/                     # Masks for image 0
        │   ├── chair.jpg
        │   ├── table.jpg
        │   └── monitor.jpg
        └── 100/                   # Masks for image 100
            ├── desk.jpg
            └── bed.jpg
```

### JSON Format:
```json
{
    "info": {
        "name": "0.jpg",
        "width": 1280,
        "height": 720
    },
    "objects": [
        {
            "category": "chair",
            "group": 0,
            "segmentation": [[x1,y1], [x2,y2], ...]
        }
    ]
}
```

---

## 🔧 Troubleshooting

### SAM2 is slow
- **Normal**: First prediction takes 5-10 seconds (model loading)
- **Subsequent**: Each click takes 1-2 seconds
- **Solution**: Ensure CUDA is available (check with test script)

### Mask not appearing
- **Check**: At least one positive click is required
- **Refresh**: Click "Clear Clicks" and try again
- **Wait**: Give SAM2 time to process

### Can't save annotation
- **Check**: At least one object must be added
- **Verify**: Output directory permissions
- **Error message**: Look at the status bar at bottom of sidebar

### Image not loading
- **Check**: ScanNet data exists at correct path
- **Verify**: `color/` directory contains `.jpg` files
- **Console**: Check browser console (F12) for errors

---

## 🎯 Example Session

1. **Start**: `./start_annotator.sh`
2. **Select**: `scene0000_00` from dropdown
3. **Load**: Click on `0.jpg`
4. **Segment**: Click center of a chair (positive mode)
5. **Refine**: Add more clicks if needed
6. **Label**: Type "chair" → Click "Confirm & Add Object"
7. **Repeat**: Segment another object (table, etc.)
8. **Save**: Click "Save Annotation" → Success!
9. **Continue**: Click next image and repeat

---

## 📊 Progress Tracking

Keep track of your annotation progress:

```bash
# Count annotated images
ls -1 /root/Segment3D/2dgaussian-lang/data/scannet_labels/scene0000_00/*.json | wc -l

# Count objects in a scene
grep -r '"category":' /root/Segment3D/2dgaussian-lang/data/scannet_labels/scene0000_00/*.json | wc -l

# View annotation for specific image
cat /root/Segment3D/2dgaussian-lang/data/scannet_labels/scene0000_00/0.json
```

---

## 🆘 Need Help?

1. **Test Setup**: Run `python3 test_annotator_setup.py`
2. **Check Logs**: Look at terminal where `scannet_annotator.py` is running
3. **Browser Console**: Press F12 and check Console tab for JavaScript errors
4. **Flask Debug**: Errors appear in the terminal running the server

---

## 📚 Additional Resources

- **Full README**: See `README_ANNOTATOR.md`
- **SAM2 Paper**: [Segment Anything 2](https://ai.meta.com/sam2/)
- **ScanNet Dataset**: [ScanNet Homepage](http://www.scan-net.org/)

---

**Happy Annotating! 🎉**

