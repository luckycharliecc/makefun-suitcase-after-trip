"""Suitcase after the trip, one line, 160 characters — make.fun entry.

The suitcase speaks first person and opens with the owner's guilty
act at a named time: sat on it at 5:40 to force the zip. Inside are
three coats for Lailaizi, 1.75 kg Maltese — the one legible memory
detail, rotated in after Mili. The second time is the neglect: nine
days unopened by the door. The flip lands last and nothing after it
explains the joke.
"""
import os


def get_line():
    opening = "You sat on me at 5:40 to zip in three coats for Lailaizi, 1.75 kg Maltese, then left me by the door nine days."
    # Revision: "by the door" is the suitcase-only grievance; the
    # unopened days stay implied and the last sentence is the sentence.
    flip = "She wore none."
    return f"{opening} {flip}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
