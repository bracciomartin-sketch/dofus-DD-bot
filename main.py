"""Start ToyElevage: python main.py"""
import os
import runpy
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
sys.path.insert(0, SRC)

# GUI.py builds and runs the Qt application when executed as __main__.
runpy.run_path(os.path.join(SRC, "GUI.py"), run_name="__main__")
