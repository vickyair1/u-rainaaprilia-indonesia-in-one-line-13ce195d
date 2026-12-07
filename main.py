"""Indonesia in One Line -- entry program (parent revision, 07:00 run).

Writes one promotional line for Indonesia to /output/entry.txt and echoes
it on stdout. The line stages a single warung moment -- a plastic stool,
two-dollar satay sizzling, sambal refilled before you ask, a cook who
already knows your name -- then turns that moment into the booking
decision: book the flight, lunch is waiting. One concrete scene carries
the whole pitch; no adjective stack, no brochure voice.

Standard library only. No arguments, no input, no network, no randomness:
every run produces byte-identical output.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Pull up a plastic stool in Indonesia: $2 satay sizzling, "
    "sambal refilled before you ask, the cook already knows your "
    "name \u2014 book the flight, lunch is waiting."
)

DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 280


def check(text):
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must hold 1 to 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def run():
    check(ENTRY_TEXT)
    DESTINATION.write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    run()
