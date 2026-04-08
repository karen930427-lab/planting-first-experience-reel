import os
import sys
from moviepy import VideoFileClip, AudioFileClip, concatenate_videoclips
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_text_stamp(width=1080, height=1920):
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("msjh.ttc", 70) # 微軟正黑體
    except:
        try:
            font = ImageFont.truetype("arial.ttf", 70)
        except:
            font = ImageFont.load_default()
    
    text = "種植初體驗"
    # For Pillow >= 8.0.0
    try:
        text_bbox = d.textbbox((0, 0), text, font=font)
        text_w = text_bbox[2] - text_bbox[0]
        text_h = text_bbox[3] - text_bbox[1]
    except:
        text_w, text_h = 350, 80
        
    x = width - text_w - 50
    y = 50
    
    # Text with stroke
    d.text((x, y), text, font=font, fill='white', stroke_width=4, stroke_fill='black')
    return np.array(img)

def main():
    v1_path = "42754106-ec15-4f81-a6ef-b2ad48afd47b.mp4"
    v2_path = "89845c73-157c-4dca-b9a1-70bfc424acfc.mp4"
    bgm_path = "bgm.webm"
    
    c1 = VideoFileClip(v1_path)
    c2 = VideoFileClip(v2_path)
    
    final_clip = concatenate_videoclips([c1, c2], method="compose")
    final_clip = final_clip.resized(width=1080)
    
    W, H = 1080, 1920
    text_overlay_arr = create_text_stamp(W, H)
    
    def process_frame(frame):
        out_frame = np.zeros((H, W, 3), dtype=np.uint8)
        
        h, w, _ = frame.shape
        y_offset = (H - h) // 2
        
        start_y = max(0, y_offset)
        end_y = min(H, y_offset + h)
        frame_start_y = 0
        frame_end_y = end_y - start_y
        
        out_frame[start_y:end_y, :] = frame[frame_start_y:frame_end_y, :]
        
        alpha_s = text_overlay_arr[:, :, 3] / 255.0
        alpha_l = 1.0 - alpha_s
        
        for c in range(0, 3):
            out_frame[:, :, c] = (alpha_s * text_overlay_arr[:, :, c] +
                                  alpha_l * out_frame[:, :, c])
        return out_frame

    final_clip = final_clip.image_transform(process_frame)
    if hasattr(final_clip, 'without_mask'):
        final_clip = final_clip.without_mask()
    else:
        final_clip.mask = None
    final_clip.size = (W, H)
    
    if os.path.exists(bgm_path):
        bgm = AudioFileClip(bgm_path)
        from moviepy.audio.fx import AudioFadeOut
        
        # Mute original clip
        final_clip = final_clip.without_audio()
        
        # Audio loop in MoviePy 2 is part of AudioFileClip
        if bgm.duration < final_clip.duration:
            from moviepy.audio.fx import AudioLoop
            bgm = bgm.with_effects([AudioLoop(duration=final_clip.duration)])
        else:
            bgm = bgm.subclipped(0, final_clip.duration)
            
        bgm = bgm.with_effects([AudioFadeOut(2)])
        final_clip = final_clip.with_audio(bgm)

    final_clip.write_videofile("output_reel.mp4", fps=30, threads=4, preset='ultrafast')

if __name__ == "__main__":
    main()
