import os
import moviepy as mp

print("Starting video - audio converter...")
while True:
    path = input("Please provide full path to mp4 file, or type 'q' to quit\n")
    if (path.lower() == "q"):
        print("Quitting.")
        break
    try:
        clip = mp.VideoFileClip(path)
        new_file_name = (os.path.basename(path).split('/')[-1]).replace(".mp4", ".mp3")
        clip.audio.write_audiofile(new_file_name)
        print("Succesfully wrote file.")
        print("Done.")
        break
    except:
        print("Something went wrong with parsing.")