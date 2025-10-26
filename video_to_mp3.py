convert the videos to mp3

import subprocess
import os
files = os.listdir("video_files")


for file in files:
    print(file)
    video_number = file.split(".")[0]
    print(video_number)
    subprocess.run(["ffmpeg","-i", f"video_files/{file}", f"audios/{video_number}.mp3"]) 


