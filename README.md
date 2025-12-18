# WebM to MP4 Converter

🎥 Simple and fast GUI application to convert WebM files to MP4 format. Perfect for converting screen recordings for YouTube or other platforms without file size limits!

![WebM to MP4 Converter GUI](gui.png)

## 📥 Download & Quick Start

### Option 1: Download the Standalone .exe (Recommended - No Installation Required!)

**[⬇️ Download WebM_to_MP4_Converter.exe](../../releases/latest/download/WebM_to_MP4_Converter.exe)**

1. Download the `.exe` file from the link above
2. Double-click `WebM_to_MP4_Converter.exe` to launch the application
3. Click "Browse" to select your WebM file
4. Click "Convert to MP4"
5. Done! Your MP4 file will be saved automatically

**That's it! No installation, no dependencies, just download and use!**

---

### Option 2: Run the Python Script (If .exe doesn't work)

If the standalone .exe doesn't work on your system, you can run the Python script directly:

#### Prerequisites:
- **Python 3.8 or higher** must be installed ([Download Python](https://www.python.org/downloads/))
- **FFmpeg** must be installed and available in your system PATH

#### Installing FFmpeg:

**Windows:**
1. Download pre-built FFmpeg from [BtbN FFmpeg Builds](https://github.com/BtbN/FFmpeg-Builds/releases)
   - Download `ffmpeg-master-latest-win64-gpl.zip`
2. Extract the ZIP file to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your system PATH:
   - Right-click "This PC" → Properties → Advanced System Settings
   - Click "Environment Variables"
   - Under "System Variables", find "Path" and click "Edit"
   - Click "New" and add `C:\ffmpeg\bin`
   - Click OK to save
   - **Restart your terminal/command prompt**

**Alternative (Windows with Chocolatey):**
```bash
choco install ffmpeg
```

#### Running the Script:

1. Download or clone this repository:
```bash
git clone https://github.com/yourusername/webm-to-mp4-converter.git
cd webm-to-mp4-converter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the GUI application:
```bash
python webm_to_mp4_gui.py
```

## 🎯 How to Use

1. **Select Input File**: Click "Browse" next to "Input WebM File" and choose your WebM video
2. **Choose Output Location** (Optional): Click "Browse" next to "Output MP4 File" to specify where to save
   - If you skip this step, the MP4 will be saved in the same folder as your WebM file
3. **Convert**: Click the "Convert to MP4" button
4. **Wait**: A progress bar will show the conversion is in progress
5. **Done**: You'll see a success message when the conversion is complete!

## ✨ Features

- ✅ Simple and intuitive graphical interface
- ✅ No command-line knowledge needed
- ✅ Fast conversion powered by FFmpeg
- ✅ Automatic output path suggestion
- ✅ Progress indicator during conversion
- ✅ Error handling with helpful messages
- ✅ Standalone .exe available (no installation required)

## ❓ Troubleshooting

**"FFmpeg not found" error when using Python script:**
- Make sure FFmpeg is installed and added to your system PATH
- Restart your terminal/command prompt after adding FFmpeg to PATH
- Verify FFmpeg is working by running `ffmpeg -version` in a terminal

**The .exe doesn't start:**
- Try running it as administrator (right-click → Run as administrator)
- Check if your antivirus is blocking it (add an exception)
- Use Option 2 (Python script) instead

**Conversion fails:**
- Make sure your WebM file is not corrupted
- Ensure you have enough disk space for the output file
- Try using a different output location
- Check that you have write permissions in the output directory

## 🛠️ For Developers

### Building the Executable

To create the standalone .exe file yourself:

1. Install dependencies:
```bash
pip install pyinstaller
```

2. Make sure FFmpeg is at `C:\ffmpeg\bin\ffmpeg.exe` (or update the path in `WebM_to_MP4_Converter.spec`)

3. Build the executable:
```bash
pyinstaller WebM_to_MP4_Converter.spec
```

The .exe will be created in the `dist` folder.

### Project Files

- `webm_to_mp4.py` - Original command-line script
- `webm_to_mp4_gui.py` - GUI application
- `WebM_to_MP4_Converter.spec` - PyInstaller build configuration
- `requirements.txt` - Python dependencies
- `gui.png` - Screenshot of the GUI

## 📝 License

Feel free to use and modify this project for your needs!

---

**Note**: This tool was created to convert screen recordings for YouTube without file size limits. If you find it useful, give it a ⭐!

