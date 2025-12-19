import pyautogui
import time

code = """
for i in range(5):
    print("Hello", i)
"""

print("Switch to VS Code window...")
time.sleep(5)  # time to click VS Code editor

for char in code:
    pyautogui.write(char)
    time.sleep(0.02)  # typing speed

