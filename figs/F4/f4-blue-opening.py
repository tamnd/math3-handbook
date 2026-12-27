"""F4, Chapter 10, fig:blue-opening. The dependency graph of the PFR blueprint on the evening of 21 November 2023.

The graph is the final one of the project (github.com/teorth/pfr, Apache 2.0, commit 7b00fc6beba1 of 5 December
2023), with its 94 nodes and 191 arcs; it is the file examples/F4/blueprint/testdata/pfr.txt. The letter before each
node is its state at the end of 21 November 2023 (UTC), read from the history of the repository: P proved (the proof
has its leanok mark), R ready (not proved, and each node that it uses is proved), S stated (not ready, but the
statement has its leanok mark), W waits. Each node goes in the column of its depth, the number of nodes on the
longest path that ends at it, so each arc goes from left to right. Within a column the nodes are sorted by the mean
place of their neighbours, a few times over, to keep the lines short.
"""

from mhb.figlib import FULL, figure, style

NODES = [
    "R sym-group-def: ",
    "S sym-group: sym-group-def",
    "S zero-large: alternative-mutual independent-exist relabeled-entropy-cond ruz-copy ruz-indep sym-group-def vanish-entropy",
    "W sym-zero: sym-group-def uniform-def zero-large",
    "S lem:100pc-self: sym-group sym-zero",
    "S lem:100pc: lem:100pc-self ruzsa-nonneg ruzsa-triangle",
    "P neg-ent: relabeled-entropy",
    "P shear-ent: chain-rule relabeled-entropy-cond",
    "P sumset-lower-gen: alternative-mutual cond-reduce neg-ent shear-ent",
    "P sumset-lower-gen-cond: conditional-mutual-def sumset-lower-gen",
    "P sumset-lower: sumset-lower-gen vanish-entropy",
    "P copy-ent: entropy-def",
    "R independent-exist: independent-def",
    "P ruz-dist-def: entropy-def independent-exist",
    "P ruz-copy: copy-ent ruz-dist-def",
    "P ruz-indep: copy-ent relabeled-entropy ruz-dist-def",
    "P ruzsa-symm: neg-ent ruz-dist-def",
    "P ruzsa-diff: neg-ent ruz-dist-def sumset-lower",
    "P ruzsa-growth: neg-ent ruz-dist-def sumset-lower",
    "P ruzsa-nonneg: ruzsa-diff",
    "P ruzsa-triangle-improved: ",
    "S ruzsa-triangle: independent-exist ruz-copy ruz-indep ruzsa-triangle-improved",
    "R cond-dist-def: ruz-dist-def",
    "S cond-dist-alt: cond-dist-def conditional-entropy-def copy-ent ruz-copy ruz-indep",
    "P kv: add-entropy relabeled-entropy submodularity",
    "R cond-indep-exist: conditional-independent-def",
    "W entropic-bsg: add-entropy cond-indep-exist cond-trial-ent relabeled-entropy ruz-indep submodularity",
    "S cond-dist-fact: cond-dist-alt cond-dist-def cond-reduce independent-exist information-def",
    "S first-useful: cond-dist-fact independent-exist kv relabeled-entropy ruz-copy ruz-indep",
    "S second-useful: first-useful",
    "P entropy-def: ",
    "P relabeled-entropy: entropy-def",
    "P jensen-bound: entropy-def jensen",
    "R uniform-def: ",
    "S unif-exist: uniform-def",
    "R uniform-entropy: converse-jensen entropy-def",
    "S uniform-entropy-II: entropy-def uniform-def",
    "R bound-conc: entropy-def",
    "P entropy-comm: relabeled-entropy",
    "P condition-event-def: ",
    "P conditional-entropy-def: condition-event-def entropy-def",
    "P relabeled-entropy-cond: conditional-entropy-def relabeled-entropy",
    "P chain-rule: conditional-entropy-def",
    "P conditional-chain-rule: chain-rule",
    "P information-def: entropy-def",
    "P alternative-mutual: chain-rule entropy-comm information-def",
    "P mutual-nonneg: alternative-mutual jensen",
    "P subadditive: alternative-mutual mutual-nonneg",
    "P cond-reduce: alternative-mutual mutual-nonneg",
    "P submodularity: cond-reduce",
    "P alt-submodularity: chain-rule submodularity",
    "P independent-def: ",
    "P vanish-entropy: converse-jensen independent-def information-def",
    "P add-entropy: vanish-entropy",
    "P conditional-mutual-def: condition-event-def information-def",
    "P conditional-mutual-alt: conditional-mutual-def",
    "P conditional-nonneg: conditional-mutual-def submodularity",
    "P conditional-independent-def: ",
    "R conditional-vanish: conditional-independent-def vanish-entropy",
    "S cond-trial-ent: conditional-mutual-alt conditional-vanish",
    "S fibring-ident: chain-rule cond-dist-alt conditional-mutual-alt independent-exist relabeled-entropy ruz-copy submodularity",
    "S cor-fibre: fibring-ident relabeled-entropy-cond",
    "R hb-thm: ",
    "W goursat: hb-thm",
    "W hom-pfr: goursat pfr",
    "P concave: ",
    "P jensen: concave",
    "P converse-jensen: concave",
    "P eta-def: ",
    "P tau-def: eta-def ruz-dist-def",
    "P tau-copy: copy-ent tau-def",
    "P tau-min-def: tau-def",
    "R tau-min: tau-copy tau-min-def",
    "P distance-lower: tau-def tau-min",
    "S cond-distance-lower: cond-dist-def distance-lower",
    "W first-fibre: cor-fibre",
    "R first-dist-sum: distance-lower",
    "W first-cond: cond-distance-lower",
    "W first-upper: first-useful",
    "S first-estimate: first-cond first-dist-sum first-fibre first-upper",
    "S foursum-bound: first-cond first-fibre first-upper ruz-indep",
    "W dist-sums: distance-lower first-useful",
    "S second-estimate: cor-fibre dist-sums distance-lower first-useful foursum-bound ruz-indep",
    "R symm-lemma: chain-rule conditional-mutual-alt copy-ent",
    "S uvw-s: second-estimate symm-lemma",
    "S total-dist: foursum-bound second-useful",
    "P key-ident: ",
    "R construct-good-prelim: ",
    "S construct-good: construct-good-prelim",
    "S de-prop: construct-good eta-def first-estimate key-ident total-dist uvw-s",
    "S entropy-pfr: de-prop lem:100pc ruzsa-triangle tau-min",
    "P ruz-cov: ",
    "S pfr: bound-conc entropy-pfr jensen-bound ruz-cov ruz-dist-def ruzsa-diff unif-exist uniform-entropy-II",
    "W pfr-cor: pfr",
]
STATE, USES = {}, {}
for line in NODES:
    head, _, rest = line.partition(": ")
    s, name = head.split(" ", 1)
    STATE[name.rstrip(":")], USES[name.rstrip(":")] = s, rest.split()
