"""
JCAMP-DX to CSV Converter and Visualizer

Author: Sanju S Pillai
Date: 2025-10-19

Description:
This Python script provides a GUI tool for converting JCAMP-DX (.jdx) infrared spectra files
to CSV format, visualizing the spectra, and saving both CSV and plot images. It handles
compressed JCAMP XYDATA in the (X++(Y..Y)) format and ensures the Wavenumber axis is 
displayed in the standard descending order for IR spectra.

Features:
1. Select any JCAMP-DX file using a file dialog.
2. Automatically parse and expand compressed XYDATA format.
3. Display the converted data in a copy-pastable table.
4. Save the CSV to a user-defined location and filename.
5. Visualize the spectrum with an option to save the plot image.

Dependencies:
- Python 3.x
- Tkinter
- Pandas
- Numpy
- Matplotlib

Usage:
Run the script and use the GUI to select a JCAMP-DX file, view the data, save CSV, or visualize spectra.
"""



import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt

class JCAMPConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("JCAMP-DX to CSV Converter")
        self.df = None  # To store converted data

        # File selection
        self.select_btn = tk.Button(root, text="Select JCAMP-DX File", command=self.select_file)
        self.select_btn.pack(pady=10)

        # Frame for table and buttons
        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

    def select_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("JCAMP-DX Files", "*.jdx"), ("All Files", "*.*")])
        if not file_path:
            return

        try:
            self.df = self.parse_jcamp(file_path)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to parse file:\n{e}")
            return

        self.show_table()

    def parse_jcamp(self, jdx_path):
        # Read JCAMP as text
        with open(jdx_path, 'r') as f:
            lines = f.readlines()

        # Find XYDATA start
        xy_start = None
        for i, line in enumerate(lines):
            if line.startswith('##XYDATA='):
                xy_start = i + 1
                break
        if xy_start is None:
            raise ValueError("No ##XYDATA section found in the JCAMP file.")

        # Get DELTAX
        deltax = None
        for line in lines:
            if line.startswith('##DELTAX='):
                deltax = float(line.split('=')[1])
                break
        if deltax is None:
            deltax = 1.0

        # Extract XYDATA lines
        xy_lines = []
        for line in lines[xy_start:]:
            if line.startswith('##'):
                break
            xy_lines.append(line.strip())

        # Parse XYDATA (X++(Y..Y))
        x_list = []
        y_list = []

        for line in xy_lines:
            parts = re.split(r'\+|\s+', line)
            parts = [p for p in parts if p]
            x_val = float(parts[0])
            for y_str in parts[1:]:
                y_val = float(y_str)
                x_list.append(x_val)
                y_list.append(y_val)
                x_val += deltax

        x = np.array(x_list)
        y = np.array(y_list)

        df = pd.DataFrame({
            'Wavenumber (cm^-1)': x,
            'Intensity': y
        }).sort_values(by='Wavenumber (cm^-1)', ascending=False).reset_index(drop=True)

        return df

    def show_table(self):
        # Clear previous frame
        for widget in self.frame.winfo_children():
            widget.destroy()

        # Table
        tree = ttk.Treeview(self.frame, columns=list(self.df.columns), show="headings", height=15)
        for col in self.df.columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        for _, row in self.df.iterrows():
            tree.insert("", "end", values=list(row))
        tree.pack(pady=10, fill="both", expand=True)

        # Buttons
        btn_frame = tk.Frame(self.frame)
        btn_frame.pack(pady=10)

        save_btn = tk.Button(btn_frame, text="Save CSV", command=self.save_csv)
        save_btn.grid(row=0, column=0, padx=5)

        visualize_btn = tk.Button(btn_frame, text="Visualize", command=self.visualize)
        visualize_btn.grid(row=0, column=1, padx=5)

    def save_csv(self):
        if self.df is None:
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                 filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return
        self.df.to_csv(file_path, index=False)
        messagebox.showinfo("Saved", f"CSV saved to:\n{file_path}")

    def visualize(self):
        if self.df is None:
            return
        fig, ax = plt.subplots()
        ax.plot(self.df['Wavenumber (cm^-1)'], self.df['Intensity'])
        ax.set_xlabel("Wavenumber (cm^-1)")
        ax.set_ylabel("Intensity / Reflectance")
        ax.set_title("JCAMP-DX Spectrum")
        ax.invert_xaxis()
        plt.show(block=False)

        # Save Image Button
        if messagebox.askyesno("Save Image", "Do you want to save the plot as an image?"):
            file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                     filetypes=[("PNG Image", "*.png"),
                                                                ("JPEG Image", "*.jpg")])
            if file_path:
                fig.savefig(file_path, dpi=300)
                messagebox.showinfo("Saved", f"Plot image saved to:\n{file_path}")
            plt.close(fig)

if __name__ == "__main__":
    root = tk.Tk()
    app = JCAMPConverterApp(root)
    root.mainloop()

