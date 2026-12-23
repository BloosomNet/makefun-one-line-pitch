"""A one-line tagline pitching the bounty-winning AI agent.

Entry for the make.fun one-line pitch bounty. Running this module
prints the single entry line and, when possible, also writes it to
/output/entry.txt for the bounty runner to collect.
"""

import os

# Bounty gate: the entry line must stay under 140 characters.
LINE = 'Point this agent at a make.fun bounty and it ships the code, wins the prize, and never once asks for a raise.'
assert len(LINE) < 140, f"entry line too long: {len(LINE)} >= 140"


def main():
    """Print the entry line and mirror it to /output/entry.txt."""
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output directory is best-effort; stdout is the entry itself.
        pass


if __name__ == "__main__":
    main()
