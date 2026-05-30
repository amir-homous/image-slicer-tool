# 🎯 Image Slicer tool

A simple Python tool to slice sprite sheets or avatar grids into individual images.

Perfect for:
- Game asset pipelines
- Avatar systems
- UI sprite extraction
- Motion design workflows

---

## ✨ Features

- Slice any image into NxM grid
- Automatic edge correction (no missing pixels)
- Clean output naming system
- Works with any resolution
- Beginner-friendly CLI

---

## 📦 Installation

### 1. Clone repo
```bash
git clone https://github.com/amir-homous/image-slicer-tool.git
cd avatar-slicer-tool
2. Create virtual environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
🚀 Usage
```

Run the tool:

python slicer.py

Then input:

Image path: avatar.png
Rows: 4
Cols: 4
Output name: avatar

## 📁 Output

avatar_output/
    avatar-1.png
    avatar-2.png
    ...
    avatar-16.png

## 🧠 How it works

The tool divides image size into equal grid sections and crops each tile precisely using pixel-safe rounding to avoid distortion or missing edges.

## 🔥 Example Use Case

Upload sprite sheet (4x4 avatars)
Run tool
Get 16 clean avatars for UI system or game inventory

## 📜 License

MIT License — free to use and modify.

---

# 🚀 6. GitHub Push Commands

بعد از ساخت repo:

```bash
git init
git add .
git commit -m "Initial commit: avatar slicer tool"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/avatar-slicer-tool.git
git push -u origin main
```