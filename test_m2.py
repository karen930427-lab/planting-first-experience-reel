import moviepy
import traceback
print('version:', moviepy.__version__)
try:
    from moviepy import VideoFileClip
    print("VideoFileClip dir:", [a for a in dir(VideoFileClip) if "resize" in a or "transform" in a])
except Exception as e:
    traceback.print_exc()
