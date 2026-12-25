"""Write the robot's one-line mince pie excuse to /output/entry.txt."""

import os

LINE = (
    "Apologies: my 6 a.m. crumb-scan flagged the last pie as a choking "
    "hazard for excited children, so I removed it via the only disposal "
    "unit awake \u2014 me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
