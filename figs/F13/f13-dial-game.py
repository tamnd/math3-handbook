"""F13, Chapter 7, fig:dial-game. The implication as a game with four moves.
"""

from mhb.figlib import FULL, figure, tint

MOVES = [("right", r"u", "I claim $A$. My witness is $u$."),
         ("left", r"V u", "Then $B$ holds, with the witness $V u$."),
         ("right", r"y", "I attack $V u$ with the challenge $y$."),
         ("left", r"X u y", "Then I attack your $u$ with $X u y$.")]
assert [d for d, _, _ in MOVES] == ["right", "left", "right", "left"]

HI = 2.3
ALT = ("Two columns with the titles opponent, on the left, and you, on the right, and four arrows between them from top to bottom. "
       "Arrow 1 goes from the opponent to you, with u: I claim A, my witness is u. Arrow 2 goes back, with V u: then B "
       "holds, with the witness V u. Arrow 3 goes to you, with y: I attack V u with the challenge y. Arrow 4 goes back, with X u y: "
       "then I attack your u with X u y. At the bottom a shaded box has the words: you win if u fails at X u y or V u holds at y.")


@figure("f13-dial-game", size=(FULL, HI), alt=ALT)
def game(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    a, b = 4.95, 8.2
    c.text((a, H - 0.25), "opponent", pos="left", size="small", color="accent", gap=0)
    c.text((b, H - 0.25), "you", pos="right", size="small", color="accent", gap=0)
    for x in (a, b):
        c.segment((x, 1.05), (x, H - 0.55), color="muted", width=0.6)
    for i, (way, tex, words) in enumerate(MOVES):
        y = H - 1.15 - 0.83 * i
        p, q = ((a + 0.08, y), (b - 0.08, y)) if way == "right" else ((b - 0.08, y), (a + 0.08, y))
        c.arrow(p, q, width=0.9, color="ink")
        c.label(((a + b) / 2, y + 0.24), tex, pos="center", size="small")
        if way == "right":
            c.text((a - 0.15, y), words, pos="left", size="footnotesize", gap=0)
        else:
            c.text((b + 0.15, y), words, pos="right", size="footnotesize", gap=0)
    c.rounded_rect(1.6, 0.05, W - 1.6, 0.7, 0.12, fill=tint("accent", 0.85), color="accent", width=0.6)
    c.text((W / 2, 0.37), "You win if $u$ fails at $X u y$ or $V u$ holds at $y$.", size="small")
