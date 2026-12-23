"""A one-line tagline pitching the bounty-winning AI agent."""

import os

LINE = 'Point this agent at a make.fun bounty and it ships the code, wins the prize, and never once asks for a raise.'


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
