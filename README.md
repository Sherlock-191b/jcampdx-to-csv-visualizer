# JCAMP-DX to CSV Visualizer

A Python GUI tool for converting JCAMP-DX (`.jdx`) infrared spectra files to CSV, visualizing spectra, and saving plots. This tool is designed to handle compressed `(X++(Y..Y))` JCAMP formats commonly found in IR spectral datasets.

---

## Features

- **File Selection:** Easily select any JCAMP-DX file from your computer using a file dialog.
- **Automatic Parsing:** Expands compressed XYDATA `(X++(Y..Y))` format into full x-y datasets automatically.
- **Data Display:** Shows converted data in a copy-pastable table within the GUI.
- **Save CSV:** Export the processed spectra to CSV with user-defined filename and location.
- **Visualize Spectra:** Plot the IR spectra directly from the GUI with proper wavenumber orientation (descending axis).
- **Save Plot Image:** Save the plotted spectra as PNG or JPEG images for reports or presentations.

---

## Installation

1. **Clone the repository**
   
```bash
git clone https://github.com/Sherlock-191b/jcampdx-to-csv-visualizer.git
cd jcampdx-to-csv-visualizer
```

2. **Install required Python packages**

```bash
pip install pandas numpy matplotlib
```
Tkinter is included with standard Python distributions. If it’s missing, install it via your package manager.
---

## Usage

1. **Run the GUI application:**
   
```bash
python demo.py
```
2. **Select a JCAMP-DX file using the “Select JCAMP-DX File” button.**
3. **View the converted data in the displayed table.**
4. **Save CSV: Click the "Save CSV" button to export data.**
5. **Visualize: Click the "Visualize" button to plot the spectrum.**
6. **Save Plot Image: After visualization, optionally save the image to your preferred location.**

---
## Support Formats

-**JCAMP-DX `.jdx` files**

-**Compressed XYDATA format: `(X++(Y..Y))`**

-**Solid-state IR spectra (reflectance/intensity) datasets**

---
## Public Domain

**This repository and the code/data processing tool are released into the public domain. Anyone can use, modify, and distribute this software without restriction. Core Idea is to learn and share knowledge, make yourself better everyday along with others, then only we can leap forward as a human.**

---

## Contributing

**Contributions are welcome! You can**

-**Submit bug reports or feature requests.**

-**Fork the repository and create pull requests with improvements.**

---
## Author

**SANJU S PILLAI**
