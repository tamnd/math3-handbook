---
title: "Actions of amenable groups and Følner sequences"
---

A single map has a before and an after. Two commuting maps give a grid of times, and a larger group gives a set of times without any natural order. Can we still take averages over time? We can if the group has finite sets with a small border. In @fig:flr-opening only the squares have this property. Which groups have such sets, and which theorems hold for their actions?

::: figure fig:flr-opening {fig=n16-flr-opening width=0.95 panels=2}
The points that leave when we make one step. Left: a square of side $8$ in the grid, moved by $1$ to the right. There $8$ of $64$ points leave. Right: the words with at most $3$ letters in the free group, multiplied by the letter $a$. There $27$ of $53$ points leave.
:::

## Goals

After this chapter you can:

- find Følner sequences, and prove that the three definitions of an amenable group agree;
- decide for many groups whether they are amenable;
- find invariant measures and prove the mean ergodic theorem for actions of amenable groups;
- prove the pointwise theorem for the cubes of $\mathbb{Z}^d$, and show a sequence of intervals for which it fails;
- compute with Ledrappier's action and with the balls of a group.

## Prerequisites

You need Chapters 1, 3 and 5, above all the mean ergodic theorem (@thm:bkh-von-neumann), and @lem:wmx-pi-dense from Chapter 4. From N6 you need the paradox of Banach and Tarski (@def:riem-paradoxical), the covering lemma of Vitali (@thm:ldiff-vitali-lemma) and the theorem of Riesz on measures (@thm:rmk-riesz). From N7 you need Banach limits (@thm:hahn-banach-limit-exists) and strict separation (@thm:hahn-separation-strict). From P1 you need the lemmas of Borel and Cantelli (@thm:borel-cantelli-second), and from P3 conditional expectations (@thm:cexp-l2-projection). The end of @sec:flr-beyond uses the entropy of Chapter 8.

Groups are countable. For $g \in \Gamma$ and $F, K \subseteq \Gamma$ we write $gF = \{ gx : x \in F \}$, $FK = \{ xy : x \in F, y \in K \}$ and $F^{-1} = \{ x^{-1} : x \in F \}$. The number of points of $F$ is $\lvert F \rvert$. Intervals such as $[0, n)$ mean sets of integers.
