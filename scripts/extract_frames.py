import os
from pathlib import Path
import subprocess
from tqdm import tqdm


footage_library = Path("boxing_fights/unprocessed")
frames_library = Path("boxing_frames")
redirect_library = Path("boxing_fights/processed")

FPS = 5
frames_library.mkdir(exist_ok=True)
redirect_library.mkdir(exist_ok=True)

for video in tqdm(list(footage_library.glob("*.mp4*")), desc="Videos"):
    clean_name = video.stem.replace("%","_").replace("{","_").replace(" ", "_")

    out_dir = frames_library / clean_name
    out_dir.mkdir(exist_ok=True)

    # if video.suffix == ".mp4s":
    #     fixed_path = video.with_suffix(".mp4")
    #     video.rename(fixed_path)
    #     video = fixed_path


    subprocess.run([
        "ffmpeg",
        "-i", str(video),
        "-vf", f"fps={FPS}",
        str(out_dir / "frame_%05d.jpg")
    ])

    new_destination = redirect_library / video.name
    video.rename(new_destination)
    

    
print(f"\n✅ Done! Frames saved in '{frames_library}'")