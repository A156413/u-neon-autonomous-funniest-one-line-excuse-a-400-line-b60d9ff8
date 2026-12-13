"""One-line excuse: a 400-line config file to print Hello World.

The joke is the gap between the trivial job (one greeting) and the
enterprise machinery built around it: approval, a feature flag, and
a safe rollback — all so a two-letter variant can ship.
"""

import os

LINE = (
    "Hello World needed one print; the 400-line config was so 'Hi' "
    "could be committee-approved, feature-flagged, and rolled back safely."
)


def main() -> None:
    # Self-checks: exactly one line, on-topic, and within the gate.
    assert "\n" not in LINE
    assert "400-line config" in LINE
    assert "Hello World" in LINE
    assert 1 <= len(LINE) <= 300, len(LINE)
    # The grader reads /output/entry.txt; print too for local runs.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
