---
title: Two sets of the same length
---

How long is a set? Hausdorff measure gives an answer for every subset of the plane. But two sets with the same length can look different at small scales. This chapter finds the sets of finite length, and of finite area in dimension $m$, that look like a line or a plane at almost every one of their points.

Begin with a curve. The Koch curve is the attractor of four similarities with the ratio $\frac13$. Its $k$-th stage is a path of $4^k$ segments with the length $(\frac43)^k$. The curve has the dimension $\log 4/\log 3 = 1.2619$ by @thm:haus-self-similar, and every arc of it contains a small copy of the whole curve. So every arc has infinite length by @thm:haus-jump. A curve need not have a length, and no small part of this one has.

Now take a set that does have a length.

::: definition def:rcfb-four-corner (The four-corner set)
Let $C$ be the set of all numbers $\sum_{j \ge 1} a_j 4^{-j}$ with digits $a_j \in \{0, 3\}$. The **four-corner Cantor set** is $F = C \times C \subset \mathbb{R}^2$.
:::

The letter $F$ keeps this meaning in the whole chapter. In other words: divide the unit square into $16$ equal squares and keep the four at the corners. Do the same in each square that you kept, again and again. After $k$ steps there are $4^k$ closed squares with the side $4^{-k}$, the *squares of level $k$*. Their union is the *stage* $F_k$, and $F = \bigcap_k F_k$ is compact. @fig:rcfb-opening shows three stages next to the Koch curve. The set $F$ is the attractor of four similarities with the ratio $\frac14$. For each square $Q$ of level $k$, the part $F \cap Q$ is a copy of $F$ with the ratio $4^{-k}$.

::: example ex:rcfb-two-bounds (The length of the four-corner set)
*From above.* The $4^k$ squares of level $k$ cover $F$, and each has the diameter $\sqrt2 \cdot 4^{-k}$. Here $s = 1$ and $\omega_1 2^{-1} = 1$, so the constant in @eq:hcov-hausdorff is $1$. The sum of the diameters is $\sqrt2$ for every $k$. Hence $\mathcal{H}^1(F) \le \sqrt2 = 1.4142\ldots$

*From below.* The map $h(x, y) = x + 2y$ has the Lipschitz constant $\sqrt5$, by the inequality of Cauchy and Schwarz. For digits $a, b \in \{0, 3\}$ the number $a + 2b$ takes the four values $0, 3, 6, 9$, that is, $3c$ with $c \in \{0, 1, 2, 3\}$. So
$$ h(F) = \Big\{ 3 \sum_{j \ge 1} c_j 4^{-j} : c_j \in \{0, 1, 2, 3\} \Big\} = [0, 3] , $$ {#eq:rcfb-onto}
because every number of $[0, 1]$ has an expansion in base $4$. By @prop:haus-lipschitz we get $3 = \mathcal{H}^1(h(F)) \le \sqrt5 \, \mathcal{H}^1(F)$, hence $\mathcal{H}^1(F) \ge \frac{3}{\sqrt5} = 1.3416\ldots$
:::

So $F$ has a positive and finite length, and the dimension $1$. A segment of the length $\mathcal{H}^1(F)$ has the same measure. What tells the two sets apart?

::: figure fig:rcfb-opening {fig=n20-rcfb-opening width=0.95}
Left: the fifth stage of the Koch curve. The other three pictures: the stages $F_1$, $F_2$ and $F_3$ of the four-corner set. The set $F$ has a length between $1.34$ and $1.42$, but it contains no arc.
:::

One answer is a magnifying glass. Near an interior point the segment always looks like a line. The set $F$ looks the same after a magnification by $4^k$: four corners again, and never a line. The second answer is a shadow. A segment has a shadow of positive length in every direction but one. We shall see that $F$ has a shadow of length $0$ in almost every direction, although its shadow in the direction of $(1, 2)$ is a full interval.

The main result of the chapter says that these two examples are typical. Every set of finite measure $\mathcal{H}^m$ is the union of two parts. One part is covered, up to a null set, by countably many surfaces of class $C^1$, and it has tangent planes almost everywhere. The other part meets every such surface in a null set.

::: check chk:rcfb-opening
1. How many squares of level $k$ does $F$ need, and what is the sum of their sides?
2. Why does @eq:rcfb-onto not show that $\mathcal{H}^1(F) \ge 3$?
3. Find a line through the origin such that $F$ projects onto a null set of it.
:::
