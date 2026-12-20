import os
import moviepy as mp

def clean_path(path):
    lowered_path = path.lower()
    stripped_path = lowered_path.strip(' "')
    return stripped_path

print("Starting video - audio converter...")
while True:
    path = input("Please provide full path to mp4 file, or type 'q' to quit\n")
    cleaned_path = clean_path(path)
    if (path.lower() == "q"):
        print("Quitting.")
        break
    try:
        clip = mp.VideoFileClip(cleaned_path)
        new_file_name = cleaned_path.replace(".mp4", ".mp3")
        clip.audio.write_audiofile(new_file_name)
        print("Succesfully wrote file.")
        print("Done.")
        break
    except:
        print("Something went wrong with parsing.")