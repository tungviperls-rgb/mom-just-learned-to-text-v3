"""Mom Just Learned to Text: The One-Liner — make.fun entry v3.

Writes the one-line entry to /output/entry.txt, falling back to
output/entry.txt (relative to the working directory) when /output
is not writable.
"""

import os

ENTRY = (
    "I texted the plumber 'come quick, it's leaking' "
    "and sent it to Pastor Mike. He brought towels."
)


def write_entry():
    # Guard the bounty gate: one line, at most 120 characters.
    if "\n" in ENTRY or len(ENTRY) > 120:
        raise ValueError(f"entry breaks the gate: {len(ENTRY)} chars")
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {len(ENTRY)} chars / {len(ENTRY.encode('utf-8'))} bytes to {path}")
    print(ENTRY)
