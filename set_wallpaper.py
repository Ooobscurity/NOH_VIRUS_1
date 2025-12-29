import ctypes
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

image_path = resource_path("wallpaper.jpg")

ctypes.windll.user32.SystemParametersInfoW(
    20, 0, image_path, 3
)
