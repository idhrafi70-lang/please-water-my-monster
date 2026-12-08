"""Please Water My Monster: a four-line game pitch for make.fun.

Entry for The Hundred-Play Pitch Jam
(u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).

Writes the pitch to /output/entry.txt, deterministically: exactly
four labelled lines (Name, Hook, Core loop, Why replay), plain
UTF-8, within the 800-character gate and the 120-word brief.
"""

import os

PITCH_LINES = [
    "Name: Please Water My Monster",
    "Hook: You house-sit three monsters whose care notes contradict "
    "each other, so a peaceful night means choosing exactly which "
    "rule to break.",
    "Core loop: In the first 30 seconds you read the notes, drag ice "
    "to the fire imp, mist the swamp troll, dim the moon moth's lamp "
    "and lock one door, then improvise as the imp's meltwater floods "
    "the troll's bath and a tiny disaster spreads.",
    "Why replay: Every night deals a new monster trio, house and "
    "contradictory notes, so their needs clash in new cascades; "
    "chasing a damage-free night and unlocking stranger monsters "
    "makes one more shift irresistible.",
]


LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(pitch: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    lines = pitch.split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    for line, label in zip(lines, LABELS):
        if not line.startswith(label) or not line[len(label):].strip():
            raise ValueError(f"line must start with {label!r} and say more")
    if not 1 <= len(pitch) <= 800:
        raise ValueError(f"pitch is {len(pitch)} chars, gate is 1-800")
    if len(pitch.split()) > 120:
        raise ValueError(f"pitch is {len(pitch.split())} words, brief is 120")
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("hook must be exactly one sentence")


def main() -> None:
    pitch = "\n".join(PITCH_LINES)
    validate(pitch)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(pitch)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != pitch:
            raise ValueError("written entry does not match the pitch")


if __name__ == "__main__":
    main()
