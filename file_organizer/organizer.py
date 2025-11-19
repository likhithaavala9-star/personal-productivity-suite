#!/usr/bin/env python3
import shutil
from pathlib import Path

EXT_MAP={
    "Images":[".jpg",".jpeg",".png",".gif",".webp"],
    "Documents":[".pdf",".doc",".docx",".txt",".ppt",".pptx",".xlsx",".xls"],
    "Audio":[".mp3",".wav"],
    "Video":[".mp4",".mkv",".mov",".avi"],
    "Code":[".py",".js",".html",".css",".json"],
}

def get_folder(ext):
    for folder,exts in EXT_MAP.items():
        if ext.lower() in exts: return folder
    return "Others"

def organize(path:Path):
    for p in path.iterdir():
        if p.is_dir(): continue
        folder=get_folder(p.suffix)
        dest=path/folder; dest.mkdir(exist_ok=True)
        shutil.move(str(p),str(dest/p.name))
        print("Moved:", p.name, "->", folder)

def main():
    folder=input("Folder to organize (. for current): ").strip() or "."
    p=Path(folder).expanduser().resolve()
    if not p.exists(): return print("Invalid folder.")
    organize(p); print("Done.")

if __name__=="__main__": main()