"""Regenerates icon.png and icon.ico (run:  python make_icon.py). Needs PySide6 and Pillow."""
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtWidgets import QApplication
from PIL import Image
import main

app = QApplication([])
main.icon_image(256).save("icon.png")
Image.open("icon.png").save("icon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icon.png and icon.ico written")
