"""Lost to the Calendar.

A one-sentence New Year's Day out-of-office reply.

The joke is built around the auto-reply moment itself rather than the
usual champagne or party material: the auto-reply is treated as a
small employee who tried to negotiate with the calendar, lost that
negotiation, and is now cheerfully handing the sender's email over
to a future version of its owner.  The specific return time,
9 a.m. on 2 January, makes the handover feel like a real office
deadline instead of a vague holiday greeting, and the final phrase
lands the twist on that future person rather than on the holiday.
"""

import os


# The entry text: exactly one sentence, comfortably inside the
# 1-to-280-character gate, and written as a genuine auto-reply.
ENTRY = (
    "Out of office for New Year's Day: this auto-reply lost its "
    "negotiation with the calendar, so your email is now legally a "
    "problem for whoever I become at 9 a.m. on 2 January."
)


def output_path():
    """Return where the grader expects entry.txt to be written."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_entry(text):
    """Guard the gate locally: one line, 1 to 280 characters."""
    assert 1 <= len(text) <= 280, len(text)
    assert "\n" not in text
    assert text.endswith(".")
    return text


def main():
    check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
