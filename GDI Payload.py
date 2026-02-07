import ctypes
import time
import random

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
kernel32 = ctypes.windll.kernel32

# Hide console window
SW_HIDE = 0
console = kernel32.GetConsoleWindow()
if console:
    user32.ShowWindow(console, SW_HIDE)

# MessageBox constants
MB_OKCANCEL = 0x1
MB_ICONWARNING = 0x30
IDCANCEL = 2

# Warning message boxes
resp = user32.MessageBoxW(
    0,
    "WARNING:\n\nThis program will temporarily distort your screen using GDI effects.\n\nNothing is permanent.\n\nContinue?",
    "GDI Warning",
    MB_OKCANCEL | MB_ICONWARNING
)

if resp == IDCANCEL:
    exit()

resp = user32.MessageBoxW(
    0,
    "FINAL WARNING:\n\nGDI effects will run for 2 minutes.\n\nPress OK to begin or Cancel to abort.",
    "Final Warning",
    MB_OKCANCEL | MB_ICONWARNING
)

if resp == IDCANCEL:
    exit()

# Screen info
width = user32.GetSystemMetrics(0)
height = user32.GetSystemMetrics(1)
hdc = user32.GetDC(0)

# GDI raster operations
effects = [
    0x00660046,  # SRCINVERT (XOR)
    0x00330008,  # NOTSRCCOPY
    0x00550009,  # DSTINVERT
    0x00CC0020,  # SRCCOPY with offsets
]

start_time = time.time()
duration = 120       # 2 minutes
effect_duration = 10 # switch every 10 seconds
effect_index = 0
last_switch = start_time

try:
    while time.time() - start_time < duration:
        now = time.time()

        if now - last_switch >= effect_duration:
            effect_index = (effect_index + 1) % len(effects)
            last_switch = now

        effect = effects[effect_index]

        x = random.randint(-40, 40)
        y = random.randint(-40, 40)

        gdi32.BitBlt(
            hdc,
            x,
            y,
            width,
            height,
            hdc,
            0,
            0,
            effect
        )

        time.sleep(0.03)

except KeyboardInterrupt:
    pass

# Cleanup
user32.ReleaseDC(0, hdc)

user32.MessageBoxW(
    0,
    "GDI session complete.\n\nYour screen should now return to normal.",
    "Done",
    0
)
