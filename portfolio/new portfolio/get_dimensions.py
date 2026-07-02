from PIL import Image
import os

img_path = r"c:\Users\kavih\Desktop\Project\portfolio\new portfolio\myphoto.jpg"
with Image.open(img_path) as img:
    print(f"Dimensions: {img.size}")
