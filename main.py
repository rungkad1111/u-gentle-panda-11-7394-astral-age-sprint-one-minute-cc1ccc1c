"""Entry point for the Astral Age video-sheet entry (make.fun).

Copies the sheet of 8 stills (keyframes.jpg) to /output/entry.png and
prints that path. Standard library only.
"""
import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
