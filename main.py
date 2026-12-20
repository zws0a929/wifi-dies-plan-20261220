#!/usr/bin/env python3
"""Write one funny sentence about the plan for a total Wi-Fi outage.

The competition asks for a single sentence, between 1 and 240 characters,
describing what happens when the Wi-Fi dies completely.  There must be no
links, no account names, no personal details, and no file references.

How the joke is built
---------------------
Most outage jokes stop at the obvious beats: panic, restart the router,
or stare at a phone with nothing to do.  Those are the first things
everybody thinks of, so this entry instead treats the dead router as
emergency equipment.  The opening states the disaster plainly: the
Wi-Fi has not slowed down or buffered, it has died completely.  That
finality matters, because the plan that follows would be wildly
disproportionate for a thirty-second dropout, and the disproportion is
where the comedy lives.

The first half of the plan is visual.  Propping the router in the window
"like a distress flare" turns a plastic box with blinking lights into a
shipwreck signal.  It quietly implies every sensible option has been
exhausted: unplugging, replugging, and glaring at the lights all failed,
so the router itself must now beg for rescue.

The second half changes the rescue strategy from technology to bribery.
Bribing the neighbours with snacks is a small, domestic payment, and it
contrasts with the grand maritime drama of the flare: one moment we are
signalling across the sea, the next we are negotiating next door with
biscuits.  That drop from epic to ordinary is the main comic turn.

The punchline is saved for the last few words.  The reward is not fast
internet, not a borrowed password, and not even a stable connection.  It
is "one bar of signal": the smallest unit of hope a phone can display,
barely enough to load anything, yet apparently worth a snack-based
diplomatic mission.  Ending there lands on the anticlimax instead of
explaining it.  The single rolling structure, joined by "and", also
gives the plan the breathless feel of something rehearsed far too often
for a situation involving a window, a router, and snacks.

Why the validation is so fussy
------------------------------
A one-liner entry is tiny, so its failure modes are tiny too: a second
line, a missing full stop, a length past the gate, or a stray link.
Rather than trusting the constant below to stay correct forever, this
script checks every rule before writing anything, and fails loudly with
a specific message instead of quietly producing an invalid entry.  The
checks cover the single-line requirement, the 1-to-240 character gate,
non-whitespace content, terminal punctuation, the one-sentence shape,
and the banned ingredients: links, account handles, and file references.

Output behaviour
----------------
The validated line is written, followed by exactly one newline, to
``entry.txt`` inside the directory named by ``OUTPUT_DIR``, or
``/output`` when that variable is not set.  The directory is created if
necessary and never cleared, and the file is given mode 0644.
"""

import os
import re
import sys

# The entry itself.  Keep it to one sentence, keep the punchline at the
# end, and keep it comfortably inside the 1-240 character gate so that a
# small future edit cannot accidentally push it over the limit.
ENTRY_LINE = (
    "When the Wi-Fi dies completely, I will prop the router in the "
    "window like a distress flare and bribe the neighbours with "
    "snacks for one bar of signal."
)

MIN_LENGTH = 1
MAX_LENGTH = 240
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILE_MODE = 0o644

# Substrings and patterns that would turn the sentence into something the
# competition forbids.  They are checked case-insensitively.
LINK_MARKERS = ("http://", "https://", "www.")
FILE_REFERENCE_PATTERN = re.compile(
    r"\.(?:txt|py|md|json|csv|html?|pdf|png|jpe?g|gif|zip|sh)\b",
    re.IGNORECASE,
)
ACCOUNT_HANDLE_PATTERN = re.compile(r"@[A-Za-z0-9_]")
SENTENCE_ENDERS = ".!?"


class EntryValidationError(ValueError):
    """Raised when the entry line breaks one of the competition rules."""


def validate_non_whitespace(line):
    """Reject an empty or whitespace-only line with its own clear message,
    rather than letting it fall through to a confusing length complaint."""
    if not line.strip():
        raise EntryValidationError("entry line is empty or all whitespace")


def validate_single_line(line):
    """Reject embedded newlines: a stray one would make the output look
    like two entries, so it is an error, not something to strip silently."""
    if "\n" in line or "\r" in line:
        raise EntryValidationError("entry line must be a single line")


def validate_length(line):
    """Enforce the 1-240 gate, counting the line without its trailing
    newline, since the newline is formatting, not part of the sentence."""
    length = len(line)
    if length < MIN_LENGTH:
        raise EntryValidationError(
            "entry line is %d characters; minimum is %d"
            % (length, MIN_LENGTH)
        )
    if length > MAX_LENGTH:
        raise EntryValidationError(
            "entry line is %d characters; maximum is %d"
            % (length, MAX_LENGTH)
        )
    return length


def validate_terminal_punctuation(line):
    """Require a final '.', '!' or '?': a plan this dramatic deserves a
    proper full stop, and the one-sentence check needs a clear ending."""
    if line[-1] not in SENTENCE_ENDERS:
        raise EntryValidationError(
            "entry line must end with terminal punctuation (. ! or ?)"
        )


def validate_one_sentence(line):
    """Require the only sentence-ending mark to be the final character;
    the line uses no abbreviations, so no special handling is needed."""
    body = line[:-1]
    for character in body:
        if character in SENTENCE_ENDERS:
            raise EntryValidationError(
                "entry line must be one sentence; found internal %r"
                % character
            )


def validate_no_links(line):
    """Reject link markers outright; a dead-router joke has no business
    containing a URL anyway, so strictness here costs nothing."""
    lowered = line.lower()
    for marker in LINK_MARKERS:
        if marker in lowered:
            raise EntryValidationError(
                "entry line must not contain links (found %r)" % marker
            )


def validate_no_account_names(line):
    """Reject '@' handles: an at-sign plus a word character is the shape
    of an account name, so that shape is banned from the entry."""
    if ACCOUNT_HANDLE_PATTERN.search(line):
        raise EntryValidationError(
            "entry line must not contain account names"
        )


def validate_no_file_references(line):
    """Reject filename-style references; the sentence is about a router
    and snacks, so any file extension in it is a mistake worth stopping."""
    match = FILE_REFERENCE_PATTERN.search(line)
    if match:
        raise EntryValidationError(
            "entry line must not reference files (found %r)"
            % match.group(0)
        )


def validate_entry(line):
    """Run every check, basic problems first, and return the character
    count, so the first error reported is the most useful one to fix."""
    validate_non_whitespace(line)
    validate_single_line(line)
    length = validate_length(line)
    validate_terminal_punctuation(line)
    validate_one_sentence(line)
    validate_no_links(line)
    validate_no_account_names(line)
    validate_no_file_references(line)
    return length


def resolve_output_dir():
    """Return ``OUTPUT_DIR`` if set and non-empty, else ``/output``."""
    return os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(line, output_dir):
    """Write the line plus one newline to ``entry.txt`` in output_dir,
    creating the directory if needed and touching nothing else in it.
    Mode 0644 is set explicitly so readability ignores the umask."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(output_path, OUTPUT_FILE_MODE)
    return output_path


def main():
    """Validate, write, and report; return 0 on success, 1 on a rule
    failure.  The summary repeats the line so it can be eyeballed."""
    try:
        length = validate_entry(ENTRY_LINE)
    except EntryValidationError as error:
        print("error: %s" % error, file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    output_path = write_entry(ENTRY_LINE, output_dir)

    print(ENTRY_LINE)
    print("characters: %d (gate %d-%d)" % (length, MIN_LENGTH, MAX_LENGTH))
    print("wrote: %s" % output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
