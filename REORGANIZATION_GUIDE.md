# Repository Reorganization Guide

This guide helps you reorganize your current files into the professional structure.

## 📋 File Migration Checklist

### Step 1: Move Python Scripts to Project Folders

```powershell
# OpenCV Basics
Move-Item draw_on_image.py projects\01_opencv_basics\
Move-Item test_camera.py projects\01_opencv_basics\

# Shape Detection  
Move-Item contours_basic.py projects\02_shape_detection\
Move-Item detect_rectangles.py projects\02_shape_detection\

# Face Detection
Move-Item face_detect.py projects\03_face_detection\

# Hand Tracking
Move-Item hand_tracking.py projects\04_hand_tracking\

# YOLO Block Counter
Move-Item train_blocks.py projects\05_yolo_block_counter\
Move-Item TEST_YOLO.py projects\05_yolo_block_counter\
Move-Item real_block_test.py projects\05_yolo_block_counter\
Move-Item block_data.yaml projects\05_yolo_block_counter\

# Color Tracking
Move-Item color_tracker.py projects\06_color_tracking\
```

### Step 2: Organize Documentation

```powershell
# Move docs to docs folder
Move-Item LEARNING_ROADMAP.md docs\
Move-Item CHEAT_SHEET.md docs\
Move-Item QUICK_START.md docs\
Move-Item SUMMARY.md docs\
```

### Step 3: Keep Root Clean

Files to keep in root:
- `README.md` (rename README_NEW.md to README.md)
- `requirements.txt`
- `.gitignore`
- `PORTFOLIO.md`
- `launcher.py` (optional convenience script)

### Step 4: Dataset Organization

Already organized:
- `block_dataset/` stays in root (or move to `datasets/block_dataset/`)
- `runs/` stays for YOLO training outputs

## 🔄 Migration Commands (All at Once)

Run these PowerShell commands from the workspace root:

```powershell
# Create README from new template
Remove-Item README.md -ErrorAction SilentlyContinue
Rename-Item README_NEW.md README.md

# Move OpenCV basics
Move-Item draw_on_image.py projects\01_opencv_basics\ -ErrorAction SilentlyContinue
Move-Item test_camera.py projects\01_opencv_basics\ -ErrorAction SilentlyContinue

# Move shape detection
Move-Item contours_basic.py projects\02_shape_detection\ -ErrorAction SilentlyContinue
Move-Item detect_rectangles.py projects\02_shape_detection\ -ErrorAction SilentlyContinue

# Move face detection
Move-Item face_detect.py projects\03_face_detection\ -ErrorAction SilentlyContinue

# Move hand tracking
Move-Item hand_tracking.py projects\04_hand_tracking\ -ErrorAction SilentlyContinue

# Move YOLO project
Move-Item train_blocks.py projects\05_yolo_block_counter\ -ErrorAction SilentlyContinue
Move-Item TEST_YOLO.py projects\05_yolo_block_counter\ -ErrorAction SilentlyContinue
Move-Item real_block_test.py projects\05_yolo_block_counter\ -ErrorAction SilentlyContinue
Move-Item block_data.yaml projects\05_yolo_block_counter\ -ErrorAction SilentlyContinue

# Move color tracker
Move-Item color_tracker.py projects\06_color_tracking\ -ErrorAction SilentlyContinue

# Move documentation
Move-Item LEARNING_ROADMAP.md docs\ -ErrorAction SilentlyContinue
Move-Item CHEAT_SHEET.md docs\ -ErrorAction SilentlyContinue
Move-Item QUICK_START.md docs\ -ErrorAction SilentlyContinue
Move-Item SUMMARY.md docs\ -ErrorAction SilentlyContinue

Write-Host "✅ Reorganization complete!" -ForegroundColor Green
```

## 📁 Final Structure

```
cv_learning/day_1/
│
├── README.md                        # Main portfolio README
├── PORTFOLIO.md                     # Grad school highlights
├── requirements.txt                 # Dependencies
├── .gitignore                       # Git ignore rules
├── launcher.py                      # Optional: project launcher
│
├── projects/
│   ├── 01_opencv_basics/
│   │   ├── README.md
│   │   ├── draw_on_image.py
│   │   └── test_camera.py
│   │
│   ├── 02_shape_detection/
│   │   ├── README.md
│   │   ├── contours_basic.py
│   │   └── detect_rectangles.py
│   │
│   ├── 03_face_detection/
│   │   ├── README.md
│   │   └── face_detect.py
│   │
│   ├── 04_hand_tracking/
│   │   ├── README.md
│   │   └── hand_tracking.py
│   │
│   ├── 05_yolo_block_counter/
│   │   ├── README.md               # Detailed project doc
│   │   ├── train_blocks.py
│   │   ├── TEST_YOLO.py
│   │   ├── real_block_test.py
│   │   └── block_data.yaml
│   │
│   └── 06_color_tracking/
│       ├── README.md
│       └── color_tracker.py
│
├── docs/
│   ├── LEARNING_ROADMAP.md
│   ├── CHEAT_SHEET.md
│   ├── QUICK_START.md
│   └── SUMMARY.md
│
├── block_dataset/
│   ├── images/
│   └── labels/
│
├── runs/
│   └── detect/
│       └── train*/
│
├── outputs/                         # For demo images/videos
│   └── (generated outputs here)
│
└── yolov8n.pt                      # Pre-trained model
```

## ✅ Post-Migration Checklist

- [ ] All Python files moved to project folders
- [ ] Docs moved to `docs/` folder
- [ ] README.md is the new portfolio version
- [ ] Test one script from each project folder (update import paths if needed)
- [ ] Commit changes to Git
- [ ] Add sample outputs to `outputs/` folder
- [ ] Update launcher.py paths if used

## 🔧 Update Import Paths (if needed)

If you have cross-references between files, update them:

**Before:**
```python
from train_blocks import some_function
```

**After:**
```python
import sys
sys.path.append('..')
from projects.yolo_block_counter.train_blocks import some_function
```

Or run scripts from root:
```powershell
python -m projects.05_yolo_block_counter.TEST_YOLO
```

## 📝 Notes

- Keep `yolov8n.pt` in root or move to `models/` folder
- `runs/` folder contains training outputs - keep organized by experiment
- Add demo images/videos to `outputs/` for README showcase
- Consider using Git LFS for large model files (>100MB)

---

*Run the migration commands when ready, or do it manually if you prefer control.*
