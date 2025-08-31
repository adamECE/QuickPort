import os 
import re
import sys 
import tkinter as tk
from pathlib import Path
from tkinter import simpledialog, messagebox

# Add base src path
match = re.match(r"^(.*?/QuickPort/src)", os.path.abspath(__file__))
if match:
    src_path = match.group(1)
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

from nav_controller.NavControl import NavControl


class QuickPortApp:
    def __init__(self, root):
        self.nav_controler = NavControl()

        self.root = root
        self.root.title("PathPilot Terminal")
        self.root.geometry("600x450")
        self.root.configure(bg="black")

        # Output area
        self.output = tk.Text(root, bg="black", fg="lime", insertbackground="lime",
                              font=("Courier", 12), state="disabled")
        self.output.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))

        # Input field
        self.input_var   = tk.StringVar()
        self.input_entry = tk.Entry(root, textvariable=self.input_var, bg="black", fg="white",
                                    insertbackground="white", font=("Courier", 12))
        self.input_entry.pack(fill=tk.X, padx=10, pady=(0, 5))
        self.input_entry.bind("<Return>", self.process_command)
        self.input_entry.focus()

        # Add Path button (subtle placement)
        self.add_button = tk.Button(root, text="Add New Path", command=self.add_new_path,
                                    bg="white", font=("Courier", 10))
        self.add_button.pack(pady=(0, 10))

    def process_command(self, event=None):
        keyword = self.input_var.get().strip()
        self.input_var.set("")

        if keyword:
            self.terminaLog(f"> {keyword}")
            status, status_msg = self.nav_controler.openPath(keyword)
            self.terminaLog(status_msg)


    def add_new_path(self):
        keyword = simpledialog.askstring("Add Keyword", "Enter new keyword:")
        if not keyword:
            return

        path = simpledialog.askstring("Add Path", f"Enter path for '{keyword}':")
        if not path:
            return

        self.nav_controler.addKeywordPath(keyword, Path(path)) 

        # TODO: Add error handling here
        self.terminaLog(f"Added keyword '{keyword}' with path: {path}\n")
        messagebox.showinfo("Success", f"Keyword '{keyword}' added.")


    def terminaLog(self, message : str):
        self.output.configure(state="normal")
        self.output.insert(tk.END, message + "\n")
        self.output.configure(state="disabled")
        self.output.see(tk.END)
