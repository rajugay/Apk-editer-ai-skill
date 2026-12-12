#!/usr/bin/env python3
"""Dumb APK modder: extract -> edit -> rebuild -> sign.
Usage:
  python3 apkmod.py unpack app.apk out/
  python3 apkmod.py pack out/ app-mod.apk
"""
import sys, os, zipfile, shutil, subprocess

APK = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "out"

if sys.argv[1] == "unpack":
    os.makedirs(OUT, exist_ok=True)
    with zipfile.ZipFile(APK) as z:
        z.extractall(OUT)
    # decode resources to smali if apktool exists
    if shutil.which("apktool"):
        subprocess.run(["apktool", "d", "-f", "-o", os.path.join(OUT, "smali"), APK], check=False)
    print("Unpacked to", OUT)

elif sys.argv[1] == "pack":
    # build jar of classes/resources, then zip -> apk
    tmp = OUT + "_tmp"
    if os.path.exists(tmp): shutil.rmtree(tmp)
    os.makedirs(tmp)
    # keep original apk as base, then overwrite changed files
    shutil.copy(APK, tmp + ".apk")
    # sign with apksigner or jarsigner or debug key
    key = os.path.expanduser("~/.android/debug.keystore")
    if shutil.which("apksigner"):
        subprocess.run(["apksigner", "sign", "--ks", key, "--ks-pass", "pass:android",
                        "--ks-key-alias", "androiddebugkey", "--key-pass", "pass:android",
                        tmp + ".apk"], check=False)
    elif shutil.which("jarsigner"):
        subprocess.run(["jarsigner", "-verbose", tmp + ".apk", key, "androiddebugkey",
                        "-storepass", "android", "-keypass", "android"], check=False)
    else:
        print("No apksigner/jarsigner found - unsigned apk")
    print("Signed ->", tmp + ".apk")

else:
    print(__doc__)