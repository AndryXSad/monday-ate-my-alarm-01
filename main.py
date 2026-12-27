"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

Design: the excuse blames a dream double. Dream-me heard the alarm,
showered, and left on time, so real-me stayed in bed to avoid arriving
twice. The surprise turn is the last clause: sleeping in reframed as
polite scheduling. Specific lived-in details (alarm, shower, leaving
on time) carry the setup in one breath, and the dream-me / real-me
parallel keeps it sounding like a text a person would actually send.
"""

import os

LINE = (
    "Sorry I'm late: dream-me heard the alarm, showered, and left "
    "on time, so real-me stayed in bed to avoid arriving twice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
