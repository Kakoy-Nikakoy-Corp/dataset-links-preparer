# Dataset Links Preparer for Label Studio Annotation

A lightweight utility to distribute image annotation tasks among team members for efficient collaboration in [Label Studio](https://labelstud.io/).

## 🎯 Purpose

This script:
1. Iterates through all images in your local `./dataset` directory
2. Generates public URLs by mapping local paths to your static file server (`https://barstatic.oops.wtf`)
3. Evenly distributes the generated URLs across predefined annotators (using their tags)
4. Outputs individual task lists (`<tag>.txt`) ready for import into Label Studio

## 🚀 Quick Start

### Prerequisites
- [uv](https://github.com/astral-sh/uv) package manager installed
- Python 3.10+

### Installation & Run
```bash
# Navigate to project folder
cd dataset-links-preparer

# Install dependencies (if any)
uv sync

# Run the splitter
uv run main.py
```

## ⚙️ Configuration

Edit the top section of `main.py` to customize:

```python
TAGS = ['svyat', 'kolya', 'max', 'gleb', 'lera', 'diana', 'timur']  # Annotator names
URL = 'https://barstatic.oops.wtf'           # Static file server base URL
DATASET_DIR = Path('./dataset')              # Local images directory
TAGS_DIR = Path('./tags')                    # Output directory for task lists
```

> 💡 The script automatically creates `TAGS_DIR` if it doesn't exist.  
> ⚠️ Ensure `DATASET_DIR` exists and contains your image files before running.

## 📁 Output Structure

After execution, `./tags/` will contain:
```
tags/
├── svyat.txt
├── kolya.txt
├── max.txt
├── gleb.txt
├── lera.txt
├── diana.txt
└── timur.txt
```

Each file contains newline-separated URLs, e.g.:
```
https://barstatic.oops.wtf/image_001.jpg
https://barstatic.oops.wtf/subfolder/image_042.png
...
```

## 🔄 Label Studio Integration

1. Create a new project in Label Studio
2. Go to **Data Import** → **Upload files**
3. Upload the contents of each `.txt` file (e.g., `svyat.txt`)
4. Configure your labeling interface
5. In order to select tasks assigned to the corresponding team member, go to **Filters** → **Add filter** → 
`Where 'Upload filename' contains '<your tag>'`

## 🧩 Project Structure

```
dataset-links-preparer/
├── main.py          # This script
├── pyproject.toml   # uv project configuration
├── dataset/         # [INPUT] Raw images (recursive scan)
└── tags/            # [OUTPUT] Generated task lists per annotator
```