assert len(STATE) == 94 and sum(len(u) for u in USES.values()) == 191
assert [sum(1 for s in STATE.values() if s == k) for k in "PRSW"] == [48, 13, 24, 9]
for v, s in STATE.items():
    if s == "R":
        assert all(STATE[u] == "P" for u in USES[v])

DEPTH = {}


def depth(v):
    if v not in DEPTH:
        DEPTH[v] = 1 + max((depth(u) for u in USES[v]), default=0)
    return DEPTH[v]


COLS = {}
for v in STATE:
    COLS.setdefault(depth(v), []).append(v)
assert len(COLS) == 17 and [len(COLS[k]) for k in sorted(COLS)] == [13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1, 2]
USERS = {v: [w for w in STATE if v in USES[w]] for v in STATE}
GAP = 1.0


def place():
    """The height of each node: the columns are spread evenly, and sorted by the mean height of neighbours."""
    y = {}
    for k, col in COLS.items():
        for i, v in enumerate(col):
            y[v] = (i - (len(col) - 1) / 2) * GAP
    for _ in range(6):
        for k in sorted(COLS):
            col = COLS[k]
            col.sort(key=lambda v: sum(y[w] for w in USES[v] + USERS[v]) / max(1, len(USES[v] + USERS[v])))
            for i, v in enumerate(col):
                y[v] = (i - (len(col) - 1) / 2) * GAP
    return y


Y = place()
LOOK = {"P": dict(color="series3"), "S": dict(color="series3", hollow=True), "R": dict(color="series1"),
        "W": dict(color="muted")}
WORDS = {"P": "proved", "S": "stated", "R": "ready", "W": "waits"}

ALT = ("A layered graph of 94 dots in 17 columns, with thin grey lines from each dot to the dots of later columns "
       "that use it. The first columns hold 13 and 14 dots, the last columns one or two. Most dots of the first "
       "eight columns are filled teal, proved; open teal dots, stated, are spread through the middle; 13 blue dots, "
       "ready, sit at the edge of the proved part; nine grey dots, waiting, are spread over the graph, two of them "
       "at the right end.")


@figure("f4-blue-opening", size=(FULL, 2.9), aspect="auto", alt=ALT)
def opening(c):
    for v in STATE:
        for u in USES[v]:
            c.segment((depth(u), Y[u]), (depth(v), Y[v]), color="light", width=style.GRID * 1.5)
    for v, s in STATE.items():
        c.point((depth(v), Y[v]), r=2.0, **LOOK[s])
    for i, s in enumerate("PSRW"):
        x = 4.5 + 3.0 * i
        c.point((x, -8.2), r=2.0, **LOOK[s])
        c.text((x + 0.3, -8.2), WORDS[s], pos="right", size="footnotesize")
