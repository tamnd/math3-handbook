---
title: Small sets and Cᵏ maps
---

We write $|x|$ for the Euclidean norm of $x \in \mathbb{R}^m$. The class of a map between smooth manifolds is its class in charts.

## What we take from G4

A subset of a smooth manifold has [[measure-zero-manifold|measure zero]] if its image in each smooth chart has measure zero (@def:pou-measure-zero). One atlas is enough for the test. Two facts from G4 need one derivative only.

1. Let $f \colon U \to \mathbb{R}^n$ be of class $C^1$ on an open set $U \subseteq \mathbb{R}^n$. If $A \subseteq U$ has measure zero, then so has $f(A)$ (@prop:pou-measure-zero-invariant).
2. Let $f \colon M \to N$ be of class $C^1$ and $\dim M < \dim N$. Then $f(M)$ has measure zero in $N$.

G4 states the second fact for smooth maps (@prop:pou-mini-sard). In charts it follows from the first one for each map of class $C^1$. Let $U \subseteq \mathbb{R}^m$ with $m < n$. The map $G(x, y) = f(x)$ on $U \times \mathbb{R}^{n-m}$ is of class $C^1$, and $f(U)$ is the image of the set $U \times \{0\}$, which has measure zero in $\mathbb{R}^n$.

## Slices

::: lemma lem:msrd-slices (Slices in several variables) {lean="none: a direct form of measure_prod_null of Mathlib"}
Let $r, q \geq 1$, and let $S \subseteq \mathbb{R}^r \times \mathbb{R}^q$ be a countable union of compact sets. Suppose that for each $u \in \mathbb{R}^r$ the slice $S_u = \{ v : (u, v) \in S \}$ has measure zero in $\mathbb{R}^q$. Then $S$ has measure zero in $\mathbb{R}^{r+q}$.
:::

::: proof
The slices of a subset of $S$ are subsets of the slices of $S$. So we may assume that $S$ is compact. For $r = 1$ the claim is @lem:pou-fubini. Let $r \geq 2$, and suppose that the claim holds for $r - 1$. For $t \in \mathbb{R}$ let $S_t \subseteq \mathbb{R}^{r-1} \times \mathbb{R}^q$ be the slice of $S$ at the first coordinate $t$. It is compact, and each slice of it is a slice of $S$. So $S_t$ has measure zero by induction. By @lem:pou-fubini the set $S$ has measure zero.
:::

An open set of $\mathbb{R}^m$ is a countable union of closed balls. Hence a closed subset of an open set is a countable union of compact sets, and so is its image under a continuous map.

## The count of cubes

::: lemma lem:msrd-cubes (Count of cubes) {lean="none: Mathlib bounds the Hausdorff measure of the image under a Hölder map, and has no statement in this form"}
Let $m, n, k \geq 1$ be integers with $kn \geq m$. Let $A \subseteq \mathbb{R}^m$ be bounded and $f \colon A \to \mathbb{R}^n$ a map. Suppose that for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ |f(x) - f(y)| \leq \varepsilon |x - y|^k \qquad \text{for all } x, y \in A \text{ with } |x - y| < \delta . $$ {#eq:msrd-cubes}
Then $f(A)$ has measure zero in $\mathbb{R}^n$.
:::

::: proof
Let $A$ lie in a closed cube $Q$ of side $L$. Let $\varepsilon > 0$, and take $\delta$ from the hypothesis. Cut $Q$ into $s^m$ closed cubes of side $L/s$, where $s$ is so large that their diameter $\sqrt{m} \, L/s$ is less than $\delta$. Let $q$ be one of the small cubes. By @eq:msrd-cubes the set $f(A \cap q)$ has a diameter of at most $d = \varepsilon (\sqrt{m} \, L)^k s^{-k}$. So it lies in a closed cube of side $2d$ with the volume $(2d)^n$. So $f(A)$ is covered by cubes with the total volume at most
$$ s^m \cdot (2\varepsilon)^n (\sqrt{m} \, L)^{kn} s^{-kn} \leq (2\varepsilon)^n (\sqrt{m} \, L)^{kn} , $$
because $m - kn \leq 0$. Here $\varepsilon$ is arbitrary. So $f(A)$ has measure zero.
:::

@fig:msrd-cubes shows the count in the plane. The hypothesis is needed only on pieces: it is enough that $A$ is a countable union of bounded sets, and that each of them has its own numbers $\delta$.

::: figure fig:msrd-cubes {fig=g9-msrd-cubes width=0.95}
A set $A$ in a grid of squares of side $1/s$, and the images of the marked squares on the line. Each image has a length of at most a constant times $\varepsilon/s^2$. Even if all $s^2$ squares are marked, the sum is at most this constant times $\varepsilon$.
:::

::: pitfall pit:msrd-one-epsilon (One constant is not enough)
The identity map of $[0, 1]^m$ satisfies $|f(x) - f(y)| \leq 1 \cdot |x - y|$. Here $k = 1$ and $n = m$, so $kn = m$. But the image has volume $1$. The volume becomes $0$ only because each $\varepsilon$ is allowed.
:::

If $kn > m$, one constant is enough, since the factor $s^{m-kn}$ goes to $0$. The proof in G4 used this surplus.

::: check chk:msrd-small-sets
1. Let $A = \{ 1/j : j \geq 1 \} \subseteq \mathbb{R}$ and $f(1/j) = 1/j^2$. Is the hypothesis of @lem:msrd-cubes true for $k = 1$?
2. Why must the set $S$ in @lem:msrd-slices be more than an arbitrary set? Where does the proof use compact sets?
3. How many squares of side $1/s$ of the grid can a line segment of length $1$ meet, up to a constant factor? Which bound on $|f(x) - f(y)|$ is then enough for a map from the segment to the line?
:::
