"""Passwords Under the Mat.

One sentence, at most 25 words, explaining cybersecurity to a grandma:
the job is locking digital doors, and the daily battle is persuading
coworkers not to leave the keys where any passer-by would look first.
"""

import os

# The sentence is assembled from three beats so the joke lands in order:
# who is being addressed, what the job actually is, and the punchline.
OPENING = "Grandma, I work in cybersecurity:"
DUTY = "I lock the company's digital doors,"
PUNCHLINE = "then beg coworkers not to leave passwords under the mat."


def compose_line():
    """Join the three beats into the single entry sentence."""
    return " ".join((OPENING, DUTY, PUNCHLINE))


def audit_line(line):
    """Measure the line against every limit the brief sets."""
    return {
        "words": len(line.split()),
        "characters": len(line),
        "sentences": line.count("."),
        "ends_with_full_stop": line.endswith("."),
        "single_line": "\n" not in line.strip(),
    }


def check_line(line):
    """Refuse anything that breaks the one-sentence, 25-word brief."""
    audit = audit_line(line)
    if not 1 <= audit["words"] <= 25:
        raise ValueError(f"entry must be 1-25 words, got {audit['words']}")
    if not 1 <= audit["characters"] <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {audit['characters']}"
        )
    if audit["sentences"] != 1 or not audit["ends_with_full_stop"]:
        raise ValueError("entry must be exactly one sentence")
    if not audit["single_line"]:
        raise ValueError("entry must fit on one line")
    if "cybersecurity" not in line or "Grandma" not in line:
        raise ValueError("entry must name the job and address grandma")
    return line


def write_entry(line, destination="/output/entry.txt"):
    """Write the line straight to the grader's file, world-readable."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(destination, 0o644)
    return destination


def main():
    line = check_line(compose_line())
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
