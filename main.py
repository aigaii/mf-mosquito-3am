"""The Mosquito That Found You at 3 A.M.: One Line.

Candidates drafted in-session from different angles (each names a
specific time, a place in the room, and the bite spot):
1. Earlobe as doorbell:
   "3:07 a.m., behind your headboard: your left earlobe was the only doorbell I could reach." (88)
2. Restaurant review:
   "3:12 a.m. Five stars: the ankle sticking out from under your duvet. Table for one, no wait." (91)
3. Ceiling-fan express lane:
   "3:04 a.m. I circled your ceiling fan twice, then took the express lane to your right elbow." (91)
4. Heist past the pillow:
   "3:09 a.m. Security was one snore. I slipped past the pillow and emptied your left wrist." (88)
5. Blanket-hog partner:
   "3:15 a.m. Your partner got the blanket, I got the calf hanging off the mattress. Fair trade." (92)
6. Curtain-rod lookout:
   "3:02 a.m. From the curtain rod I watched you kick the sheet off. Thanks, the thigh was perfect." (95)
7. Swatted, rerouted to the ankle:
   "3:11 a.m. I tried your forehead, you swatted in your sleep, so the ankle by the bedpost it was." (95)
8. Foot as welcome mat:
   "3:06 a.m. Nice of you to leave one foot outside the blanket like a welcome mat. Bit the toe." (92)
9. Fan turbulence landing:
   "3:13 a.m. The fan made landing hard, so I parked on your shoulder blade and drank in turbulence." (96)
10. Heel never got the memo:
    "3:08 a.m. You hid under the duvet; your heel by the bedside rug never got the memo." (83)
11. Alarm-clock wake-up bill:
    "3:05 a.m. I read your alarm clock over your shoulder, then billed your neck for the wake-up call." (97)
12. Room service forearm:
    "3:10 a.m. Room service: one warm forearm on the pillow, delivered exactly when you rolled over." (95)

Comparison against the judge criteria (originality that could not be
templated onto another night, concrete specificity in time, room
detail and bite, a real laugh; all three named, at most 100 chars):
- 2's five-star review is the angle everyone reaches for first, and
  12's room service is close behind. 3 and 9 share the fan premise;
  9's turbulence is funnier but the shoulder blade is a vaguer bite.
  1's doorbell earlobe is specific but the joke is only the metaphor.
  4, 6, 7, 10 and 11 are strong runners-up: each has a real scene,
  but the laugh sits in one stock beat (heist, memo, wake-up bill).
- 5 is the most relatable (blanket-hog partner, calf off the
  mattress) and 8 the most visual: one foot left outside the blanket
  is a thing every sleeper does, "welcome mat" turns it into an
  invitation the mosquito merely accepted, and the toe is the most
  specific, petty bite spot on the list. 8 wins on originality plus
  specificity; it just needs the gratitude made explicit and the toe
  narrowed down.

Revision 1 of the winner (explicit thanks, big toe):
"3:06 a.m. Thanks for leaving one foot outside the blanket like a welcome mat. Bit the big toe." (94)

Revision 2 (final, after re-checking): the three required specifics
are all present and concrete (3:06 a.m.; one foot outside the
blanket; the big toe), the mosquito speaks as a guest who accepted
an invitation rather than a generic pest, and at 94 characters it
stays well inside the limit, so revision 1 stands as the final line.
"""

import os
from pathlib import Path

TEXT = (
    "3:06 a.m. Thanks for leaving one foot outside the blanket "
    "like a welcome mat. Bit the big toe."
)
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    assert "\n" not in TEXT and "\r" not in TEXT, "line must be a single line"
    assert 1 <= len(TEXT) <= 100, f"line must be 1-100 characters, got {len(TEXT)}"
    assert TEXT == TEXT.strip(), "line must have no surrounding whitespace"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == TEXT, "read-back does not match the entry line"
    print(f"wrote {len(TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
