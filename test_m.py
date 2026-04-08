import moviepy
import traceback
print(moviepy.__version__)
try:
    from moviepy import VideoFileClip
    print(dir(VideoFileClip))
except Exception as e:
    traceback.print_exc()
