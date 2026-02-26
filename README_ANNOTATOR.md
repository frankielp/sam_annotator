# ScanNet 2D Segmentation Annotation Tool

A web-based annotation tool for labeling 2D segmentation masks on ScanNet data using SAM2 (Segment Anything Model 2) image predictor.

## Features

- **Interactive Segmentation**: Use positive and negative clicks to segment objects with SAM2
- **Scene Selection**: Browse and select from available ScanNet scenes
- **Image Navigation**: Easy navigation through scene images
- **Multi-Object Annotation**: Label multiple objects in a single image
- **Auto-Save Format**: Automatically saves in the correct format with JSON metadata and mask images
- **Resume Work**: Load existing annotations and continue labeling

## Requirements

- Python 3.10+
- CUDA-enabled GPU (recommended)
- SAM2 installed (included in submodules)
- Flask and dependencies

## Installation

1. Install dependencies:
```bash
pip install -r requirements_annotator.txt
```

2. Ensure SAM2 checkpoint is available at:
```
/root/Segment3D/2dgaussian-lang/checkpoints/sam2.1_hiera_large.pt
```

## Usage

1. Start the annotation server:
```bash
python scannet_annotator.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. **Annotation Workflow**:
   - Select a scene from the dropdown
   - Click on an image to load it
   - Use **Positive Clicks** (green) to mark the object you want to segment
   - Use **Negative Clicks** (red) to exclude unwanted areas
   - SAM2 will automatically predict the mask
   - Enter the object category name
   - Click "Confirm & Add Object" to save the object
   - Repeat for multiple objects in the same image
   - Click "Save Annotation" to save all objects

## Keyboard Shortcuts

- **P**: Switch to Positive click mode
- **N**: Switch to Negative click mode
- **C**: Clear all clicks
- **Ctrl+Enter**: Confirm and add current object
- **Ctrl+S**: Save annotation

## Output Format

Annotations are saved to:
```
/root/Segment3D/2dgaussian-lang/data/scannet_labels/<scene_name>/
```

For each annotated image, the tool creates:
- `<image_name>.json`: Metadata with object categories and polygon coordinates
- `gt/<image_name>/<category>.jpg`: Individual masked images for each object

### JSON Format Example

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
            "segmentation": [[x1, y1], [x2, y2], ...]
        },
        {
            "category": "table",
            "group": 1,
            "segmentation": [[x1, y1], [x2, y2], ...]
        }
    ]
}
```

## Tips

1. **Start with one positive click** in the center of the object
2. **Add more positive clicks** to include missing parts
3. **Use negative clicks** to exclude incorrectly included areas
4. **Be specific with category names** for consistency
5. **Save frequently** to avoid losing work

## Architecture

- **Backend**: Flask server with SAM2 predictor
- **Frontend**: Vanilla JavaScript with Canvas API
- **SAM2**: Uses `SAM2ImagePredictor` for interactive segmentation
- **Data Format**: Compatible with LERF-OVS label format

## Troubleshooting

### SAM2 Not Loading
- Ensure the checkpoint path is correct
- Check CUDA is available: `python -c "import torch; print(torch.cuda.is_available())"`

### Images Not Displaying
- Verify ScanNet data is in `/root/Segment3D/2dgaussian-lang/data/scannet/`
- Check that `color/` directories contain `.jpg` images

### Port Already in Use
- Change the port in `scannet_annotator.py`:
  ```python
  app.run(host='0.0.0.0', port=5001, debug=True)
  ```

## License

This tool is part of the Segment3D project.

