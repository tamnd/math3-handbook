"""D2, Chapter 6, fig:tfm-automaton. The automaton of the pattern 0110, with the failure edges coloured.

The method: the program builds the transitions as in alg:tfm-pattern-automaton, with the failure links, and checks
them against the definition: delta(j, a) is the length of the longest prefix of 0110 that ends the text w_1 ... w_j a.
Then it checks that the walks from 0 that avoid the state 4 count the words that avoid 0110, by listing all words of
length at most 10.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, tint  # noqa: E402
from tfmkit import edge, loop, node  # noqa: E402

W, AL = "0110", "01"
K = len(W)
delta = []
f = 0
for j in range(K + 1):
    rowd = {}
    for a in AL:
        if j == K:
            rowd[a] = K
        elif W[j] == a:
            rowd[a] = j + 1
        elif j == 0:
            rowd[a] = 0
        else:
            rowd[a] = delta[f][a]
    delta.append(rowd)
    if 0 < j < K:
        f = delta[f][W[j]]


def longest(text):
    return max(m for m in range(min(len(text), K) + 1) if text.endswith(W[:m]))


assert all(delta[j][a] == longest(W[:j] + a) for j in range(K) for a in AL)
for n in range(11):
    good = 0
    for word in product(AL, repeat=n):
        s = 0
        for a in word:
            s = delta[s][a]
        good += s < K
    assert good == sum(W not in "".join(word) for word in product(AL, repeat=n))

ALT = ("Five circles in a row, the states 0 to 4. Forward arrows read 0 from state 0 to 1, 1 from 1 to 2, 1 from 2 "
       "to 3 and 0 from 3 to 4. Coloured arrows go back: a loop labelled 1 at state 0, a loop labelled 0 at state 1, "
       "an arrow labelled 0 from 2 to 1, and an arrow labelled 1 from 3 to 0. State 4 has a loop labelled 0, 1.")

R = 0.3
P = {j: (1.6 * j, 0.0) for j in range(K + 1)}


@figure("d2-tfm-automaton", size=(5.0, 1.9), alt=ALT)
def automaton(c):
    for j in range(K + 1):
        node(c, P[j], R, str(j), fill=tint("accent", 0.8) if j == K else None)
    for j in range(K):
        for a in AL:
            t = delta[j][a]
            if t == j + 1:
                edge(c, P[j], P[t], R, label=a, lpos="above")
            elif t == j:
                loop(c, P[j], R, 90, color="accent", label=a)
            else:
                bend = 0.35 if j - t > 1 else 0.5
                edge(c, P[j], P[t], R, k=bend, color="accent", label=a, lpos="below")
    loop(c, P[K], R, 90, label="0, 1")
