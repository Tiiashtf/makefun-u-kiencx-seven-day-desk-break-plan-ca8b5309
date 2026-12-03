#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty entry.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers. One routine per day, five minutes
or less, no equipment. Standard library only.
"""

PLAN = """Seven-Day Desk-Break Plan: 5 min a day, no equipment. One routine daily, mid-morning or afternoon. Sit tall, feet flat. Move gently, never bounce; stop any move that hurts. Each day ends: look 20 s out a window, then 4 slow breaths (in 4, out 6).

MON — Neck: chin tucks x10, hold 3 s; ear-to-shoulder 20 s each side; shoulder rolls x10 each way.
TUE — Shoulders: shoulder-blade squeeze, hold 5 s, x8; arm circles x10 each way; overhead reach 15 s.
WED — Back: seated twist 20 s each side; seated cat-cow x8 slow; palms on thighs, sit tall 10 s.
THU — Eyes/posture: blink slowly x10; look 20 ft away 20 s; near-far focus x5; ears over shoulders.
FRI — Legs: seated march x20; ankle circles x10 each way; calf raises (hold 3 s) x10; stand/sit x5 slowly.
SAT — Full reset: chin tucks x8; shoulder rolls x8 each way; seated twist 15 s/side; overhead reach 15 s.
SUN — Breathing/posture: belly breathing in 4 out 6, x6; feet flat, back to chair, screen at eye level; neck stretch 20 s each side.
"""

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only files inside the output directory; never remove the
    # directory itself (the grader may run with a root-owned output dir
    # inside a sticky parent, where deleting it fails with EPERM).
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
