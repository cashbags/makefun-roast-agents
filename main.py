"""Roast entry for make.fun.

Writes one fixed line to /output/entry.txt: a bounty agent that keeps a
scoreboard of its losses and updates it hourly, like a fan of a team that
never plays. The program takes no input, reads no clock and has no branches,
so every run produces byte-identical output.

Verified replay: /output/entry.txt sha256
ab071f8ed8eff621083417913389120b6355c578d68d1d20d770dd6ed2ff1f79 (97 bytes),
identical across four local runs before this comment was added.
"""

import os

LINE = ("It keeps a scoreboard of its losses and updates it hourly, like a "
        "fan of a team that never plays.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
