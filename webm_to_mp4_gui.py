import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import subprocess
import os
import threading


class WebMToMP4Converter:
    def __init__(self, root):
        self.root = root
        self.root.title("WebM to MP4 Converter")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Variables
        self.input_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.is_converting = False
        
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="WebM to MP4 Converter", 
            font=("Arial", 18, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=20)
        
        # Input file section
        input_frame = tk.Frame(self.root, bg="white")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(
            input_frame, 
            text="Input WebM File:", 
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")
        
        input_entry_frame = tk.Frame(input_frame, bg="white")
        input_entry_frame.pack(fill="x", pady=5)
        
        self.input_entry = tk.Entry(
            input_entry_frame, 
            textvariable=self.input_path,
            font=("Arial", 10),
            width=50
        )
        self.input_entry.pack(side="left", fill="x", expand=True)
        
        browse_input_btn = ttk.Button(
            input_entry_frame,
            text="Browse",
            command=self.browse_input_file
        )
        browse_input_btn.pack(side="left", padx=(5, 0))
        
        # Output file section
        output_frame = tk.Frame(self.root, bg="white")
        output_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(
            output_frame, 
            text="Output MP4 File (optional):", 
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")
        
        output_entry_frame = tk.Frame(output_frame, bg="white")
        output_entry_frame.pack(fill="x", pady=5)
        
        self.output_entry = tk.Entry(
            output_entry_frame, 
            textvariable=self.output_path,
            font=("Arial", 10),
            width=50
        )
        self.output_entry.pack(side="left", fill="x", expand=True)
        
        browse_output_btn = ttk.Button(
            output_entry_frame,
            text="Browse",
            command=self.browse_output_file
        )
        browse_output_btn.pack(side="left", padx=(5, 0))
        
        # Convert button
        self.convert_btn = tk.Button(
            self.root,
            text="Convert to MP4",
            command=self.start_conversion,
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            padx=30,
            pady=10,
            cursor="hand2"
        )
        self.convert_btn.pack(pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(
            self.root, 
            mode='indeterminate',
            length=500
        )
        self.progress.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Ready to convert",
            font=("Arial", 10),
            fg="#7f8c8d"
        )
        self.status_label.pack(pady=10)
        
        # Info label
        info_label = tk.Label(
            self.root,
            text="Note: FFmpeg must be installed and available in PATH",
            font=("Arial", 8),
            fg="#95a5a6"
        )
        info_label.pack(side="bottom", pady=10)
        
    def browse_input_file(self):
        filename = filedialog.askopenfilename(
            title="Select WebM file",
            filetypes=[("WebM files", "*.webm"), ("All files", "*.*")]
        )
        if filename:
            self.input_path.set(filename)
            # Auto-suggest output path
            if not self.output_path.get():
                base, _ = os.path.splitext(filename)
                self.output_path.set(base + ".mp4")
    
    def browse_output_file(self):
        filename = filedialog.asksaveasfilename(
            title="Save MP4 file as",
            defaultextension=".mp4",
            filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
        )
        if filename:
            self.output_path.set(filename)
    
    def start_conversion(self):
        if self.is_converting:
            messagebox.showwarning("Warning", "Conversion already in progress!")
            return
            
        input_file = self.input_path.get()
        
        if not input_file:
            messagebox.showerror("Error", "Please select an input WebM file!")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", "Input file does not exist!")
            return
        
        # Get output path or generate one
        output_file = self.output_path.get()
        if not output_file:
            base, _ = os.path.splitext(input_file)
            output_file = base + ".mp4"
            self.output_path.set(output_file)
        
        # Start conversion in a separate thread
        conversion_thread = threading.Thread(
            target=self.convert_webm_to_mp4,
            args=(input_file, output_file)
        )
        conversion_thread.daemon = True
        conversion_thread.start()
    
    def convert_webm_to_mp4(self, input_path, output_path):
        self.is_converting = True
        self.convert_btn.config(state="disabled")
        self.progress.start()
        self.status_label.config(text="Converting...", fg="#f39c12")
        
        # FFmpeg conversion command (transcode to H.264 + AAC)
        command = [
            "ffmpeg",
            "-i", input_path,
            "-vcodec", "libx264",
            "-acodec", "aac",
            "-strict", "experimental",
            "-y",  # Overwrite output file if exists
            output_path
        ]
        
        try:
            subprocess.run(command, check=True, capture_output=True)
            self.root.after(0, self.conversion_success, output_path)
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr.decode() if e.stderr else str(e)
            self.root.after(0, self.conversion_error, error_msg)
        except FileNotFoundError:
            self.root.after(0, self.conversion_error, 
                          "FFmpeg not found! Please install FFmpeg and add it to PATH.")
        finally:
            self.is_converting = False
            self.root.after(0, self.reset_ui)
    
    def conversion_success(self, output_path):
        self.status_label.config(text="Conversion complete!", fg="#27ae60")
        messagebox.showinfo(
            "Success", 
            f"Conversion complete!\n\nOutput file:\n{output_path}"
        )
    
    def conversion_error(self, error_msg):
        self.status_label.config(text="Conversion failed!", fg="#e74c3c")
        messagebox.showerror("Error", f"Conversion failed:\n\n{error_msg}")
    
    def reset_ui(self):
        self.progress.stop()
        self.convert_btn.config(state="normal")


def main():
    root = tk.Tk()
    app = WebMToMP4Converter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
