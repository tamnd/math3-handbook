---
title: The plane as a metric space
---

The modulus gives $\mathbb{C}$ the distance $d(z, w) = |z - w|$. For $z = a + bi$ and $w = c + di$ this is $\sqrt{(a - c)^2 + (b - d)^2}$, the Euclidean distance of $\mathbb{R}^2$. So $\mathbb{C}$ with this distance is the [[metric-space]] $\mathbb{R}^2$ of N3, and every result of N3 on $\mathbb{R}^2$ holds for $\mathbb{C}$ without change. This section fixes the notation and names the sets on which the functions of this book live.

## Discs, open sets and compact sets

The open disc with center $a$ and radius $r > 0$ is $D(a, r) = \{ z : |z - a| < r \}$, the [[metric-open-ball]] of N3 (@def:ms-ball). The closed disc is $\bar D(a, r) = \{ z : |z - a| \le r \}$, and the circle $C(a, r) = \{ z : |z - a| = r \}$ is its boundary. We write $\mathbb{D} = D(0, 1)$ for the unit disc. A set $U \subseteq \mathbb{C}$ is open when each of its points is the center of a disc inside $U$ (@def:mtop-open-set). The space $\mathbb{C}$ is complete (@prop:cmpl-rm-complete), and its compact sets are its closed bounded sets, by the Heine-Borel theorem (@thm:cpt-heine-borel).

Complex sequences and series need no new theory. A sequence $z_n = a_n + i b_n$ converges to $z = a + ib$ exactly when $a_n \to a$ and $b_n \to b$, since
$$ \max(|a_n - a|, |b_n - b|) \le |z_n - z| \le |a_n - a| + |b_n - b| . $$
A series $\sum z_n$ converges when its partial sums converge. Since $\mathbb{C}$ is complete, [[absolute-convergence]] implies convergence. The proofs of N1 carry over word for word: absolutely convergent series may be rearranged, and they may be multiplied as Cauchy products (@thm:cauchy-product). The geometric series $\sum_{n \ge 0} z^n$ converges absolutely to $1/(1 - z)$ for $|z| < 1$, by the proof of N1.

## Regions

The functions of complex analysis live on open sets, and most theorems need open sets in one piece.

::: definition def:hol-region (Region)
A **region** is a nonempty open [[connected-set]] $U \subseteq \mathbb{C}$.
:::

::: lean def:hol-region
:::

The plane, the disc $\mathbb{D}$, the half plane $\operatorname{Re} z > 0$, the annulus $1 < |z| < 2$ and the slit plane $\mathbb{C} \setminus (-\infty, 0]$ are regions. The set $\{ z : |z| \neq 1 \}$ is open but not a region: the open sets $\mathbb{D}$ and $\{|z| > 1\}$ separate it. Many books call a region a domain. In a region we can walk from any point to any other along segments.

::: proposition prop:hol-region-polygonal (Regions are connected by polygonal paths)
Any two points of a region $U$ are joined by a polygonal path in $U$. The segments of the path can be taken parallel to the axes.
:::

::: proof
The first statement is @thm:mcon-open-path-connected for $\mathbb{R}^2$. Its proof shows that the set $W$ of points joined to a fixed $p \in U$ by a polygonal path in $U$ is open and closed in $U$. The reason is that each disc $D(q, r) \subseteq U$ lies in $W$ as soon as one of its points does. The same proof works with paths whose segments are parallel to the axes. Two points $z, z'$ of a disc are joined inside the disc by the segment from $z$ to $\operatorname{Re} z' + i \operatorname{Im} z$ and the segment from there to $z'$.
:::

::: lean prop:hol-region-polygonal
:::

::: example ex:hol-not-region (Open sets that are not regions)
The set $U = \{ z : \operatorname{Re} z \neq 0 \}$ is open, and the function $f = 1$ on the right half plane and $f = -1$ on the left half plane has derivative $0$ in every sense, but it is not constant. This is why the statements of @sec:hol-holomorphic on constant functions ask for a region.
:::

::: check chk:hol-plane-topology
1. Which of these sets are regions: $\{ z : 0 < |z| < 1 \}$, $\{ z : |\operatorname{Re} z| < 1 \}$, $\{ z : \operatorname{Re} z \cdot \operatorname{Im} z > 0 \}$, $\mathbb{C} \setminus \mathbb{Z}$?
2. Does the series $\sum_{n \ge 1} i^n / n$ converge? Does it converge absolutely?
3. Show that $z_n \to z$ implies $|z_n| \to |z|$ and $\bar z_n \to \bar z$.
:::
