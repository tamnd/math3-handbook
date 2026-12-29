---
title: Interval orders
---

Talks at a meeting give a poset: one talk comes before another when it ends before the other starts. This section characterizes such posets by one forbidden subposet, and it ends with results that the chapter states without proof.

Let $P$ be a finite poset. An *interval representation* of $P$ gives each element $x$ a closed interval $[\ell(x), r(x)]$ of real numbers, with $\ell(x) \le r(x)$, such that $x < y$ exactly when $r(x) < \ell(y)$. The poset $P$ is an **interval order** when it has such a representation. Then $x \parallel y$ exactly when the two intervals have a common point, so a shared endpoint gives incomparable elements. Hence the graph with an edge for each incomparable pair of an interval order is an [[interval-graph|interval graph]].

Let $2 + 2$ be the poset with four elements $a < b$ and $c < d$ and no other relations.

::: theorem thm:odm-fishburn (Fishburn's theorem) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
A finite poset is an interval order if and only if it has no subposet isomorphic to $2 + 2$.
:::

The plan of the proof is as follows. An interval representation of $2 + 2$ gives a cycle of strict inequalities. Conversely, without $2 + 2$ the sets of the elements strictly below each element form a chain under inclusion, and the places in this chain give the intervals.

::: proof
*An interval order has no $2 + 2$.* Suppose that $a < b$ and $c < d$, with $a \parallel d$ and $c \parallel b$, in an interval order. Then $r(a) < \ell(b)$ and $r(c) < \ell(d)$. Since $b$ and $c$ are incomparable, their intervals meet, so $\ell(b) \le r(c)$. In the same way $\ell(d) \le r(a)$. Hence
$$ r(a) < \ell(b) \le r(c) < \ell(d) \le r(a), $$
which is impossible.

*Without $2 + 2$, the poset is an interval order.* The empty poset is an interval order, so let $P$ be nonempty. For $x \in P$, let $D(x)$ be the set of the elements strictly below $x$. We show first that for all $x$ and $y$, one of $D(x)$ and $D(y)$ contains the other. Suppose not. Then there are elements $a \in D(x) \setminus D(y)$ and $c \in D(y) \setminus D(x)$. So $a < x$ and $c < y$, while $a \not< y$ and $c \not< x$.

- The four elements are different. For example, $a = y$ would give $c < y < x$, so $c \in D(x)$; the other cases are similar.
- $a \parallel y$: we know that $a \not< y$, and $y < a$ would give $c < y < a < x$. In the same way $c \parallel x$.
- $a \parallel c$: the relation $a < c$ would give $a < y$, and $c < a$ would give $c < x$.
- $x \parallel y$: the relation $x < y$ would give $a < y$, and $y < x$ would give $c < x$.

So $\{a, x, c, y\}$ is a subposet isomorphic to $2 + 2$, against the assumption.

So the different sets $D(x)$ form a chain $D_1 \subset D_2 \subset \dots \subset D_d$. Let $\ell(x)$ be the index $i$ with $D(x) = D_i$. Since the sets $D_j$ increase, the indices $j$ with $x \notin D_j$ form an initial part $1, \dots, r(x)$ of $1, \dots, d$. Since $x \notin D(x)$, we get $\ell(x) \le r(x)$. Now $x < y$ exactly when $x \in D(y) = D_{\ell(y)}$, that is, exactly when $\ell(y) > r(x)$. So the intervals $[\ell(x), r(x)]$ represent $P$.
:::

::: example ex:odm-intervals (Intervals from down-sets)
Let $P$ have the elements $a, b, c, d, e$ and the relations $a < c$, $a < d$, $a < e$, $b < d$, $b < e$ and $c < e$. The sets $D(x)$ are $D(a) = D(b) = \varnothing$, $D(c) = \{a\}$, $D(d) = \{a, b\}$ and $D(e) = \{a, b, c\}$, a chain. The proof gives the intervals
$$ a : [1, 1], \quad b : [1, 2], \quad c : [2, 3], \quad d : [3, 4], \quad e : [4, 4] . $$
For example, $b < d$ since $2 < 3$, and $c \parallel d$ since the intervals of $c$ and $d$ share the point $3$. @fig:odm-intervals shows the poset and the intervals.
:::

::: figure fig:odm-intervals {fig=d13-odm-intervals width=0.7}
Left: the poset of @ex:odm-intervals. Right: its intervals from the proof of @thm:odm-fishburn. Two elements are comparable exactly when their intervals are disjoint, and then the lower element has the interval on the left.
:::

An interval order can have a large dimension. @exr:odm-interval-four shows that some interval orders have dimension at least $4$.

The next table states two results on dimension that this chapter does not prove. The *incidence poset* of a graph $G$ has the vertices and the edges of $G$ as elements, with $v < e$ when the vertex $v$ is an end of the edge $e$.

| Result | Statement |
| --- | --- |
| Schnyder [@schnyder1989] | A finite graph is planar if and only if its incidence poset has dimension at most $3$. |
| Yannakakis [@yannakakis1982] | To decide whether a given finite poset has dimension at most $3$ is an NP-complete problem. |

By @prop:odm-product, $\dim (P \times Q) \le \dim P + \dim Q$. Kelly and Trotter conjectured in 1982 that $\dim (P \times Q) \ge \dim P + \dim Q - 2$ for all finite posets $P$ and $Q$. In a preprint posted on 25 September 2026, Dong and Wang [@dongwang2026] claim a counterexample; on 29 December 2026 the claim had not been through refereeing.

The next chapter turns to lattices, posets in which each pair of elements has a least upper bound and a greatest lower bound.

::: check chk:odm-interval

1. Give intervals for $2 + 1$, with $a < b$ and $c$ apart.
2. Why does $2 + 2$ have no interval representation? Point to the step of the proof.
3. Which intervals does the proof give for the chain $x < y < z$?
:::
