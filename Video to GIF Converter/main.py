# Video to GIF Converter using MoviePy
# Install MoviePy: pip install moviepy

from moviepy import VideoFileClip

try:
    # Load video file and clip the first 5 seconds
    video = VideoFileClip("demo.mp4").subclipped(0, 5)  # subclip(start, end) in seconds
except FileNotFoundError:
    print("Error: File 'demo.mp4' not found. Make sure the video is in the same folder.")
except Exception as e:
    print("Failed to process the video:", e)
else:
    try:
        # Convert the video clip to GIF
        video.write_gif("output.gif")
        print("GIF created successfully: output.gif")
    except Exception as e:
        print("Failed to create GIF:", e)
