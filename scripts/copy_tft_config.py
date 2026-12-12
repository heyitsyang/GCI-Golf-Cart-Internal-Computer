#
# TFT_eSPI takes its display setup from User_Setup.h inside the library folder
# (.pio/libdeps/<env>/TFT_eSPI/). .pio is not in Git and is replaced whenever
# the library is (re)installed, so the customized file lives in
# "NECESSARY TEMPLATE FILES/User_Setup.h" and this pre-build script copies it
# into the library before every build.
#
# GCI display: IdeaSpark ESP32 board, ST7789 135x240,
# MOSI 23, SCLK 18, CS 15, DC 2, RST 4, BL 32.
#
# Copies only when the content differs, so an unchanged file keeps its mtime
# and does not trigger a needless TFT_eSPI rebuild.
# Make display changes in "NECESSARY TEMPLATE FILES/User_Setup.h", not in .pio.
# (Same approach as the GCD project's scripts/copy_cyd_configs.py.)
#

Import("env")

from shutil import copyfile
import os

src = os.path.join(env.get("PROJECT_DIR"), "NECESSARY TEMPLATE FILES", "User_Setup.h")
dest = os.path.join(env.get("PROJECT_LIBDEPS_DIR"), env.get("PIOENV"), "TFT_eSPI", "User_Setup.h")

if not os.path.exists(src):
    print(f"Error: template not found: {src}")
    Exit(1)

os.makedirs(os.path.dirname(dest), exist_ok=True)

if os.path.exists(dest):
    with open(src, "rb") as f:
        src_bytes = f.read()
    with open(dest, "rb") as f:
        dest_bytes = f.read()
    if src_bytes == dest_bytes:
        print("User_Setup.h: up to date")
    else:
        copyfile(src, dest)
        print(f"User_Setup.h: UPDATED -> {dest}")
else:
    copyfile(src, dest)
    print(f"User_Setup.h: copied -> {dest}")
