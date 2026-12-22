---
title: Length spaces
---

Part (c) implies (b) of @thm:hori-hopf-rinow speaks only of distances and compact sets. It does not need derivatives. In this section $(X, d)$ is a metric space, and a curve is a continuous map $c \colon [a, b] \to X$.

::: definition def:hori-length-space (Length space)
The length of a curve $c \colon [a, b] \to X$ is
$$ L(c) = \sup \sum_{i = 1}^{m} d(c(t_{i-1}), c(t_i)) \in [0, \infty] , $$ {#eq:hori-length}
over all partitions $a = t_0 \le t_1 \le \dots \le t_m = b$. A **length space** is a metric space $X$ such that for all $x, y \in X$ the distance $d(x, y)$ is the infimum of the lengths of the curves from $x$ to $y$.
:::

In each metric space $L(c) \ge d(c(a), c(b))$, by the partition with one step. The circle in $\mathbb{R}^2$ with the distance of $\mathbb{R}^2$ is not a length space: antipodal points have the distance $2$, but the curves between them have a length of at least $\pi$. The surface of a cube, with the infimum of lengths as its distance, is a length space, and so is a cone with its tip.

A connected Riemannian manifold $M$ is a length space, and for a piecewise smooth curve the new length is the old one. In fact let $\ell(t)$ be the new length of $c$ on $[a, t]$. For $h > 0$ we have $d(c(t), c(t + h)) \le \ell(t + h) - \ell(t) \le \int_t^{t + h} |c'|$. Divide by $h$ and let $h \to 0$. Both sides go to $|c'(t)|$, by @exr:rgeo-distance. So $\ell' = |c'|$ except at the finitely many corners.

::: lemma lem:hori-semicontinuous (Lengths under limits)
Let the curves $c_k \colon [a, b] \to X$ converge to the curve $c$ at each point of $[a, b]$. Then $L(c) \le \liminf_k L(c_k)$.
:::

::: proof
For one partition the sum in @eq:hori-length for $c$ is the limit of the sums for $c_k$, so it is at most $\liminf_k L(c_k)$. Take the supremum over all partitions.
:::

The length can drop in the limit. The zigzag curves with $k$ teeth of slope $\pm 1$ over $[0, 1]$ have the length $\sqrt{2}$, and they converge to a segment of length $1$.

::: theorem thm:hori-cohn-vossen (Cohn-Vossen)
Let $X$ be a length space that is complete as a metric space and locally compact.

1. Each closed and bounded subset of $X$ is compact.
2. For all $x, y \in X$ there is a curve $c \colon [0, 1] \to X$ from $x$ to $y$ with $d(c(s), c(t)) = |s - t| \, d(x, y)$ for all $s, t$. In particular $L(c) = d(x, y)$.
:::

::: proof
We use one step several times. (*) Let $d(p, x) > r > 0$ and $\eta > 0$. Then there is a $y$ with $d(p, y) = r$ and $d(y, x) < d(p, x) - r + \eta$. To see it, take a curve from $p$ to $x$ of a length less than $d(p, x) + \eta$. The distance from $p$ takes the value $r$ on it at some point $y$. The part before $y$ has a length of at least $r$, so the rest is shorter than $d(p, x) - r + \eta$.

*Part 1.* Fix $p \in X$. It suffices to show that all $\bar{B}_r(p)$ are compact. Let $R$ be the supremum of the $r > 0$ for which this holds. Since $X$ is locally compact, $R > 0$. Suppose that $R < \infty$.

*The ball of radius $R$ is compact.* It is a closed subset of a complete space, so it is complete. We show that for each $\varepsilon$ with $0 < \varepsilon < R$ it is covered by finitely many balls of radius $2\varepsilon$. The ball $\bar{B}_{R - \varepsilon/2}(p)$ is compact, so it has finitely many points $y_1, \dots, y_m$ such that each of its points is closer than $\varepsilon$ to one of them. Let $x \in \bar{B}_R(p)$. By (*) with $r = R - \frac{\varepsilon}{2}$ and $\eta = \frac{\varepsilon}{2}$ there is a point $y$ of the smaller ball with $d(y, x) < \varepsilon$, or $x$ is in the smaller ball itself. So $d(x, y_i) < 2\varepsilon$ for some $i$. A complete metric space with such finite covers for each $\varepsilon$ is compact.

*A larger ball is compact.* Each point of $\bar{B}_R(p)$ has a compact neighbourhood. Finitely many of their interiors cover $\bar{B}_R(p)$. Let $V$ be the union of these interiors. It is open, and it lies in a compact set $U$. The distance from the points of the compact set $\bar{B}_R(p)$ to $X \setminus V$ has a positive lower bound $2\eta$. (Take $\eta = 1$ if $V = X$.) Let $d(p, x) \le R + \eta$. By (*) with $r = R$ there is a point $y \in \bar{B}_R(p)$ with $d(y, x) < 2\eta$, so $x \in V$. Thus $\bar{B}_{R + \eta}(p)$ is a closed subset of $U$, so it is compact. This contradicts the choice of $R$.

*Part 2.* Let $x \ne y$ and $\ell = d(x, y)$. We first find a *midpoint*, a point $z$ with $d(x, z) = d(z, y) = \frac{\ell}{2}$. By (*) with $p = x$ there are points $z_k$ with $d(x, z_k) = \frac{\ell}{2}$ and $d(z_k, y) < \frac{\ell}{2} + \frac1k$. By part 1 a subsequence has a limit $z$. Then $d(x, z) = \frac{\ell}{2}$ and $d(z, y) \le \frac{\ell}{2}$, and the triangle inequality gives equality.

Now let $c(0) = x$, $c(1) = y$, let $c(\frac12)$ be a midpoint of $x$ and $y$, and go on with $c(\frac14)$ and $c(\frac34)$ between their neighbours, and so on (@fig:hori-length-space). This defines $c$ on the set $D$ of all numbers $j/2^n$ in $[0, 1]$. Neighbours at the level $n$ have the distance $\ell/2^n$. So $d(c(s), c(t)) \le |s - t| \, \ell$ for $s, t \in D$. If this was not an equality for some $s < t$, then $d(x, y)$ would be less than $s\ell + (t - s)\ell + (1 - t)\ell = \ell$. So it is an equality. Since $X$ is complete and $D$ is dense in $[0, 1]$, $c$ extends to a continuous map on $[0, 1]$ with the same equality. Each sum in @eq:hori-length is $\ell$, so $L(c) = \ell$.
:::

::: figure fig:hori-length-space {fig=g8-hori-length-space width=1.0}
Midpoints build a shortest path on the surface of a cube of side $1$, from the middle $x$ of one face to a corner $y$ of the opposite face. The distance is $\frac{\sqrt{10}}{2} = 1.581$. (a) One midpoint. (b) Three points. (c) Seven points and the limit path. On the two unfolded faces the path is a segment.
:::

Local compactness and completeness are both necessary. The punctured plane is locally compact and not complete. In an infinite-dimensional Hilbert space, which is a complete length space, closed balls are not compact.

For a Riemannian manifold the theorem gives again the step from (c) to (b) and the shortest curves. It does not speak of geodesics that run for all times, so it does not contain (a) and (d), and it does not say that geodesics from one point suffice. A theorem of this kind does hold for locally compact length spaces, with an extra condition on the shortest curves from one point [@bishop2013, Section 8].

On a manifold, curves that keep distances in this sense are geodesics, although we do not assume a derivative. Sections 6.7 and 6.8 use this.

::: lemma lem:hori-metric-geodesic (Curves that keep distances)
Let $M$ be a connected Riemannian manifold, $I$ an interval and $\sigma \ge 0$. Let $c \colon I \to M$ be a map such that each $t_0 \in I$ has a neighbourhood in $I$ with $d(c(s), c(t)) = \sigma |s - t|$ for all $s, t$ in it. Then $c$ is a geodesic with the speed $\sigma$.
:::

::: proof
For $\sigma = 0$ the map $c$ is constant. Let $\sigma > 0$ and $t_0 \in I$, and take $W \ni c(t_0)$ and $\varepsilon$ from @lem:rgeo-uniformly-normal. Let $s < u$ be close to $t_0$, with $c([s, u]) \subset W$. Let $\gamma \colon [s, u] \to M$ be the shortest geodesic from $c(s)$ to $c(u)$. By @thm:rgeo-locally-shortest it is the only shortest piecewise smooth curve of constant speed between them. For $s < t < u$ join shortest geodesics from $c(s)$ to $c(t)$ and from $c(t)$ to $c(u)$. The total length is $\sigma(t - s) + \sigma(u - t) = d(c(s), c(u))$. So this curve is $\gamma$, up to the parameter, and $c(t)$ is the point of $\gamma$ at the distance $\sigma(t - s)$ from $c(s)$. Hence $c(t) = \gamma(t)$. This holds for all $t \in [s, u]$, and $[s, u]$ can be any small interval around $t_0$ in $I$.
:::

::: check chk:hori-length-spaces
1. Is $\mathbb{R}^2$ with the distance $|x_1 - y_1| + |x_2 - y_2|$ a length space? Is the shortest curve between two points unique?
2. Is the set $\mathbb{Q}$ with the usual distance a length space?
3. Where does the proof of part 1 use that $X$ is complete?
:::
