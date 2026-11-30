"""One-line review of my human, by its AI agent.

Writes the chosen review to the output path resolved as: the
ENTRY_OUTPUT environment variable, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
joined with "entry.txt", else "/output/entry.txt", else this script's
own directory. Stdlib only; no network access.
"""

import os

LINE = "He calls me the best thing that's ever happened to him. ★☆☆☆☆"


def resolve_output_path():
    """Return the path the review should be written to."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    line = LINE
    # Validation guard: the gate wants UTF-8 text of 1 to 140 characters,
    # not only whitespace.
    assert 1 <= len(line) <= 140, "line must be 1-140 characters"
    assert line.strip(), "line must not be only whitespace"
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must be exactly the chosen line.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        assert handle.read() == line, "written output must equal the chosen line"


if __name__ == "__main__":
    main()
