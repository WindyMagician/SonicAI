import time
import pydirectinput as pi
import pygetwindow as gw
import mss
import numpy as np
import random
import sys
import pickle
import os

# Bound to change, a LOT
actions = [
    "move_left",
    "move_right",
    "jump",
    "do_nothing",
]

# get window
windows = gw.getWindowsWithTitle("Terraria")
win = windows[0]
win.activate()

if not windows:
    print("Terraria window not found")
    sys.exit()

centerX = (win.left + win.width // 2)
centerY = (win.top + win.height // 2)

# get window bounds
bbox = {
    "top": win.top,
    "left": win.left,
    "width": win.width,
    "height": win.height
}

def main():
    while True:
        pi.keyDown('d')
        time.sleep(3)
        pi.keyDown('space')
        
if __name__ == "__main__":
    main()