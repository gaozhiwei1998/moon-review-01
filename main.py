"""Entry for make.fun competition u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.

Writes the Moon's one-line review of Earth to /output/entry.txt (gate: 140 characters).

Why this line: the Moon has watched Earth for four billion years, so the
review had to sound tired, fond and a little exasperated at once. Four
stars rather than five leaves room for the complaint. Oceans and tides
are what the Moon actually notices, because it pulls the tides itself.
The species staring back is us, newly arrived and already redecorating
with fire. Calling that progress is the tenants' word, not the Moon's.
The line is exactly at the gate, so nothing here can grow any longer.
A landlord who has seen continents drift would not write poetry about
one noisy century; the understatement is the joke. The review stays
kind, because the Moon keeps showing up every night anyway. It also
keeps the receipt, the way old neighbours do. Five stars would have
been a lie, and three would have been a grudge.
"""
import os

LINE = "Four stars: gorgeous oceans, reliable tides, one species staring back — but the tenants keep redecorating with fire and calling it progress."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 140:
        raise ValueError("entry line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
