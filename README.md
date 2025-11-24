# 🖼️ Image Resizer Tool – Python Developer Internship (Task 7)

## 📌 Objective
Resize all images inside a folder and convert them to a new format using Python + Pillow.

## 🚀 Features
- Batch resize images
- Convert JPG → PNG or any other format
- Automatically creates output folder
- Handles errors using try-except
- Supports JPG, JPEG, PNG, WEBP, BMP

## 🛠️ Tech Used
- Python
- Pillow (PIL)
- OS module

## 📁 Folder Setup
input_images/ → Add your raw images  
output_images/ → Script will auto-generate resized images

## ▶️ How to Run

```bash
pip install pillow
python image_resizer.py
```

## 📤 Output
All resized & converted images will be saved in the **output_images** folder.

## 📚 Concepts Used
- File Handling  
- Directory reading using `os`
- Image Processing  
- PIL Image resize()  
- Format conversion
