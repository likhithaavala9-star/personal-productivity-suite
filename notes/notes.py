#!/usr/bin/env python3
import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "notes_data.json"

def load_notes():
    if not DATA_FILE.exists(): return []
    try: return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except: return []

def save_notes(notes):
    DATA_FILE.write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding="utf-8")

def add_note():
    title=input("Title: ").strip()
    body=input("Note: ").strip()
    notes=load_notes()
    notes.append({"title":title,"body":body,"created_at":datetime.now().isoformat()})
    save_notes(notes); print("Note saved.")

def view_notes():
    notes=load_notes()
    if not notes: return print("No notes found.")
    for i,n in enumerate(notes,1):
        print(f"[{i}] {n['title']} — {n['created_at']}")
        print("   ", n["body"])

def delete_note():
    notes=load_notes()
    if not notes: return print("No notes to delete.")
    view_notes()
    idx=input("Enter note number: ").strip()
    try:
        i=int(idx)-1
        if 0<=i<len(notes):
            removed=notes.pop(i); save_notes(notes)
            print("Deleted:", removed["title"])
        else: print("Invalid index.")
    except: print("Invalid input.")

def menu():
    while True:
        print("\nNotes Manager")
        print("1) Add note\n2) View notes\n3) Delete note\n4) Exit")
        c=input("> ").strip()
        if c=="1": add_note()
        elif c=="2": view_notes()
        elif c=="3": delete_note()
        elif c=="4": break
        else: print("Choose 1-4.")

if __name__=="__main__": menu()