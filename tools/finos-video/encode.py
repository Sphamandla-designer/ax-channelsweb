"""Encode the FINOS click-through from the frames record.js captured.

    node tools/finos-video/record.js /tmp/finos-frames      (needs the site served on :8080)
    python3 tools/finos-video/encode.py /tmp/finos-frames

record.js runs the prototype K times slower (CSS animations via DevTools, the scripted
cursor and pauses) and grabs full 2x screenshots, each stamped with its real time.
This script retimes those frames to TARGET seconds, then writes 60 fps H.264 files
(2560x1600 for desktop, 1280x800 for phones) and the posters to assets/video/.
"""
import json
import subprocess
import sys
from pathlib import Path

K = 8            # must match record.js
TARGET = 9.55    # seconds of motion; the last frame holds for 0.4s, and the file is cut at 9.95s
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/video"


def main(frames_dir):
    d = Path(frames_dir)
    fr = json.loads((d / "frames.json").read_text())
    scale = TARGET / ((fr[-1][1] - fr[0][1]) / K)
    lst = d / "list.txt"
    with lst.open("w") as o:
        for (a, ta), (_, tb) in zip(fr, fr[1:]):
            o.write(f"file '{a}'\nduration {(tb - ta) / K * scale:.5f}\n")
        o.write(f"file '{fr[-1][0]}'\nduration 0.4\nfile '{fr[-1][0]}'\n")
    for w, h, crf in ((2560, 1600, 20), (1280, 800, 22)):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-vf", f"fps=60,scale={w}:{h}:flags=lanczos,format=yuv420p",
                        "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high", "-tune", "animation",
                        "-movflags", "+faststart", "-an", "-t", "9.95", str(OUT / f"finos-click-through-{w}.mp4")], check=True)
    for w, h, q in ((1600, 1000, 82), (800, 500, 80)):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", fr[0][0], "-vf", f"scale={w}:{h}:flags=lanczos",
                        "-c:v", "libwebp", "-quality", str(q), str(OUT / f"finos-click-through-poster-{w}.webp")], check=True)
    print("written to", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
