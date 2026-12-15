"""D1, Chapter 2, fig:anagrams. The 24 arrangements of B, O1, O2, K grouped into the 12 anagrams of BOOK.

Each group is a box with the two marked arrangements that differ by the swap of O1 and O2, and an arrow to the word
that remains when the marks are erased. The method: the program forms the 4! = 24 arrangements with itertools,
erases the marks, groups the arrangements by the word, and checks that there are 12 groups, each of size 2, in
lexicographic order of the words.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, tint

TILES = ["B", "O1", "O2", "K"]
ARR = list(permutations(TILES))
assert len(ARR) == 24
GROUPS = {}
for a in ARR:
    GROUPS.setdefault("".join(t[0] for t in a), []).append(a)
WORDS = sorted(GROUPS)
assert len(WORDS) == 12 and all(len(GROUPS[w]) == 2 for w in WORDS)
for w in WORDS:
    GROUPS[w].sort(key=lambda a: a.index("O1") > a.index("O2"))   # O1 before O2 first

ALT = ("Twelve light boxes in three columns of four. Each box holds two arrangements of B, O1, O2, K that differ "
       "only by the order of O1 and O2, and an arrow to the anagram of BOOK they give. The anagrams are BKOO, "
       "BOKO, BOOK, KBOO, KOBO, KOOB, OBKO, OBOK, OKBO, OKOB, OOBK, OOKB.")

COLW = 1.78
ROWH = 0.62


def tex(a):
    return r"\mathrm{" + "".join(t[0] + ("_" + t[1] if len(t) > 1 else "") for t in a) + "}"


@figure("d1-anagrams", size=(FULL, 2.6), alt=ALT)
def anagrams(c):
    for k, w in enumerate(WORDS):
        col, row = divmod(k, 4)
        x, y = col * COLW, -row * ROWH
        c.rounded_rect(x - 0.05, y - 0.25, x + 1.5, y + 0.25, 0.06, color=None, fill=tint("accent", 0.88))
        for r, a in enumerate(GROUPS[w]):
            c.label((x + 0.05, y + 0.11 - 0.22 * r), tex(a), pos="right", size="footnotesize")
        c.arrow((x + 0.72, y), (x + 0.92, y), color="muted", width=0.8)
        c.label((x + 0.97, y), r"\mathrm{" + w + "}", pos="right", color="accent")
