---
title: Hausdorff measure is volume
---

By N6 the measure $\mathcal{H}^n$ is a constant times Lebesgue measure on $\mathbb{R}^n$. This section shows that the constant is $1$. The isodiametric inequality gives one half. The other half needs covers without waste.

## Filling an open set with balls

::: lemma lem:hcov-fill (Disjoint balls fill an open set)
Let $U \subset \mathbb{R}^n$ be open and $\delta > 0$. There are countably many disjoint closed balls $\overline{B}_1, \overline{B}_2, \dots \subset U$ with diameters at most $\delta$ and with $\big| U \setminus \bigcup_j \overline{B}_j \big| = 0$.
:::

::: proof
*Plan.* Finitely many disjoint balls fill a fixed part of $U$. What is left is open again, so we repeat the step.

*Step 1.* Let $0 < |U| < \infty$. Choose a compact set $K \subset U$ with $|K| \ge \frac12 |U|$. Each point of $K$ is the center of an open ball in $U$ with a diameter of at most $\delta$, and finitely many of these balls cover $K$. By part 1 of @thm:ldiff-vitali-lemma some of them, $B_1, \dots, B_k$, are disjoint with $|K| \le 3^n \sum_i |B_i|$. Replace each $B_i$ by the closed ball with the same center and half the radius. These closed balls are disjoint, they lie in $U$, and their total volume is at least $\theta |U|$ with
$$ \theta = 2^{-n} \cdot 3^{-n} \cdot \tfrac12 > 0 . $$

*Step 2.* Finitely many closed balls form a closed set, so the rest $U_1$ of $U$ is open, and $|U_1| \le (1 - \theta) |U|$. Apply step 1 to $U_1$, then to the rest $U_2$, and so on. After $k$ rounds at most the volume $(1 - \theta)^k |U|$ is left. This tends to $0$, so all balls of all rounds together fill $U$ up to a null set. If some rest has the measure $0$, we stop.

*Step 3.* Let $|U| = \infty$. A sphere with the radius $k$ has measure $0$, since it lies between balls of the volumes $\omega_n (k \pm \varepsilon)^n$. So up to a null set $U$ is the disjoint union of the open sets $U \cap \{ k - 1 < |x| < k \}$ for $k = 1, 2, \dots$. Fill each of them.
:::

@fig:hcov-fill shows three rounds. The number $\theta$ is small, but it depends on nothing except $n$, and this is all the proof needs.

::: figure fig:hcov-fill {fig=n20-hcov-fill width=0.95}
An open L-shaped set of area $3$ after one, two and three rounds of disjoint discs. In each round every square of a grid that lies in the open rest gets its inscribed disc, and each round has a finer grid. The part of the area that is not covered goes down from round to round. It never reaches $0$ after finitely many rounds.
:::

## The constant is 1

::: theorem thm:hcov-lebesgue (Hausdorff measure and Lebesgue measure)
For every set $A \subset \mathbb{R}^n$ and every $\delta \in (0, \infty]$,
$$ \mathcal{H}^n_\delta(A) = \mathcal{H}^n(A) = \mathcal{S}^n(A) = |A| . $$ {#eq:hcov-lebesgue}
:::

::: proof
*Lower bound.* Let nonempty sets $U_j$ cover $A$. By @thm:hcov-isodiametric
$$ |A| \le \sum_j |U_j| \le \sum_j \omega_n 2^{-n} (\operatorname{diam} U_j)^n . $$
The infimum over the covers gives $|A| \le \mathcal{H}^n_\delta(A) \le \mathcal{H}^n(A) \le \mathcal{S}^n(A)$, with @prop:hcov-spherical at the end.

*Null sets.* Let $|Z| = 0$. Then $Z$ lies in a Borel set of Lebesgue measure $0$, and $\mathcal{H}^n(Z) = 0$ by part 2 of @prop:haus-lebesgue-line. So $\mathcal{S}^n(Z) \le 2^n \mathcal{H}^n(Z) = 0$.

*Upper bound.* We can assume $|A| < \infty$. Let $\varepsilon > 0$, and let $U \supset A$ be open with $|U| \le |A| + \varepsilon$. For $\delta > 0$ take the balls $\overline{B}_j$ with radii $r_j$ from @lem:hcov-fill, and let $Z$ be the rest of $U$. Then
$$ \mathcal{S}^n_\delta(A) \le \mathcal{S}^n_\delta(Z) + \sum_j \omega_n r_j^n = \sum_j |\overline{B}_j| \le |U| \le |A| + \varepsilon . $$ {#eq:hcov-upper}
Let $\delta \to 0$ and then $\varepsilon \to 0$ to get $\mathcal{S}^n(A) \le |A|$.
:::

This proves what N6 stated: without the constant in front, $\mathcal{H}^n$ is $2^n / \omega_n$ times Lebesgue measure. In particular the number $4/\pi$ of @sec:hcov-opening is the infimum over all covers of a disc of area $1$ by small sets. The first equality in @eq:hcov-lebesgue is special to $s = n$. For $s < n$ the numbers $\mathcal{H}^s_\delta(A)$ usually grow as $\delta$ goes to $0$.

::: example ex:hcov-square-cover (Covering the unit square by discs)
How do you cover the square $[0, 1]^2$ by discs whose areas add up to nearly $1$? Start with a grid of small squares. The disc around a square with side $h$ has the area $\frac\pi2 h^2$, so covering all small squares costs $\frac\pi2 = 1.571$ in total.

Now put the inscribed disc in each small square instead. These discs are disjoint, they fill the part $\frac\pi4$ of the area, and the area $1 - \frac\pi4 = 0.215$ is left. Lay a much finer grid over the rest, and do the same with the squares inside the rest. After $k$ rounds an area near $(1 - \frac\pi4)^k$ is left. Cover it with squares of a last grid and the discs around them. The discs of all rounds have the total area
$$ 1 + \Big( \frac\pi2 - 1 \Big) \Big( 1 - \frac\pi4 \Big)^k $$ {#eq:hcov-square-cover}
up to an error that gets as small as we like with finer grids. For $k = 0, 1, 2, 3$ this is $1.571$, $1.122$, $1.026$ and $1.006$.
:::

The theorem also holds inside a plane. Let $V \subset \mathbb{R}^n$ be a linear subspace of dimension $m$. An isometry of $V$ onto $\mathbb{R}^m$ keeps $\mathcal{H}^m$ by @prop:haus-lipschitz, since intersecting the sets of a cover with $V$ does not increase their diameters. So $\mathcal{H}^m$ on $V$ is Lebesgue measure of dimension $m$. For example, $\mathcal{H}^1$ of a segment in $\mathbb{R}^n$ is its length, and $\mathcal{H}^2$ of a triangle in $\mathbb{R}^3$ is its area. Chapter 3 treats curved surfaces.

::: check chk:hcov-lebesgue
1. What is $\mathcal{H}^2$ of the surface of a cube with side $1$? What is $\mathcal{H}^3$ of this surface?
2. Find the constant $\theta$ of the proof for $n = 2$. How many rounds make the rest smaller than half of $|U|$, by this estimate?
3. Where does the proof of @thm:hcov-lebesgue use the isodiametric inequality, and where the lemma of Vitali?
:::
