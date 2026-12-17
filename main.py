"""Umbrella excuse entry program.

Twenty-four candidate excuses were drafted and judged against the kit
brief in order: the umbrella's own voice giving its excuse for
vanishing in the rain, funny on first read with a sharp twist, more
concrete umbrella-specific detail, quotable and original. Stock wind
fear, broken ribs, and borrowed-forever lines were thrown out early
because the brief itself suggests them. The winner flips the premise:
the umbrella never left, its owner took an identical black umbrella
from the cafe stand, and the last two words carry the insult.
"""

LINE = "I did not vanish: at the cafe stand you took an identical black umbrella with better posture, and honestly, we both traded up."
LIMIT = 280


def deliver(text):
    assert 1 <= len(text) <= LIMIT, "line outside the character gate"
    assert "\n" not in text, "line must stay on one line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(text)
    except OSError:
        pass
    print(text)


deliver(LINE)
