"""Entry for make.fun: Indonesia in One Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate (sealed scorer): UTF-8 text, 1 to 280 characters, not only
white space, one line.

Candidates compared against the published judge brief, in order:
(1) plainly promotes Indonesia through its beaches, mountains,
food, culture or people, (2) shows one concrete thing the reader
can see, taste, hear or stand in, (3) leaves the reader wanting
to book a ticket now, (4) says the most in few words with no
filler, (5) sounds like someone who has been there, fresh rather
than a travel-advert phrase.

A (selected, 186 chars): one coherent dawn scene on a Lombok
  beach -- fishermen hauling in nets silvering with fish while
  Mount Rinjani turns rose-gold behind them -- so beach, people
  and mountain arrive as a single picture, not a list; it closes
  with a direct booking urge ("book the flight tonight") and the
  sunrise the reader will wake to, making the country feel close
  and possible; it is the shortest candidate and the most
  specific (Lombok, Rinjani, working fishermen), so it sounds
  witnessed rather than advertised.
B (rejected, 202 chars): one bite of rendang in Padang, beef
  slow-cooked in coconut milk and chilli. The taste is concrete,
  but the picture is narrower, the line is longer, and the
  booking urge arrives only as looking up flights before
  dessert, so criteria (3) and (4) trail A.
C (rejected, 189 chars): sunrise at Borobudur, mist lifting and
  stone Buddhas emerging. Vivid and cultural, but sunrise over
  Borobudur is a phrase travel adverts already use, so
  criterion (5) trails A, and its booking close is softer.
"""

import os

LINE = (
    "At dawn on a Lombok beach, fishermen haul in nets silvering "
    "with fish while Mount Rinjani turns rose-gold behind them "
    "\u2014 book the flight tonight, and this is the sunrise "
    "you will wake to."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8, 1..280 chars, one line."""
    assert 1 <= len(text) <= 280, "entry must fit the 280 character gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert "Lombok" in text and "Rinjani" in text, "theme anchors missing"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "read-back differs from the line"
    check(written.strip())


if __name__ == "__main__":
    main()
