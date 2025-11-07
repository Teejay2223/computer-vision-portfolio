# GitHub Repository Setup Guide

Step-by-step instructions to publish your portfolio to GitHub.

## 📝 Prerequisites

- Git installed (`git --version`)
- GitHub account created
- Files reorganized (see REORGANIZATION_GUIDE.md)

---

## 🚀 Quick Setup (5 Steps)

### Step 1: Initialize Local Git Repository

```powershell
# Navigate to your project root
cd "c:\Users\HP PRO\Desktop\cv_learning\day_1"

# Initialize Git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: CV & Robotics Portfolio

- 6 complete computer vision projects
- Custom YOLO model for block detection (95% accuracy)
- Hand tracking, face detection, color tracking
- Comprehensive documentation and learning materials
- Ready for graduate school applications"
```

### Step 2: Create GitHub Repository

1. Go to [github.com](https://github.com) and log in
2. Click **"New Repository"** (green button or + icon)
3. Fill in details:
   - **Name:** `computer-vision-portfolio` (or your choice)
   - **Description:** "Computer Vision & Robotics learning journey - Projects demonstrating CV fundamentals through advanced YOLO object detection for graduate school applications"
   - **Visibility:** Public (recommended for portfolio)
   - **DO NOT** initialize with README (you already have one)
4. Click **"Create Repository"**

### Step 3: Connect Local to GitHub

GitHub will show you commands. Use these (replace `YOUR_USERNAME`):

```powershell
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/computer-vision-portfolio.git

# Rename branch to main (if not already)
git branch -M main

# Push code
git push -u origin main
```

### Step 4: Verify Upload

- Refresh your GitHub repository page
- You should see all files and folders
- README.md will display automatically on the main page

### Step 5: Add Repository to Your CV/LinkedIn

**Use this link format:**
```
https://github.com/YOUR_USERNAME/computer-vision-portfolio
```

---

## 🎨 Make It Stand Out

### Add Screenshots/Demos

1. Run your projects and capture screenshots:

```powershell
# Example: Run YOLO detection and save output
cd projects\05_yolo_block_counter
python TEST_YOLO.py
# Press 's' to save screenshot (add this feature if needed)
```

2. Create `outputs/` folder:

```powershell
# Create demo folders
New-Item -ItemType Directory -Path "outputs\yolo_detections" -Force
New-Item -ItemType Directory -Path "outputs\hand_tracking" -Force
New-Item -ItemType Directory -Path "outputs\face_detection" -Force
```

3. Add images to Git:

```powershell
git add outputs/
git commit -m "Add project demo screenshots"
git push
```

4. Update README.md with image links:

```markdown
![YOLO Block Detection](outputs/yolo_detections/demo.jpg)
```

### Add GitHub Profile README

Create a profile README to showcase your portfolio (optional but impressive):

1. Create a new repository named **exactly** as your username (e.g., `YOUR_USERNAME/YOUR_USERNAME`)
2. Add README.md with links to this portfolio
3. Example content:

```markdown
# Hi, I'm [Your Name] 👋

🎓 Aspiring Computer Vision & Robotics Graduate Student  
🤖 Building intelligent vision systems for automation  
🔬 Currently working on: YOLO-based object detection and tracking

## 📌 Featured Project
🏆 [Computer Vision Portfolio](https://github.com/YOUR_USERNAME/computer-vision-portfolio)  
Custom YOLO model achieving 95% accuracy for automated block counting

## 🛠️ Tech Stack
`Python` `OpenCV` `PyTorch` `YOLOv8` `ROS` `Git`

📫 Reach me: your.email@example.com
```

---

## 📊 Repository Settings & Optimization

### Add Topics (for discoverability)

On your GitHub repo page:
1. Click **"⚙️ Settings"** → **"About"** (top right)
2. Add topics: `computer-vision`, `yolo`, `opencv`, `robotics`, `machine-learning`, `object-detection`, `python`, `portfolio`

### Enable GitHub Pages (Optional - for web demo)

If you want a website version:
1. Settings → Pages
2. Source: Deploy from `main` branch
3. Select `/docs` folder (you'd need to add `index.html`)

### Add License

```powershell
# Add MIT License
@"
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy...
"@ | Out-File -FilePath LICENSE -Encoding utf8

git add LICENSE
git commit -m "Add MIT License"
git push
```

---

## 🏆 Portfolio Enhancement Tips

### 1. Add Shields.io Badges

Already in README_NEW.md:
```markdown
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
```

### 2. Create a Project Demo Video

Record screen while running projects:
- Use Windows Game Bar (Win + G)
- Upload to YouTube (unlisted)
- Embed in README:

```markdown
[![Demo Video](https://img.youtube.com/vi/VIDEO_ID/0.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)
```

### 3. Add Metrics & Visualizations

Include training graphs from `runs/detect/train/`:
```powershell
# Copy training plots
Copy-Item "runs\detect\train\results.png" "outputs\training_metrics.png"
```

Add to README:
```markdown
### Training Results
![Training Metrics](outputs/training_metrics.png)
```

---

## 🔄 Regular Updates

After making changes locally:

```powershell
# Check status
git status

# Add specific files or all changes
git add .

# Commit with descriptive message
git commit -m "Add hand tracking demo video and results"

# Push to GitHub
git push
```

---

## 📧 Share Your Portfolio

### For Graduate Applications

**Email Template:**

```
Subject: Application Materials - [Your Name]

Dear Admissions Committee,

I am applying to the MS in Computer Vision and Robotics program. 
Please find my portfolio showcasing relevant projects:

🔗 GitHub Portfolio: https://github.com/YOUR_USERNAME/computer-vision-portfolio

Highlights:
- Custom YOLO model (95% accuracy, real-time detection)
- 6 complete CV projects with documentation
- Full ML pipeline experience (data → training → deployment)

Best regards,
[Your Name]
```

### For LinkedIn

**Add to "Projects" section:**
- **Title:** Computer Vision & Robotics Portfolio
- **URL:** https://github.com/YOUR_USERNAME/computer-vision-portfolio
- **Description:** Self-directed learning journey featuring custom YOLO object detection model, hand tracking, and real-time CV applications. Demonstrates ML pipeline proficiency for graduate research readiness.

---

## ✅ Pre-Push Checklist

Before making repository public:

- [ ] Remove any sensitive information (API keys, personal data)
- [ ] Test that scripts run in fresh clone
- [ ] All README links work
- [ ] Code is commented and clean
- [ ] requirements.txt is complete
- [ ] .gitignore excludes large files (>100MB)
- [ ] Contact information is updated in README & PORTFOLIO.md
- [ ] Screenshots/demos are clear and professional

---

## 🎯 Next Steps After GitHub Setup

1. **Pin Repository** on your GitHub profile (makes it visible on profile page)
2. **Star Similar Projects** to build network in CV/robotics community
3. **Write Blog Post** about your learning journey (Medium, Dev.to)
4. **Cross-post** to LinkedIn with project highlights
5. **Keep Learning** and push updates regularly

---

## 🆘 Troubleshooting

### Large Files Error

If you get "file too large" error:

```powershell
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.pt"
git lfs track "*.pth"

git add .gitattributes
git commit -m "Add Git LFS for model files"
```

### Authentication Issues

Use Personal Access Token instead of password:
1. GitHub → Settings → Developer Settings → Personal Access Tokens
2. Generate new token with `repo` scope
3. Use token as password when pushing

Or set up SSH keys (recommended):
```powershell
ssh-keygen -t ed25519 -C "your.email@example.com"
# Follow prompts
# Add public key to GitHub: Settings → SSH Keys
```

---

*Good luck with your graduate applications! 🎓*
