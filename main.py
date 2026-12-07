"""Milo video formula entry for make.fun bounty
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes the one-line AI animation video formula to /output/entry.txt.
"""

import os

ENTRY = """MILO FORMULA - AI animation recipe.
CHARACTER LOCK: Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42 fixed; same ref image opens each scene; copy it verbatim.
TEMPLATE: '[STYLE] [SHEET] [ACTION] [SETTING] [MOTION]'; STYLE: Pixar-style 3D, warm light; MOTION: slow, smooth.
CHAIN: Midjourney stills (seed 42) -> Runway Gen-3 image-to-video, 5s clips -> ElevenLabs 'milo-warm' -> CapCut, -14 LUFS.
SOUND LOCK: one voice per character; rain loop -18dB; piano 72bpm, same track; Milo's meow = same voice, same pitch.
QUALITY LOCK: 9:16, 1080x1920, 24fps, same style string every prompt, motion 0.3, no in-clip cuts.
SCENES: S1 Milo walks in gentle rain, lantern unlit. S2 lantern lights warm gold, rain turns to sparkles, piano enters. S3 Milo shares light with friends under one umbrella, meow, piano swell.
CARRY-OVER: last frame of each clip = first frame of the next; re-check sheet, seed, voice; if a frame drifts, regenerate at seed 42, never change the sheet."""


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {out_path}")


if __name__ == "__main__":
    main()
