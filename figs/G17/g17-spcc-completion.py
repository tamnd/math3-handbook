"""G17, Chapter 11, fig:spcc-completion.

Two squares with six vertices for the path a, b, c. The program closes the longest paths of each letter as in the proof of the
theorem. It checks that the result is a permutation for each letter and that all four corners of each pair of joined letters
close up.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

PLACE = {0: (0, 0), 1: (1, 0), 2: (2, 0), 5: (0, 1), 4: (1, 1), 3: (2, 1)}
OLD = {"a": {0: 1, 5: 4}, "b": {0: 5, 1: 4, 2: 3}, "c": {1: 2, 4: 3}}
JOINED = ["ab", "bc"]
COLOR = {"a": "series1", "b": "series2", "c": "series3"}
NEW, TAU = {}, {}
for letter, step in OLD.items():
    NEW[letter] = {}
    for v in PLACE:
        if v not in step.values():        # v is the start of a longest path
            w = v
            while w in step:
                w = step[w]
            NEW[letter][w] = v
    TAU[letter] = step | NEW[letter]
    assert sorted(TAU[letter]) == sorted(TAU[letter].values()) == list(range(6))
assert all(TAU[x][TAU[y][v]] == TAU[y][TAU[x][v]] for x, y in JOINED for v in PLACE)
assert TAU == {"a": {0: 1, 1: 0, 4: 5, 5: 4, 2: 2, 3: 3}, "b": {0: 5, 5: 0, 1: 4, 4: 1, 2: 3, 3: 2},
               "c": {1: 2, 2: 1, 3: 4, 4: 3, 0: 0, 5: 5}}
assert sum(map(len, OLD.values())) == 7 and sum(map(len, NEW.values())) == 11
ALT = ("Left: two squares side by side with the vertices 0, 1, 2 below and 5, 4, 3 above. The letter a runs from 0 to 1 and "
       "from 5 to 4, the letter c from 1 to 2 and from 4 to 3, and b runs up three times. Then one picture for each letter. "
       "For a there are dashed arrows back from 1 to 0 and from 4 to 5, and loops at 2 and 3. For b there are three dashed "
       "arrows down. For c there are dashed arrows back from 2 to 1 and from 3 to 4, and loops at 0 and 5.")


def short(p, q, s=0.13):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1])


def bow(p, q, h, n=16):
    d = (q[0] - p[0], q[1] - p[1])
    return [(p[0] + d[0] * i / n - d[1] * h * math.sin(math.pi * i / n), p[1] + d[1] * i / n + d[0] * h *
             math.sin(math.pi * i / n)) for i in range(n + 1)]


@figure("g17-spcc-completion", size=(FULL, 1.55), panels=4, share=True, alt=ALT)
def completion(whole, *each):
    for panel in (whole, *each):
        panel.view(-0.5, 2.5, -0.85, 1.85)
    for i in (0, 1):
        whole.path([(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)], color=None, closed=True, fill=tint("muted", 0.86))
    for x, step in OLD.items():
        for v, w in step.items():
            p, q = short(PLACE[v], PLACE[w], 0.1)
            whole.path([p, q], color=COLOR[x], width=1.3, arrow="->")
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            pos = ("below" if m[1] == 0 else "above") if x != "b" else "left" if v == 0 else "right"
            if (x, v) != ("b", 1):
                whole.label(m, x, pos=pos, color=COLOR[x], size="footnotesize", gap=2.5)
    for panel, x in zip(each, "abc"):
        for v, w in OLD[x].items():
            p, q = short(PLACE[v], PLACE[w])
            panel.path([p, q], color=COLOR[x], width=1.3, arrow="->")
        for v, w in NEW[x].items():
            p = PLACE[v]
            if v == w:
                out = 1 if p[1] == 1 else -1
                loop = [(p[0] + 0.17 * math.sin(s), p[1] + out * (0.25 - 0.17 * math.cos(s))) for s in
                        [math.radians(35 + 290 * i / 30) for i in range(31)]]
                panel.path(loop, color=COLOR[x], width=1.1, dash="dashed", arrow="->")
                continue
            if x == "b":
                h = 0.28
            else:
                h = 0.28 if p[1] == 0 else -0.28
            panel.path(bow(*short(p, PLACE[w], 0.1), h), color=COLOR[x], width=1.1, dash="dashed", arrow="->")
    for panel in (whole, *each):
        for v, p in PLACE.items():
            panel.point(p, r=1.8)
    for v, p in PLACE.items():
        whole.label(p, str(v), pos=(225 if v < 3 else 135) if v in (0, 5) else (315 if v < 3 else 45) if v in (2, 3)
                    else ("below" if v == 1 else "above"), size="footnotesize", gap=3)
    whole.caption = "(a)"
    each[0].caption = "(b)~$a$"
    each[1].caption = "$b$"
    each[2].caption = "$c$"
