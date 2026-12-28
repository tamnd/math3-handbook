"""A15, Chapter 11, fig:cfsg-sporadic. The 26 sporadic groups and which of them occur in which others.

The covering relations are after the ATLAS. The program checks that no line follows from others, that orders divide
along each line, that exactly 20 groups stand at or below M, and that the 7 Leech groups and M_24 stand at or below Co_1."""

from math import hypot, prod

from mhb.figlib import figure, tint

COVERS = {"M": "B Co1 Fi24", "B": "Th HN Co2 Fi23", "Fi24": "M24 Fi23 He", "Co1": "Co2 Co3 Suz M24", "Fi23": "M23 Fi22",
          "J4": "M24", "Ly": "McL", "HN": "HS M12", "Co2": "McL HS M23", "Co3": "McL HS M12 M23", "Suz": "J2 M12",
          "M24": "M12 M23", "Fi22": "M12 M22", "ON": "J1 M11", "McL": "M11 M22", "HS": "M11 M22", "M12": "M11",
          "M23": "M11 M22"}
COVERS = {a: b.split() for a, b in COVERS.items()}
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 59, 67, 71)
FACTORS = {
    "M11": "2^4 3^2 5 11", "M12": "2^6 3^3 5 11", "M22": "2^7 3^2 5 7 11", "M23": "2^7 3^2 5 7 11 23",
    "M24": "2^10 3^3 5 7 11 23", "J1": "2^3 3 5 7 11 19", "J2": "2^7 3^3 5^2 7", "J3": "2^7 3^5 5 17 19",
    "J4": "2^21 3^3 5 7 11^3 23 29 31 37 43", "HS": "2^9 3^2 5^3 7 11", "McL": "2^7 3^6 5^3 7 11",
    "He": "2^10 3^3 5^2 7^3 17", "Suz": "2^13 3^7 5^2 7 11 13", "Co3": "2^10 3^7 5^3 7 11 23",
    "Co2": "2^18 3^6 5^3 7 11 23", "Co1": "2^21 3^9 5^4 7^2 11 13 23", "Fi22": "2^17 3^9 5^2 7 11 13",
    "Fi23": "2^18 3^13 5^2 7 11 13 17 23", "Fi24": "2^21 3^16 5^2 7^3 11 13 17 23 29",
    "Ly": "2^8 3^7 5^6 7 11 31 37 67", "Ru": "2^14 3^3 5^3 7 13 29", "ON": "2^9 3^4 5 7^3 11 19 31",
    "HN": "2^14 3^6 5^6 7 11 19", "Th": "2^15 3^10 5^3 7^2 13 19 31",
    "B": "2^41 3^13 5^6 7^2 11 13 17 19 23 31 47",
    "M": "2^46 3^20 5^9 7^6 11^2 13^3 17 19 23 29 31 41 47 59 71"}
ORDER = {g: prod(int(p) ** int(e or 1) for p, _, e in (t.partition("^") for t in s.split())) for g, s in FACTORS.items()}
AT = {"M": (2.28, 7), "B": (1.52, 6), "Fi24": (2.27, 6), "J4": (3.0, 6), "Co1": (3.84, 6), "Th": (0.4, 5), "Fi23": (1.05, 5),
      "Co2": (1.71, 5), "M24": (2.76, 5), "He": (3.43, 5), "Fi22": (0.3, 4), "HN": (2.85, 4), "Co3": (3.93, 4),
      "Suz": (4.56, 4), "Ly": (1.07, 3), "M23": (1.91, 3), "M12": (3.76, 3), "J2": (4.9, 3), "McL": (1.35, 2), "HS": (2.7, 2),
      "ON": (0.72, 1), "M11": (2.15, 0), "M22": (1.47, 0), "J1": (0.72, 0), "J3": (4.2, 0), "Ru": (4.85, 0)}
KIND = {"mathieu": ("series1", "M11 M12 M22 M23 M24"), "leech": ("series2", "J2 Suz HS McL Co1 Co2 Co3"),
        "monster": ("series3", "He Fi22 Fi23 Fi24 HN Th B M"), "pariah": ("series4", "J1 J3 J4 Ly Ru ON")}
