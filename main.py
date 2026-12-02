"""Write one sunscreen pitch for a vampire to /output/entry.txt."""

import os

PITCH = (
    "People buy sunscreen to age slower. You are not aging; noon sun would finish you. "
    "This sunscreen keeps a vampire intact through a noon closing, so the house you already own gets your signature."
)


def write_entry(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH + "\n")


def pitch_is_valid(text: str) -> bool:
    # The gate allows 1 to 199 characters. The trailing newline takes one.
    return "\n" not in text and text.strip() != "" and 1 <= len(text) <= 198


def main() -> None:
    if not pitch_is_valid(PITCH):
        raise SystemExit("pitch is outside the gate")
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(directory)


if __name__ == "__main__":
    main()
