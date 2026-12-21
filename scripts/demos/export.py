"""Run from the raw capture directory with an output directory as argument."""

import subprocess
import sys
from pathlib import Path

from imageio_ffmpeg import get_ffmpeg_exe


def ff(*args):
    subprocess.run(
        [get_ffmpeg_exe(), "-loglevel", "error", "-y", *map(str, args)], check=True
    )


def export(name, poster, speed=1):
    mp4 = dest / (name + ".mp4")
    ff(
        "-i",
        name + ".mp4",
        "-an",
        "-vf",
        f"setpts=(PTS-STARTPTS)/{speed},fps=24,tpad=stop_mode=clone:stop_duration=2.8",
        "-c:v",
        "libx264",
        "-crf",
        "19",
        "-preset",
        "fast",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        mp4,
    )
    ff(
        "-ss",
        poster,
        "-i",
        mp4,
        "-frames:v",
        "1",
        "-quality",
        "84",
        dest / (name + ".webp"),
    )
    print(mp4, mp4.stat().st_size)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    for scene, params in {
        "kubernetes": (0.7, 1.07),
        "deployment": (13.6, 1.15),
        "ssh": (10, 1),
        "manifest": (6, 1),
    }.items():
        if len(sys.argv) < 3 or scene in sys.argv[2:]:
            export(scene, *params)
