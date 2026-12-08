"""Write one GPS joke line to /output/entry.txt (stdlib only, deterministic)."""

import os

JOKE = (
    "In 400 feet, turn left at the abandoned gas station, "
    "then right at the cow. Congratulations, you have arrived "
    "at the scenic route. Population: us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
