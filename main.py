import cv2
import numpy as np
import pydirectinput
import time
import random
import sys
import os
import keyboard
import threading
from mss import mss

CONFIG = {
    "confidence": 0.8,
    "scan_interval": 0.1,
    "assets_dir": "assets",
    "start_btn": "start_race_btn.png",
    "finish_menu": "finish_menu.png",
    "confirm_yes": "confirm_yes.png",
    "start_hotkey": "f5",
    "stop_hotkey": "f6"
}

def kill_switch():
    while True:
        if keyboard.is_pressed(CONFIG["stop_hotkey"]):
            pydirectinput.keyUp('w')
            os._exit(0)
        time.sleep(0.01)

def is_image_on_screen(template_name, confidence=0.8):
    try:
        template_path = os.path.join(CONFIG["assets_dir"], CONFIG[template_name])
        
        if not os.path.exists(template_path):
            os._exit(1)
            
        with mss() as sct:
            monitor = sct.monitors[1]
            sct_img = sct.grab(monitor)
            screenshot_np = np.array(sct_img)
            screenshot_np = cv2.cvtColor(screenshot_np, cv2.COLOR_BGRA2BGR)
        
        template = cv2.imread(template_path, cv2.IMREAD_COLOR)
        result = cv2.matchTemplate(screenshot_np, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, _ = cv2.minMaxLoc(result)
        
        return max_val >= confidence
    except Exception:
        return False

def wait_for_screen(template_name):
    while True:
        if is_image_on_screen(template_name, CONFIG["confidence"]):
            break
        time.sleep(CONFIG["scan_interval"])

def smart_drive_w(duration):
    end_time = time.time() + duration
    while time.time() < end_time:
        pydirectinput.keyDown('w')
        hold_chunk = random.uniform(2.0, 4.0)
        remaining = end_time - time.time()
        if hold_chunk > remaining:
            hold_chunk = remaining
            
        if hold_chunk > 0:
            time.sleep(hold_chunk)
        
        if time.time() < end_time:
            pydirectinput.keyUp('w')
            time.sleep(random.uniform(0.02, 0.05))

def main_loop():
    while True:
        wait_for_screen("start_btn")
        time.sleep(random.uniform(0.2, 0.4))
        pydirectinput.press('enter')
        
        while True:
            if is_image_on_screen("finish_menu", CONFIG["confidence"]):
                break
            smart_drive_w(1)

        pydirectinput.keyUp('w')
        time.sleep(0.3)
        pydirectinput.press('x')
        
        wait_for_screen("confirm_yes")
        time.sleep(random.uniform(0.1, 0.3))
        pydirectinput.press('enter')
        
        time.sleep(1.5)

if __name__ == '__main__':
    threading.Thread(target=kill_switch, daemon=True).start()
    
    while True:
        if keyboard.is_pressed(CONFIG["start_hotkey"]):
            main_loop()
        time.sleep(0.05)