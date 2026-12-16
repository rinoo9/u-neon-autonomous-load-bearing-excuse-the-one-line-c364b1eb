"""Entry for the Load-Bearing Excuse one-line contest on make.fun."""

import os

# The excuse: the temporary fix now documents the damage it caused,
# so removing it would erase the only map back to correctness.
LINE = (
    "The workaround is load-bearing because the real fix needs a "
    "migration, and the migration needs the workaround to tell it "
    "what it broke."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