COLOR = {g: col for col, names in KIND.values() for g in names.split()}
NAME = {"M": "M", "B": "B", "ON": r"\mathrm{O'N}", "Fi24": r"\mathrm{Fi}_{24}'"}
W, H, ROW = 0.42, 0.24, 0.44


def name(g):
    if g in NAME:
        return NAME[g]
    head, tail = g.rstrip("0123456789"), g[len(g.rstrip("0123456789")):]
    head = head if len(head) == 1 else r"\mathrm{" + head + "}"
    return head + (f"_{{{tail}}}" if tail else "")


def below(g):
    out = {g}
    for h in COVERS.get(g, []):
        out |= below(h)
    return out


assert len(ORDER) == len(AT) == len(COLOR) == 26
assert set(ORDER) == set(AT) == set(COLOR)
assert ORDER["M11"] == 7920 and ORDER["M24"] == 244823040 and ORDER["M"] == 808017424794512875886459904961710757005754368000000000
for g, lower in COVERS.items():
    for h in lower:
        assert ORDER[g] % ORDER[h] == 0 and AT[g][1] > AT[h][1]
        assert not any(h in below(k) for k in lower if k != h)
PARIAHS = set(KIND["pariah"][1].split())
assert below("M") == set(ORDER) - PARIAHS
assert below("Co1") == set(KIND["mathieu"][1].split()) | set(KIND["leech"][1].split())
LINES = sum(len(v) for v in COVERS.values())
assert LINES == 42

ALT = ("The 26 sporadic groups as boxes in eight rows, joined by 42 lines that go down. From the top. M: lines to B, Co_1 and "
       "Fi_24'. B: to Th, HN, Co_2 and Fi_23. Fi_24': to Fi_23, M_24 and He. J_4: to M_24. Co_1: to Co_2, Co_3, Suz and M_24. "
       "Fi_23: to Fi_22 and M_23. Co_2: to McL, HS and M_23. M_24: to M_12 and M_23. Fi_22: to M_12 and M_22. HN: to HS and "
       "M_12. Co_3: to McL, HS, M_12 and M_23. Suz: to J_2 and M_12. Ly: to McL. M_23: to M_11 and M_22. M_12: to M_11. McL "
       "and HS: to M_11 and M_22. O'N: to J_1 and M_11. J_3 and Ru stand at the bottom right without lines. The six boxes of "
       "J_1, J_3, J_4, Ly, Ru and O'N have a dashed border. A legend at the right gives four colours: Mathieu, Leech, "
       "Monster and pariah.")


@figure("a15-cfsg-sporadic", size=(5.35, 3.55), alt=ALT)
def sporadic(c):
    c.view(0, 5.23, 0, 3.43)
    pos = {g: (x, 0.16 + ROW * r) for g, (x, r) in AT.items()}
    for g, lower in COVERS.items():
        for h in lower:
            (x0, y0), (x1, y1) = pos[g], pos[h]
            for k, (x, y) in pos.items():
                if k not in (g, h):
                    d = abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / hypot(x1 - x0, y1 - y0)
                    assert not (y1 < y < y0) or d > 0.13, (g, h, k, d)
            c.segment((x0, y0 - H / 2), (x1, y1 + H / 2), color="muted", width=0.6)
    for g, (x, y) in pos.items():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.04, width=0.8, color=COLOR[g],
                       fill=tint(COLOR[g], 0.85), dash="dashed" if g in PARIAHS else "solid")
        c.text((x, y), f"${name(g)}$", size="footnotesize")
    for k, (word, key) in enumerate((("Mathieu", "mathieu"), ("Leech", "leech"), ("Monster", "monster"), ("pariah", "pariah"))):
        y, col = 1.05 - 0.17 * k, KIND[key][0]
        c.rounded_rect(4.42, y - 0.05, 4.58, y + 0.05, 0.02, width=0.8, color=col, fill=tint(col, 0.85),
                       dash="dashed" if key == "pariah" else "solid")
        c.text((4.58, y), word, pos="right", size="footnotesize", gap=4)
