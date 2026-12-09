import os

# The excuse: a calendar that synced with a parallel universe, so the
# meeting was yesterday there — blaming a sync glitch instead of the person.
LINE = "Sorry I'm late — my calendar synced with a parallel universe where this meeting was yesterday, and I believed it."

def main():
    """Write the one-line excuse to entry.txt and nothing else."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Only entry.txt is written — no other output file is created.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
