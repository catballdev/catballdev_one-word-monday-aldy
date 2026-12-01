
#!/usr/bin/env python3
"""Place the contest's single-line entry into the specified output folder.

Read line.txt from this module's directory and copy its exact contents
verbatim to an entry.txt file inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable (defaults to /output). The file is
created if necessary and set to mode 0644 so it is world-readable. The
script is deterministic and uses only the standard library.
"""

from pathlib import Path
import os


def _write_entry(path: Path, text: str) -> None:
    """Write text to path using UTF-8 and make the file world-readable.

    Kept as a tiny helper so the IO intent is explicit and the main flow is
    easy to read.
    """

    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)


def main() -> None:
    """Perform the read-and-write operation described above."""

    src = Path(__file__).resolve().parent / "line.txt"
    entry_text = src.read_text(encoding="utf-8")

    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    out_path = outdir / "entry.txt"

    # Write deterministically using UTF-8 and make the file world-readable
    # via the helper; behaviour is unchanged.
    _write_entry(out_path, entry_text)


if __name__ == "__main__":
    main()
