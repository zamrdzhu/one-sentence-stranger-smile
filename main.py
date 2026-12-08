"""One sentence that makes a stranger smile.

Writes exactly one sentence — no trailing newline — to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). Standard library
only, no network access, no files read: the sentence is a constant
in this file. The 280-character gate is checked on every run so an
over-long edit can never slip through silently.
"""

import os
import sys

# The turn: a stranger somewhere has already been chosen — by a dog
# who has never met them. Warmth first (you are already someone's
# favourite), wit second (the dog decided, not you), and the payoff
# lands as a verdict on the whole day. Exactly one sentence: a single
# period at the end, no links, no addresses, nothing else.
SENTENCE = (
    "Somewhere out there is a dog who has never met you and already "
    "decided you're its favorite person, so today is officially a "
    "good day."
)

MAX_CHARS = 280


def resolve_output_dir() -> str:
    """Output dir: $OUTPUT_DIR, defaulting to /output.

    A relative override is resolved against this script's directory,
    so local runs land next to the repo instead of the cwd.
    """
    raw = os.environ.get("OUTPUT_DIR", "/output")
    if os.path.isabs(raw):
        return raw
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(script_dir, raw))


def main() -> int:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        print(
            f"error: sentence is {len(SENTENCE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
