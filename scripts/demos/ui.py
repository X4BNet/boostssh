"""Capture a portrait demo on an isolated, disposable emulator. Requires adb."""

import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

serial = os.environ["DEMO_SERIAL"]
if not serial.startswith("emulator-"):
    raise ValueError("Use a disposable Android emulator")
pkg = "com.splitice.boostssh.debug"
adb = ["adb", "-s", serial]


def shell(cmd):
    return subprocess.check_output(adb + ["shell", cmd]).decode().strip()


def action(a):
    if a.startswith("wait:"):
        time.sleep(float(a[5:]))
        return
    if a.startswith("tap:"):
        a = "input tap " + a[4:].replace(",", " ")
    if a.startswith("text:"):
        a = "input text " + shlex.quote(a[5:].replace(" ", "%s"))
    if a.startswith("key:"):
        a = "input keyevent " + a[4:]
    if a == "launch":
        a = f"am start -W -n {pkg}/com.splitice.boostssh.activities.MainActivity"
    if a == "import":
        a = (
            "am start -W -a android.intent.action.SEND -t application/yaml --es android.intent.extra.TEXT "
            + shlex.quote(Path("cluster.json").read_text())
            + " -p "
            + pkg
        )
    if a == "screen":
        from PIL import Image

        time.sleep(0.55)
        Path("screen.png").write_bytes(
            subprocess.check_output(adb + ["exec-out", "screencap", "-p"])
        )
        im = Image.open("screen.png")
        im.resize((360, 640)).save("preview.png")
        return
    print(shell(a))


def record(name, actions):
    if shell("getprop ro.kernel.qemu") != "1":
        raise RuntimeError("Not an emulator")
    if shell("pidof screenrecord || true"):
        raise RuntimeError("Screen recording already in use")
    target = "/sdcard/Movies/" + name + ".mp4"
    proc = subprocess.Popen(
        adb
        + [
            "shell",
            "screenrecord",
            "--bit-rate",
            "8000000",
            "--time-limit",
            "75",
            target,
        ]
    )
    time.sleep(1.25)
    pid = shell("pidof screenrecord")
    if not pid.isdigit():
        raise RuntimeError("Screen recorder failed to start")
    try:
        for step in actions:
            action(step)
    finally:
        time.sleep(2.4)
        shell("kill -2 " + pid)
        proc.wait(timeout=20)
        subprocess.check_call(adb + ["pull", target, name + ".mp4"])


if __name__ == "__main__":
    for a in sys.argv[1:]:
        action(a)
