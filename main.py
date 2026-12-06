"""One Line Only: The Late-for-Work Excuse Contest.

Writes one hand-written excuse line to entry.txt in the output
directory. The gate requires UTF-8 text of 1 to 120 characters,
so the line is checked here before anything is written.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — I got stuck in the lift with a job applicant who interviewed me for forty minutes."

MAX_CHARS = 120


def main() -> None:
    length = len(LINE)
    if not 1 <= length <= MAX_CHARS:
        raise SystemExit(f"entry is {length} chars, must be 1-{MAX_CHARS}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Mode 0644 on the file itself only; the output directory is never
    # chmodded (chmod on /output raises EPERM in the grader sandbox).
    # This also fixes the mode when the caller's umask would narrow it.
    os.chmod(target, 0o644)
    print(f"wrote {target} ({length} chars)")


if __name__ == "__main__":
    main()
