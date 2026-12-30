"""D15, Chapter 7, fig:dimr-tables. Three hash tables of bit sampling with k = 2 for seven words of 8 bits and the
query q = 00000000. The near word is p = 00000001, at the distance 1 from q; the far words a to f are at the
distance 4. Table j reads two fixed positions, so it has the four buckets 00, 01, 10 and 11.

The program computes the buckets and checks that the bucket of q is empty in table 1, holds p in table 2 and p and
e in table 3.
"""

from mhb.figlib import figure, style, tint

Q = "00000000"
WORDS = {"p": "00000001", "a": "11110000", "b": "00001111", "c": "10101010", "d": "01010101", "e": "11001100",
         "f": "00110011"}
assert sum(x != y for x, y in zip(Q, WORDS["p"])) == 1
assert all(sum(x != y for x, y in zip(Q, w)) == 4 for n, w in WORDS.items() if n != "p")
POS = [(0, 7), (2, 5), (3, 6)]
KEYS = ["00", "01", "10", "11"]


def key(w, pos):
    return "".join(w[i] for i in pos)


BUCKETS = [{k: sorted(n for n, w in WORDS.items() if key(w, pos) == k) for k in KEYS} for pos in POS]
QK = [key(Q, pos) for pos in POS]
assert QK == ["00", "00", "00"]
assert [b["00"] for b in BUCKETS] == [[], ["p"], ["e", "p"]]

ALT = ("Three rows of four boxes, one row for each hash table. Above the columns are the keys 00, 01, 10 "
       "and 11, and the letter q stands above the column 00. "
       "Table 1 reads bits 1 and 8: bucket 00 is shaded and empty, bucket 01 holds b, d, f and p, bucket 10 holds "
       "a, c and e, and bucket 11 is empty. Table 2 reads bits 3 and 6: the shaded bucket 00 holds p, bucket 01 "
       "holds b, d and e, bucket 10 holds a, c and f, and bucket 11 is empty. Table 3 reads bits 4 and 7: the shaded bucket 00 holds e "
       "and p, bucket 01 holds b and c, bucket 10 holds a and d, and bucket 11 holds f.")

W, H, GAP, ROW = 1.7, 0.75, 0.25, 1.15


@figure("d15-dimr-tables", size=(4.55, 2.2), aspect="equal", alt=ALT)
def draw(c):
    for i, kk in enumerate(KEYS):
        c.text((i * (W + GAP) + W / 2, 0.15), kk, pos="above", size="footnotesize")
    for j, (pos, b) in enumerate(zip(POS, BUCKETS)):
        y = -j * ROW - H
        c.text((-0.2, y + H / 2), f"table {j + 1}", pos="left", size="footnotesize")
        c.text((-0.2, y + H / 2 - 0.42), f"bits {pos[0] + 1}, {pos[1] + 1}", pos="left", size="scriptsize")
        for i, kk in enumerate(KEYS):
            x = i * (W + GAP)
            fill = tint("accent", 0.7) if kk == QK[j] else None
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill=fill, color="ink",
                      width=style.AXIS)
            if b[kk]:
                c.label((x + W / 2, y + H / 2), ", ".join(b[kk]), pos="center", size="footnotesize")
    c.label((W / 2, 0.15), "q", pos="above", size="footnotesize", gap=9)
