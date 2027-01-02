---
title: What comes next
---

We now know the dimension of $\mathbb{R}^n$. So we can ask how much room a compactum of dimension $n$ needs.

A subset of $\mathbb{R}^m$ has dimension at most $m$, by @lem:indd-subspace and @thm:eucd-fundamental. So a space of dimension $n$ embeds in no $\mathbb{R}^m$ with $m < n$, and the Hilbert cube embeds in no $\mathbb{R}^m$ at all.

The dimension $n$ is not always enough room. The circle $S^1$ has dimension $1$, but it does not embed in $\mathbb{R}$. A copy of $S^1$ in $\mathbb{R}$ would be compact and connected, so it would be a segment $[a, b]$ with $a < b$ (@thm:tcon-image, @thm:mcon-intervals, @thm:cpt-heine-borel). A point strictly between $a$ and $b$ separates the segment. But no point separates $S^1$: the circle minus a point is a copy of an open interval, which is connected. In the same way, the graph with five vertices and an edge between each two of them has dimension $1$ by @thm:eucd-fundamental, but it does not embed in the plane. The next chapter proves this from the Jordan curve theorem.

By @prop:eucd-interior, a compactum of dimension $n$ inside $\mathbb{R}^n$ has interior points. In $\mathbb{R}^m$ with $m > n$ it has no interior points, as a circle has none in the plane. The next chapter proves the theorem of Menger and Nöbeling: each compactum of dimension at most $n$ embeds in $\mathbb{R}^{2n+1}$. It also shows that the number $2n + 1$ cannot be lowered in general. The proof moves a map a little into general position, and it uses the Baire category theorem in a space of maps. So the dimension of a compactum, a number defined by covers, tells us the Euclidean spaces in which it fits.

::: check chk:eucd-next
1. The letter T is the union of three segments with one common end point. Does it embed in $\mathbb{R}$?
2. Why does no compactum $X$ with $\operatorname{ind} X = \infty$ embed in any $\mathbb{R}^m$?
:::
