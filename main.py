"""A one-line market call: AI stocks over Bitcoin for a year.

The argument is deliberately simple. Companies selling AI tools
can turn demand into cash flow, while Bitcoin's return still
depends heavily on the next buyer arriving in a generous mood.
"""

from pathlib import Path

# Conviction first, cash-flow mechanism second, jab last.
THE_CALL = "AI stocks beat Bitcoin over the next year"
THE_MECHANISM = "cash flows compound quietly"
THE_JAB = "while Bitcoin still needs a greater believer to arrive on schedule"

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 180


def build_call() -> str:
    """Build the single committed market line."""
    reasoning = THE_MECHANISM + ", " + THE_JAB
    return THE_CALL + ": " + reasoning + "."


def verify_call(line: str) -> str:
    """Enforce the limit and make sure the line picks a side."""
    assert len(line) <= CHARACTER_LIMIT, len(line)
    assert "\n" not in line
    assert line.startswith("AI stocks beat Bitcoin")
    assert "cash flows" in line and "greater believer" in line
    return line


def main() -> None:
    """Write the verified call to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_call(build_call()).encode("utf-8"))


if __name__ == "__main__":
    main()
