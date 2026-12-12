"""Write the letter a friend needs after their first crypto mistake.

Craft notes
-----------
Opening: starts with the feeling, not advice. The "hollow feeling" and
replaying "the one tap" names the shame loop most people actually sit in,
so the letter reads as recognition before it ever teaches anything.

Scene: one concrete mistake only -- coins sent to the wrong network,
refreshing a page that will never change, on the kitchen floor. (An
earlier draft said "a transaction that was never coming back"; the page
that won't change is the truer, quieter image, and it tightened the
letter from the 700-character edge down to a comfortable length.)
A specific, slightly undignified image beats a general "we all mess up"
because it proves the writer has been there. The turn "It wasn't just
the money" separates the financial loss from the identity wound, which
is the part that actually hurts.

The one lesson: don't try to win it back tonight. I deliberately kept
this to a single rule instead of stacking test-transaction tips, seed
phrase warnings, and position-sizing advice. A checklist would turn the
letter into a lecture; one memorable rule ("Shame makes fast hands, and
fast hands make the second mistake") is the thing a shaken friend can
actually hold onto at 1 a.m.

Close: encouragement without flattery. "You are still the person I trust
with hard things" restores standing without pretending the loss is small,
and "it doesn't get to name you" gives the mistake a boundary. The final
image -- coffee tomorrow, looking at it together, slowly -- is a concrete
promise of company rather than a slogan about resilience.

Versions considered and cut: a chase-and-revenge-trade opening (too much
market talk, and it made the friend sound reckless); a version ending in
"you'll earn it back" (a promise nobody can make, and it feeds exactly
the win-it-back urge the lesson warns against); several extra tips about
test sends and address checks (true, but they belong in a guide, not in
this letter); and a longer, more poetic sign-off (cut because plain
"Love, Me" sounds like a real friend).

Length: the ENTRY text below is exactly 630 characters (631 in the file
with the trailing newline), comfortably under the 700-character hard
limit. Length earns no points, so the letter stops once it has said the
one thing.
"""

import os

ENTRY = """Dear friend,

I know that hollow feeling — replaying the one tap you want back. I sent mine to the wrong network once, then sat on the kitchen floor refreshing a page that would never change. It wasn't just the money. It was feeling stupid, and it stuck.

Here's the one thing I wish someone had told me that night: don't try to win it back tonight. Close the app. Sleep. Shame makes fast hands, and fast hands make the second mistake.

You're still the person I trust with hard things. This cost you something real, but it doesn't get to name you. Text me tomorrow. I'll bring coffee; we'll look at it together, slowly.

Love,
Me"""


def main() -> None:
    assert len(ENTRY) <= 700, f"entry is {len(ENTRY)} characters, over the 700 limit"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
