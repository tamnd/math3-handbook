"""S8, Chapter 11, fig:pzr-hands, fig:pzr-trick, fig:pzr-two, fig:pzr-three and fig:pzr-track.

fig:pzr-hands: 2, 3, 4 and 5 people, each pair joined by a line for a handshake: 1, 3, 6 and 10 lines.
fig:pzr-trick: the trick "add 5, double, take away 4, halve, take away your number" with a box for the secret number
n and dots for the ones, and the same steps for Kim's number 7.
fig:pzr-two: the towers of Hanoi with 2 discs, solved in 3 moves.
fig:pzr-three: 3 discs: move the top 2 to peg B (3 moves), the big disc to C (1 move), and the top 2 onto it (3 moves).
fig:pzr-track: the numbers 1 to 21; the winning numbers 1, 5, 9, 13, 17 and 21 are filled, 4 apart.

Method: the handshake lines are drawn by a loop over the pairs and counted; the trick and the towers are played step
by step, and check() tests each result against the text. tower() stops on a large disc over a small one.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid, number_track

from s8kit_pzr import check, hidden, people, tower


ALT_PZR_HANDS = ("Four panels of round counters for people, with a straight line joining every pair. (a) 2 people, "
                 "1 line. (b) 3 people in a triangle, 3 lines. (c) 4 people in a diamond, 6 lines including both "
                 "diagonals. (d) 5 people in a pentagon, 10 lines making a star inside.")


@figure("s8-pzr-hands", size=(FULL, 1.5), panels=4, alt=ALT_PZR_HANDS)
def hands(*cv):
    for c, n in zip(cv, (2, 3, 4, 5)):
        kid(c, "normalsize")
        got = people(c, n, r=0.6)
        check("handshakes", got, n * (n - 1) // 2)
        c.caption = f"{n} people: {got}"


STEPS = [("Think of a number.", 1, 0, "n", lambda v: v),
         ("Add 5.", 1, 5, "n + 5", lambda v: v + 5),
         ("Double it.", 2, 10, r"2 \times n + 10", lambda v: 2 * v),
         ("Take away 4.", 2, 6, r"2 \times n + 6", lambda v: v - 4),
         ("Halve it.", 1, 3, "n + 3", lambda v: v // 2),
         ("Take away your number.", 0, 3, "3", None)]


ALT_PZR_TRICK = ("A table of six steps, showing boxes n and dots, a letter form, and Kim's 7. Think of a number: 1 "
                 "box, n, 7. Add 5: 1 box, 5 dots, n + 5, 12. Double it: 2 boxes, 10 dots, 2 times n + 10, 24. Take "
                 "away 4: 2 boxes, 6 dots, 2 times n + 6, 20. Halve it: 1 box, 3 dots, n + 3, 10. Take away your "
                 "number: 3 dots, 3, 3.")


@figure("s8-pzr-trick", size=(FULL, 2.9), alt=ALT_PZR_TRICK)
def trick(c):
    kid(c, "normalsize")
    s, dy = 0.36, 0.5
    v, seen = 7, []
    for k, (words, boxes, ones, expr, f) in enumerate(STEPS):
        y = -k * dy
        v = f(v) if f else v - 7
        seen.append(v)
        c.text((0, y + s / 2), words, pos="right")
        x = 3.6
        for _ in range(boxes):
            hidden(c, (x, y), s=s)
            x += s + 0.1
        for i in range(ones):
            c.circle((x + 0.12 + 0.22 * i + 0.12 * (i // 5), y + s / 2), 0.09, color="ink", width=0.5,
                     fill=tint("series2", 0.4))
        c.label((7.6, y + s / 2), expr, pos="right")
        c.label((11.0, y + s / 2), str(v), pos="center")
    check("Kim", seen, [7, 12, 24, 20, 10, 3])
    c.text((3.6, s + 0.25), "the secret number in a box", pos="right", size="footnotesize")
    c.text((7.6, s + 0.25), "with a letter", pos="right", size="footnotesize")
    c.text((11.0, s + 0.25), "Kim: 7", pos="center", size="footnotesize")


def play(pegs, moves):
    pegs = [list(p) for p in pegs]
    out = []
    for i, j in moves:
        pegs[j].append(pegs[i].pop())
        out.append([list(p) for p in pegs])
    return out


ALT_PZR_TWO = ("Four panels, each with three pegs A, B and C on a base. (a) Start: a small disc on a big disc on "
               "peg A. (b) Move 1: the big disc on A, the small disc on B. (c) Move 2: the small disc on B, the big "
               "disc on C. (d) Move 3: both discs on C, the small one on top.")


@figure("s8-pzr-two", size=(FULL, 1.25), panels=4, alt=ALT_PZR_TWO)
def two(*cv):
    states = [[[2, 1], [], []]] + play([[2, 1], [], []], [(0, 1), (0, 2), (1, 2)])
    check("end", states[-1], [[], [], [2, 1]])
    caps = ["start", "move 1", "move 2", "move 3"]
    for c, st, cap in zip(cv, states, caps):
        kid(c, "normalsize")
        tower(c, st, gap=0.85, unit=0.1, h=0.21, height=2)
        c.caption = cap


ALT_PZR_THREE = ("Four panels, each with pegs A, B and C and three discs: small, middle and big. (a) Start: all "
                 "three on A, smallest on top. (b) After 3 moves: the big disc on A, the middle and small discs on "
                 "B. (c) After 4 moves: the middle and small discs on B, the big disc on C. (d) After 7 moves: all "
                 "three on C.")


@figure("s8-pzr-three", size=(FULL, 1.35), panels=4, alt=ALT_PZR_THREE)
def three(*cv):
    start = [[3, 2, 1], [], []]
    moves = [(0, 2), (0, 1), (2, 1), (0, 2), (1, 0), (1, 2), (0, 2)]
    st = play(start, moves)
    check("top two on B", st[2], [[3], [2, 1], []])
    check("big on C", st[3], [[], [2, 1], [3]])
    check("end", st[6], [[], [], [3, 2, 1]])
    for c, s, cap in zip(cv, [start, st[2], st[3], st[6]], ["start", "after 3 moves", "after 4 moves",
                                                            "after 7 moves"]):
        kid(c, "normalsize")
        tower(c, s, gap=0.85, unit=0.08, h=0.19, height=3)
        c.caption = cap


ALT_PZR_TRACK = ("A row of 21 boxes numbered 1 to 21. Boxes 1, 5, 9, 13, 17 and 21 are shaded, and curved arrows "
                 "marked +4 jump from each shaded box to the next.")


@figure("s8-pzr-track", size=(FULL, 0.95), alt=ALT_PZR_TRACK)
def track(c):
    kid(c, "normalsize")
    win = [n for n in range(1, 22) if n % 4 == 1]
    check("winning numbers", win, [1, 5, 9, 13, 17, 21])
    cell = 0.6
    at = number_track(c, 1, 21, cell=cell, marked=win, color="series1", size="footnotesize")
    for a, b in zip(win, win[1:]):
        p, q = at[a], at[b]
        mid = ((p[0] + q[0]) / 2, p[1] + 0.75)
        pts = [(p[0] + (q[0] - p[0]) * t, p[1] + 0.3 + 0.45 * 4 * t * (1 - t)) for t in [k / 20 for k in range(21)]]
        c.path(pts, color="series2", width=0.9, arrow="->")
        c.label(mid, "+4", pos="above", size="footnotesize", color="series2", gap=0.5)
