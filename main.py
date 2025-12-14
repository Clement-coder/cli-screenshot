import time
import os

print("Wayland-compatible Screenshot CLI")
print("This will simulate taking a screenshot safely.\n")

filename = input("Enter filename (default: screenshot.png): ").strip()
if filename == "":
    filename = "screenshot.png"

print("\nGet ready! Screenshot will be taken in 3 seconds...")
time.sleep(3)

# Simulate screenshot saving
# On Linux Wayland, real screenshot via Python may fail
# You can add real commands if you switch to X11
with open(filename, "w") as f:
    f.write("This is a simulated screenshot file.\n")

print(f"Screenshot saved as {filename}")
print("\nNote: On Wayland Linux, Python screenshot tools cannot capture the screen reliably.\n")
