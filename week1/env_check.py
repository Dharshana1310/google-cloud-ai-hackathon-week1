# env_check.py
# Week 1: Environment Verification Script
# Domain 1: Google Cloud AI Hackathon (Organizer: Evonence)

import platform
import shutil
import sys

print("=== Domain 1 Environment Verification ===")
print(f"Python Version : {sys.version.split()[0]}")
print(f"Python Path    : {sys.executable}")
print(f"Operating Sys  : {platform.system()} {platform.release()} ({platform.machine()})")

for tool in ("pip", "jupyter", "git", "code", "node"):
    found_path = shutil.which(tool)
    if found_path:
        print(f"{tool:<10}     : FOUND ({found_path})")
    else:
        print(f"{tool:<10}     : NOT FOUND on PATH")

print("\nVerification complete.")
