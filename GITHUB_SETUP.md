# GitHub Setup Guide

## Project Name Suggestions

Choose one:
- `ui-component-detector` ✅ (Recommended - clear & descriptive)
- `screenshot-analyzer`
- `ui-element-recognition`
- `component-detection-ai`

## Steps to Push to GitHub

### 1. Create Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `ui-component-detector`
3. Description: "AI system to detect UI components from screenshots"
4. Choose: Public or Private
5. Click "Create repository"

### 2. Initialize Git Locally

```bash
cd d:\AI\ui-detector
git init
git add .
git commit -m "Initial commit: UI component detection system"
```

### 3. Add Remote & Push

```bash
git remote add origin https://github.com/YOUR_USERNAME/ui-component-detector.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## What Gets Pushed

✅ **Included:**
- `main.py` - Backend API
- `index.html` - Frontend UI
- `pyproject.toml` - Dependencies
- `README.md` - Documentation
- `CHECKLIST.md` - Requirements verification
- `samples/` - Test images & outputs
- `.gitignore` - Exclude sensitive files

❌ **Excluded (by .gitignore):**
- `.venv/` - Virtual environment
- `.env` - API keys
- `__pycache__/` - Python cache
- `.pyc` files

## After Pushing

1. Verify on GitHub: https://github.com/YOUR_USERNAME/ui-component-detector
2. Add topics: `python`, `fastapi`, `ui-detection`, `computer-vision`
3. Add description in repo settings
4. Optional: Enable GitHub Pages for README

## Project Structure on GitHub

```
ui-component-detector/
├── main.py
├── index.html
├── pyproject.toml
├── README.md
├── CHECKLIST.md
├── GITHUB_SETUP.md
├── .gitignore
├── generate_samples.py
├── generate_test_image.py
└── samples/
    ├── input-1.png
    ├── input-2.png
    ├── input-3.png
    ├── output-1.json
    ├── output-2.json
    └── output-3.json
```

## Recommended Repository Name

**`ui-component-detector`** - Best choice because:
- Clear & descriptive
- SEO friendly
- Easy to remember
- Professional
