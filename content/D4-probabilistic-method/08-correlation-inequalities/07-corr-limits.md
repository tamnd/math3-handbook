---
title: Negative correlation
---

The inequalities of this chapter need a product measure, or a measure that meets the hypothesis of @thm:corr-fkg. Many random objects of combinatorics do not have such a law. This section shows two of them and names what the chapter did not cover.

## Uniform spanning trees

Let $G$ be a connected graph with the edge set $E$, and let $T$ be a [[spanning-tree|spanning tree]] of $G$, chosen uniformly among all spanning trees. The law of $T$ is a measure on the subsets of $E$, and the event $e \in T$ is increasing. If the conclusion of @thm:corr-harris held for this law, two edges would be positively correlated. The opposite is true.

::: proposition prop:corr-spanning-tree (Edges of a uniform spanning tree) {lean="none: needs uniform spanning trees and electrical networks; the proof is long"}
Let $G$ be a connected graph, let $T$ be a uniform random spanning tree of $G$, and let $e \ne f$ be edges of $G$. Then
$$ \mathbb{P}(e \in T, \, f \in T) \le \mathbb{P}(e \in T) \, \mathbb{P}(f \in T) . $$ {#eq:corr-spanning-tree}
:::

We do not prove the proposition. It comes from the description of spanning trees by electrical networks, which goes back to G. Kirchhoff [@kirchhoff1847]. R. Burton and R. Pemantle proved in 1993 that the probability that $k$ given edges all lie in $T$ is the determinant of a symmetric $k \times k$ matrix [@burtonpemantle1993]. Its diagonal holds the numbers $\mathbb{P}(e \in T)$. For $k = 2$ the determinant is $\mathbb{P}(e \in T) \, \mathbb{P}(f \in T) - y^2$, where $y$ is the entry off the diagonal, and @eq:corr-spanning-tree follows.

::: example ex:corr-kite (A kite)
Let $G$ be the $4$-cycle $a, b, c, d$ with the chord $ac$, and let $e = ab$ and $f = cd$. Of the $10$ sets of $3$ edges, two hold a triangle, so $G$ has $8$ spanning trees (@fig:corr-spanning-tree). The edge $e$ lies in $5$ of them, $f$ lies in $5$, and both lie in $3$. So $\mathbb{P}(e \in T, \, f \in T) = 3/8 = 24/64$, less than $\mathbb{P}(e \in T) \, \mathbb{P}(f \in T) = 25/64$. By @thm:corr-fkg, the law of $T$ on the subsets of $E$ is not log-supermodular.
:::

::: figure fig:corr-spanning-tree {fig=d4-corr-spanning-tree width=1}
(a) The $4$-cycle $a, b, c, d$ with the chord $ac$; the edges $e = ab$ and $f = cd$ are in the accent. (b) Its $8$ spanning trees: $5$ hold $e$, $5$ hold $f$, and $3$ hold both, so $3/8 < (5/8)^2$.
:::

## Random perfect matchings

@sec:corr-opening showed that two edges of $G(n, m)$ are negatively correlated. Some random objects have no correlation of a fixed sign.

::: example ex:corr-matchings (The perfect matchings of $K_4$)
The complete graph on $[4]$ has the three [[perfect-matching|perfect matchings]] $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$. Let $M$ be one of them, chosen uniformly. Each edge lies in $M$ with probability $1/3$. The edges $12$ and $13$ meet at a vertex, so they never lie in $M$ together, and $0 < 1/9$. The edges $12$ and $34$ lie in $M$ together with probability $1/3 > 1/9$.
:::

So for the law of $M$ no inequality of either sign holds for all pairs of increasing events.

## What the chapter did not cover

Chapter 9 uses @thm:corr-harris in the proof of Janson's inequality. Chapter 12 uses up-sets and the measures $\mu_p$ to define thresholds. Negative dependence for more events and correlation inequalities for continuous laws are outside the book.

::: check chk:corr-limits
1. In @ex:corr-kite, find $\mathbb{P}(ab \in T, \, ac \in T)$ and compare it with $\mathbb{P}(ab \in T) \, \mathbb{P}(ac \in T)$.
2. In @ex:corr-matchings, which pairs of distinct edges are positively correlated?
3. Show directly that the uniform measure on the $8$ spanning trees of @ex:corr-kite is not log-supermodular. Hint: take two distinct trees.
:::
