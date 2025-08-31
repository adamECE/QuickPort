"""
============================================================
 Project:       QuickPort 
 File:          src/main.py
 Description:   Command-based file/folder opener tool (main)
 Author:        Adam Hoffmeister
 Created:       2025-08-30
============================================================
"""

# Standard imports
import os
import re 
import sys
import tkinter as tk

from interface.home import QuickPortApp

if __name__ == "__main__":
    root = tk.Tk()
    app  = QuickPortApp(root)
    root.mainloop()