"""Central place for the project's folder layout.

Every module that reads or writes an image, a .ui file or a config file
builds its path with the helpers below, so the folders can be moved in
one place.

The working directory is set to the project root on import and the helpers
return paths relative to it. Relative paths are kept on purpose: OpenCV's
imread/imwrite (also used by pyautogui's image search) cannot open absolute
Windows paths containing accents, e.g. "D:\\Ingénieur\\...".
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

IMAGES_DIR = "images"
UI_DIR = "ui"
CONFIG_DIR = "config"


def img_path(name):
    """Path of an image (template or screenshot) in images/."""
    return os.path.join(IMAGES_DIR, name)


def ui_path(name):
    """Path of a Qt Designer .ui file in ui/."""
    return os.path.join(UI_DIR, name)


def cfg_path(name):
    """Path of a config .txt file (coord, zones, objets, options) in config/."""
    return os.path.join(CONFIG_DIR, name)
