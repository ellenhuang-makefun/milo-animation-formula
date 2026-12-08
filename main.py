import os
from pathlib import Path

PARTS = [
    "LOCK verbatim: Milo: amber-eyed orange tabby, cream chest, ",
    "body 2.2x head, 3 brow stripes, left-ear nick, ",
    "right-side teal scarf knot; brass lantern, warm core, ",
    "handle in mouth. LOOK: hand-painted 2D, cobalt rain, ",
    "amber practicals, 24fps. TOOLS: Midjourney v6.1, 16:9, ",
    "--cref MILO.png --cw 100 --sref STYLE.png --seed 417; ",
    "Kling 1.6 creativity .35/relevance .8, 5s shots, ",
    "last frame=next first; Topaz 2x, DaVinci grade locked. ",
    "SOUND stems: rain -20LUFS, lantern hum 196Hz, ",
    "felt piano 72bpm, same meow S3/S6, mix -14LUFS. ",
    "SCENES: S1 wide shot, wet street, Milo in from left, ",
    "dark lantern, awning. S2 low tracking, paw touches ",
    "handle, core flickers. S3 close-up, mouth lifts ",
    "lantern, meow, glow steady. S4 alley puddle, ",
    "reflection matches knot/paw, exits right. S5 steps, ",
    "lantern swings once, rain thins. S6 doorway dawn, ",
    "lantern left of mat, one shake, glow holds. CHECK: ",
    "proportions/stripes/ear/knot, lantern holder+state, ",
    "wet fur, mouth shut except S3; regenerate drift/",
    "extra paws/morphing props.",
]


def entry_text():
    return "".join(PARTS)


def main():
    text = entry_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
