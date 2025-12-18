import subprocess
import sys
import os

def convert_webm_to_mp4(input_path, output_path=None):
    # If no output file name is provided, replace the extension with .mp4
    if output_path is None:
        base, _ = os.path.splitext(input_path)
        output_path = base + ".mp4"

    # FFmpeg conversion command (transcode to H.264 + AAC)
    command = [
        "ffmpeg",
        "-i", input_path,
        "-vcodec", "libx264",
        "-acodec", "aac",
        "-strict", "experimental",
        output_path
    ]

    try:
        print("Converting...")
        subprocess.run(command, check=True)
        print(f"Conversion complete: {output_path}")
    except subprocess.CalledProcessError as e:
        print("Error during conversion:", e)

if __name__ == "__main__":
    # if len(sys.argv) < 2:
    #     print("Usage: python webm_to_mp4.py <input_file.webm> [output_file.mp4]")
    #     sys.exit(1)

    input_file = ""
    output_file = ""

    convert_webm_to_mp4(input_file, output_file)
