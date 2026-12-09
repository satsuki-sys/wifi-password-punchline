#!/usr/bin/env python3
"""Write one single-line comedy joke about Wi-Fi passwords to /output/entry.txt."""

import os

JOKE = "The router asked me for the Wi-Fi password — it forgot its own."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
