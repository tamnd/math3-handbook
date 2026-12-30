---
title: Two rankings
---

A family looks for a flat to rent. There are ten offers, A to J, each with a monthly rent in euros and a floor area in square metres:

| Flat | A | B | C | D | E | F | G | H | I | J |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rent | 410 | 450 | 520 | 560 | 610 | 680 | 720 | 790 | 850 | 930 |
| Area | 37 | 28 | 52 | 33 | 46 | 70 | 41 | 63 | 76 | 58 |

The family wants a low rent and a large area. Say that a flat is *better* than another flat when it has a lower rent and a larger area. For example, C is better than D, since $520 < 560$ and $52 > 33$. But A and C are not comparable: A is cheaper, and C is larger. The relation "better" is a strict partial order on the ten flats, and @fig:odm-flats draws it.

This poset comes from two rankings. Rank the flats by rent, from the most expensive to the cheapest, and by area, from the smallest to the largest:
$$ J \, I \, H \, G \, F \, E \, D \, C \, B \, A \qquad \text{and} \qquad B \, D \, A \, G \, E \, C \, J \, H \, F \, I . $$
A flat $y$ is better than a flat $x$ exactly when $y$ comes after $x$ in both rankings. Each ranking is a linear extension of the poset, and the poset is the intersection of the two rankings.

Which posets come from two rankings in this way? Try the following poset with six elements. It has three pairs $a_1, b_1$ and $a_2, b_2$ and $a_3, b_3$, with $a_i < b_j$ exactly when $i \ne j$. So each $a_i$ is below the two elements $b_j$ of the other pairs, and below nothing else. Two rankings must put $b_i$ before $a_i$ for each $i$, in at least one of them. You will find that two rankings cannot do this, and @sec:odm-standard proves it. Three rankings are sufficient.

The least number of rankings that give a poset is its dimension. @sec:odm-realizers defines it, and @sec:odm-standard computes it for the poset above and for its larger relatives. @sec:odm-critical reduces the question to a few pairs of elements. @sec:odm-width and @sec:odm-hiraguchi bound the dimension by the width and by the number of elements. @sec:odm-two describes the posets of dimension $2$, and @sec:odm-interval studies posets of intervals of the line.

All posets in this chapter are finite. We write $n$ for the number of elements of the poset $P$, and $x \parallel y$ when $x$ and $y$ are two different elements that are incomparable.

::: check chk:odm-opening

1. Which flats are better than G?
2. Find three flats such that no one of them is better than another.
3. A new flat K has the rent $600$ and the area $60$. Which flats is K better than, and which flats are better than K?
:::
