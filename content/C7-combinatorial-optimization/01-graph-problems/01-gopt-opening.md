---
title: Eight towns, five questions
---

## The questions

Take the map of @fig:gopt-opening. Its twelve roads have these lengths in kilometers.

| road | km | road | km | road | km |
| --- | --- | --- | --- | --- | --- |
| BE | 4 | EH | 4 | CF | 5 |
| BH | 4 | AB | 5 | AH | 5 |
| DE | 4 | BC | 5 | AC | 6 |
| DG | 4 | CD | 5 | FG | 6 |

Here are five questions of a planner. Try the first three with a pencil before you read on.

1. *Route.* What is the shortest way from A to G?
2. *Network.* The roads need a new surface, and one kilometer costs one unit. Which set of roads connects all towns at the smallest cost?
3. *Pairs.* The towns form four pairs, and the schools of the two towns of a pair visit each other. Which pairing has the smallest total distance?
4. *Tour.* A van starts in one town, visits each other town once and comes home. Which tour is the shortest?
5. *Split.* The towns form two groups, and a second company takes care of the roads between the groups. How long can these roads be together?

Questions 3 and 4 use distances between any two towns, also when no road joins them. The distance is the length of a shortest way on the roads (@def:gra-shortest-weight). For example, B and C have a road of 5 km, and B and G have the distance 12, along B, E, D and G.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 5 | 6 | 11 | 9 | 11 | 15 | 5 |
| B | | 5 | 8 | 4 | 10 | 12 | 4 |
| C | | | 5 | 9 | 5 | 9 | 9 |
| D | | | | 4 | 10 | 4 | 8 |
| E | | | | | 14 | 8 | 4 |
| F | | | | | | 6 | 14 |
| G | | | | | | | 12 |

## The answers

@fig:gopt-five-answers shows one best answer for each question. The program of Section 1.9 finds them by complete search. The first three have a proof that fits in a few lines.

::: figure fig:gopt-five-answers {fig=c7-gopt-five-answers width=0.95}
The five answers on the map. A shortest way from A to G has 15 km. A cheapest network has 31 km. A best pairing has 18 km. A shortest tour has 38 km. The best split has the towns C, E, G and H on one side, drawn as squares, and the roads between the sides have 48 km together.
:::

*Route.* The way A, C, D, G has $6 + 5 + 4 = 15$ km. To enter G, a way uses the road DG or the road FG. In the first case it also has a way from A to D, and in the second case a way from A to F. Both have at least 11 km by the table, so the total is at least $\min(11 + 4, 11 + 6) = 15$.

*Network.* A cheapest network has no cycle, since you could leave out one road of a cycle, and all towns stay connected. A connected network on eight towns has at least 7 roads. The five roads of 4 km contain the triangle BEH, so at most four of them are in the network. The other roads have at least 5 km. So the cost is at least $4 \cdot 4 + 3 \cdot 5 = 31$. The roads BE, BH, DE, DG, AB, BC and CF have this cost.

*Pairs.* No distance is smaller than 4, and all distances from A and from F are at least 5. If A and F are in two pairs, the total is at least $5 + 5 + 4 + 4 = 18$. If they are partners, it is at least $11 + 3 \cdot 4 = 23$. The pairs AB, CF, DG and EH have the total 18, and so have AH, BE, CF and DG.

For the tour and the split we have no such short proof here. The tour A, B, C, F, G, D, E, H has 38 km. The program says that it is one of the three shortest among all 2520 tours. The split with C, E, G and H on one side has 48 km of the 57 km of all roads between the sides, and each of the other splits has at most 47 km.

## Many candidates

How many candidates does each question have? The program counts 18 ways from A to G that visit no town twice, and 814 sets of roads that connect all towns. For the pairs, A has 7 possible partners. The first town that is left has 5, the next one 3, and the last two towns form a pair. So there are $7 \cdot 5 \cdot 3 = 105$ pairings. For the splits, A stays in the first group, and each other town has two choices, so there are $2^7 = 128$ splits.

A tour that starts in A visits the seven other towns in one of $7! = 5040$ orders. An order and its reversal give the same tour, so there are $5040 / 2 = 2520$ tours. For $n \ge 3$ towns there are $(n-1)!/2$ tours. For thirty towns this is
$$
\frac{29!}{2} > 4.4 \cdot 10^{30} .
$$
A computer that tests $10^9$ tours in each second needs more than $10^{14}$ years for them.

So a finite number of candidates is not yet a method. Three of the five questions have a fast algorithm. For the route there is the algorithm of Dijkstra (@alg:dijkstra), and for the network the algorithm of Kruskal (@alg:kruskal). For the pairs there is an algorithm of Edmonds, the subject of Chapter 5. For the tour and the split no fast algorithm is known. Both problems are [[np-hard|NP-hard]]. For the tour this is @cor:ckl-tsp. For the split it is one of the results of Karp [@karp1972; @garey1979], and no proof in this chapter uses it.

::: pitfall pit:gopt-finite (Similar questions, different difficulty)
The largest split is a hard problem. For lengths that are not negative, the *smallest* split into two nonempty groups has a fast algorithm, and Chapter 4 gives one. The shortest path from A to G is easy, and the longest path between two towns is NP-hard.
:::

::: check chk:gopt-opening
1. The road DG is closed. What is the cost of a cheapest network now?
2. Why are there no pairings for seven towns?
3. How many tours are there for five towns? List the tours for four towns A, B, C and D.
:::
