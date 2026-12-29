---
title: Cut a network in two
---

Take the complete graph $K_4$ on the vertices $a, b, c, d$. It has six edges. Split the vertices into two nonempty sides. The edges between the sides form a [[graph-cut|cut]], and its size is the number of these edges. A single vertex has three edges, so the cut that puts one vertex on its own side has size 3. A split into two pairs has size 4. So the smallest cuts of $K_4$ have 3 edges, and there are four of them.

Here is a game that finds a cut. Number the six edges from 1 to 6 and roll a die. Merge the two ends of the edge that the die names into one new vertex. The edge itself disappears, and the other edges keep their ends, so two vertices may now be joined by two edges. Number the five edges that are left from 1 to 5 and roll again, and roll once more if the die shows 6. Merge again. When two vertices are left, each of them stands for a group of the original vertices. The edges between them form the cut between the two groups. @fig:mcut-k4 shows one game.

Play the game ten times before you read on, and count the games that end with a cut of size 3. Our program played it ten times, with seed 1 in `examples/D15/mincut/mincut_test.go`, and found such a cut eight times. This is one sample. The expected number is 8, since each game succeeds with probability $4/5$, as we show next.

The exact probability is easy to find. By symmetry the first edge does not matter, so let it be $ab$. Then five edges are left: two from $ab$ to $c$, two from $ab$ to $d$, and the edge $cd$. If the second roll picks one of the four edges at $ab$, say one to $c$, the vertices $abc$ and $d$ are left, with the three edges of $d$ between them. If it picks $cd$, the pairs $\{a, b\}$ and $\{c, d\}$ are left, with four edges between them. So the game ends with a smallest cut with probability $4/5$. By symmetry each of the four smallest cuts comes out with probability $1/5$, and each of the three splits into pairs with probability $1/15$.

The game is the contraction algorithm of Karger. It needs no flows and no search: only random choices and merges. On a large graph it seems that it must fail. A smallest cut has few edges, but it must survive $n - 2$ merges, and one bad choice destroys it. The surprise of Section 1.4 is that it survives with probability at least $2/(n(n-1))$ on every graph with $n$ vertices. For each of the four smallest cuts of $K_4$ this bound is $1/6$, against the true $1/5$. Section 1.3 shows how to turn such a small probability into a near certainty, and Section 1.6 shows how to waste fewer of the random choices.

Try the game also on the cycle $C_6$, six vertices around a ring. A merge of two neighbours gives a ring with one vertex less, so each game ends with two vertices joined by two edges, a smallest cut. Here the game never fails, but it can end in 15 different ways. Section 1.5 shows that no connected graph with 6 vertices has more than 15 smallest cuts.
