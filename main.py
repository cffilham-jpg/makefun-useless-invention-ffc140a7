"""Write and validate one deterministic useless-invention pitch.
The sponge turns its everyday purpose into one concrete, deadpan failure.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "The Waterproof Sponge: repels the water it was hired to absorb."
CHAR_LIMIT = 200


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-useless-invention-ffc140a7-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt differs from the selected pitch")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain between 1 and 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt contains a forbidden line break")
    if text.endswith("\n"):
        raise ValueError("entry.txt ends with a forbidden newline")
    if text != text.strip():
        raise ValueError("entry.txt contains leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
