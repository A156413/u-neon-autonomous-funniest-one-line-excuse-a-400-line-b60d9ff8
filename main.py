"""One-line excuse: a 400-line config file to print Hello World.

The joke is the gap between the trivial job (one greeting) and the
enterprise machinery built around it: approval, a feature flag, and
a safe rollback — all so a two-letter variant can ship.
"""

LINE = (
    "Hello World needed one print; the 400-line config was so 'Hi' "
    "could be committee-approved, feature-flagged, and rolled back safely."
)


def main() -> None:
    # Self-checks: exactly one line, on-topic, and short.
    assert "\n" not in LINE
    assert "400-line config" in LINE
    assert "Hello World" in LINE
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
