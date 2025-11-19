#!/usr/bin/env python3
import time

def parse_hms(s):
    parts=[int(p) for p in s.split(":")]
    if len(parts)==1: return parts[0]
    if len(parts)==2: return parts[0]*60+parts[1]
    if len(parts)==3: return parts[0]*3600+parts[1]*60+parts[2]

def countdown(t):
    while t>0:
        h,t2=divmod(t,3600)
        m,s=divmod(t2,60)
        print(f"\rTimer: {h:02d}:{m:02d}:{s:02d}",end=""); time.sleep(1); t-=1
    print("\nTime's up!")

def menu():
    while True:
        print("\n1) Countdown Timer\n2) Exit")
        c=input("> ").strip()
        if c=="1":
            s=input("Enter SS, MM:SS, or HH:MM:SS: ")
            try: countdown(parse_hms(s))
            except: print("Invalid format.")
        elif c=="2": break

if __name__=="__main__": menu()