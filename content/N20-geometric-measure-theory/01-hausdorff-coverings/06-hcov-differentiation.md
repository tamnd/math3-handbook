---
title: The derivative of a measure
---

N6 differentiated an integral with respect to Lebesgue measure. Here both measures are general, so the maximal function of N6 is not available. The filling theorem takes its place.

## The quotient on small balls

Let $\mu$ and $\nu$ be Radon measures on an open set $\Omega \subset \mathbb{R}^n$. The *support* $\operatorname{supp} \mu$ is the set of the $x \in \Omega$ with $\mu(\overline{B}(x, r)) > 0$ for every small $r > 0$. Its complement is a countable union of balls of measure $0$, so it is a null set for $\mu$.

::: definition def:hcov-derivative (Derivative of a measure)
For $x \in \operatorname{supp} \mu$ let
$$ \overline{D}_\mu \nu(x) = \limsup_{r \to 0} \frac{\nu(\overline{B}(x, r))}{\mu(\overline{B}(x, r))} , \qquad \underline{D}_\mu \nu(x) = \liminf_{r \to 0} \frac{\nu(\overline{B}(x, r))}{\mu(\overline{B}(x, r))} . $$ {#eq:hcov-derivative}
If both are equal, then their common value $D_\mu \nu(x) \in [0, \infty]$ is the **derivative of a measure** $\nu$ by the measure $\mu$ at $x$.
:::

Open balls give the same numbers. An open ball is the union of the closed balls with the same center and smaller radii, and a closed ball is the intersection of the open ones with larger radii. So each quotient of one kind is a limit of quotients of the other kind.

::: lemma lem:hcov-derivative-bounds (Bounds from the quotient)
Let $A \subset \operatorname{supp} \mu$ be any set and let $0 < \alpha < \infty$.

1. If $\underline{D}_\mu \nu(x) \le \alpha$ for all $x \in A$, then $\nu(A) \le \alpha \, \mu(A)$.
2. If $\overline{D}_\mu \nu(x) \ge \alpha$ for all $x \in A$, then $\nu(A) \ge \alpha \, \mu(A)$.
:::

::: proof
*Part 1.* Let $\mu(A) < \infty$ and $\varepsilon > 0$. Take an open set $U \supset A$ with $\mu(U) \le \mu(A) + \varepsilon$. Each $x \in A$ is the center of arbitrarily small balls $\overline{B} \subset U$ with $\nu(\overline{B}) \le (\alpha + \varepsilon) \mu(\overline{B})$. By @thm:hcov-fill-radon *for the measure* $\nu$, countably many disjoint balls $\overline{B}_j$ of this kind cover $A$ up to a null set of $\nu$. So
$$ \nu(A) \le \sum_j \nu(\overline{B}_j) \le (\alpha + \varepsilon) \sum_j \mu(\overline{B}_j) \le (\alpha + \varepsilon) \, \mu(U) \le (\alpha + \varepsilon) ( \mu(A) + \varepsilon ) . $$
Let $\varepsilon \to 0$.

*Part 2.* Let $\nu(A) < \infty$ and $0 < \varepsilon < \alpha$. Take an open set $U \supset A$ with $\nu(U) \le \nu(A) + \varepsilon$, and use balls with $\nu(\overline{B}) \ge (\alpha - \varepsilon) \mu(\overline{B})$. Fill $A$ for the measure $\mu$. In the same way $(\alpha - \varepsilon) \mu(A) \le \nu(A) + \varepsilon$.
:::

Both functions in @eq:hcov-derivative are Borel functions on $\operatorname{supp} \mu$. For fixed $r$ and $x_k \to x$ we have $\limsup_k 1_{\overline{B}(x_k, r)} \le 1_{\overline{B}(x, r)}$. As in @eq:hcov-usc this gives $\limsup_k \mu(\overline{B}(x_k, r)) \le \mu(\overline{B}(x, r))$ if the balls stay in one compact subset of $\Omega$. So the measure of the ball is an upper semicontinuous function of its center. As a function of $r$ it is continuous from the right, so in the upper and lower limits it is enough to take rational $r$.

## The theorem

::: theorem thm:hcov-differentiation (Differentiation of Radon measures)
Let $\mu$ and $\nu$ be Radon measures on an open set $\Omega \subset \mathbb{R}^n$.

1. For $\mu$-almost every $x$ the derivative $D_\mu \nu(x)$ exists and is finite.
2. Let $S$ be the set of the points $x \in \Omega \setminus \operatorname{supp} \mu$ and of the points of $\operatorname{supp} \mu$ with $D_\mu \nu(x) = \infty$. Then $\mu(S) = 0$, and for every Borel set $B \subset \Omega$
$$ \nu(B) = \int_B D_\mu \nu \, d\mu + \nu(B \cap S) . $$ {#eq:hcov-decomposition}
:::

So $D_\mu \nu$ is the density of the absolutely continuous part of $\nu$, and the restriction $\nu \llcorner S$ is the singular part. If $\nu$ is absolutely continuous for $\mu$, then $\nu(B) = \int_B D_\mu \nu \, d\mu$.

::: proof
The space $\Omega$ is a countable union of open sets $\Omega'$ with compact closure in $\Omega$. So in all statements on null sets we can work in one $\Omega'$, where $\mu$ and $\nu$ are finite.

*Part 1.* Let $A = \{ x \in \Omega' : \overline{D}_\mu \nu(x) = \infty \}$. By @lem:hcov-derivative-bounds $\mu(A) \le \frac1\alpha \nu(\Omega')$ for every $\alpha > 0$, so $\mu(A) = 0$. Now let $0 < a < b$ be rational, and let $A_{ab}$ be the set of the $x \in \Omega'$ with $\underline{D}_\mu \nu(x) \le a$ and $\overline{D}_\mu \nu(x) \ge b$. The lemma gives
$$ b \, \mu(A_{ab}) \le \nu(A_{ab}) \le a \, \mu(A_{ab}) < \infty , $$
so $\mu(A_{ab}) = 0$. Outside the countable union of these null sets the derivative exists and is finite.

*Part 2, absolutely continuous $\nu$.* Let $\nu \ll \mu$, write $f = D_\mu \nu$, and let $B \subset \Omega'$ be a Borel set. The points where $f$ does not exist or is infinite form a null set for $\mu$, and so for $\nu$. By part 1 of the lemma, $\nu(\{ f = 0 \} \cap B) \le \alpha \, \mu(\Omega')$ for every $\alpha > 0$, so this number is $0$. For $t > 1$ and $m \in \mathbb{Z}$ let $B_m = \{ x \in B : t^m \le f(x) < t^{m+1} \}$. The lemma gives $t^m \mu(B_m) \le \nu(B_m) \le t^{m+1} \mu(B_m)$, so
$$ \frac1t \int_{B_m} f \, d\mu \le \nu(B_m) \le t \int_{B_m} f \, d\mu . $$
Add over $m$ and let $t \to 1$. This is $\nu(B) = \int_B f \, d\mu$.

*Part 2, general $\nu$.* By @thm:radn-lebesgue-decomposition we have $\nu = \nu_a + \nu_s$ with $\nu_a \ll \mu$, and there is a Borel set $Z$ with $\mu(Z) = 0$ and $\nu_s(\Omega \setminus Z) = 0$. Let $E$ be the set of the $x \in \Omega' \cap \operatorname{supp} \mu \setminus Z$ with $\overline{D}_\mu \nu_s(x) \ge \alpha > 0$. The lemma gives $\alpha \, \mu(E) \le \nu_s(E) = 0$. So $D_\mu \nu_s = 0$ and $D_\mu \nu = D_\mu \nu_a$ at $\mu$-almost every point, and $\nu_a(B) = \int_B D_\mu \nu \, d\mu$.

It remains to show $\nu_s = \nu \llcorner S$. By part 1 we have $\mu(S) = 0$, so $\nu_a(S) = 0$. For $k \ge 1$ let $E_k$ be the set of the $x \in \Omega' \cap Z \cap \operatorname{supp} \mu$ with $\underline{D}_\mu \nu(x) \le k$. Then $\nu(E_k) \le k \, \mu(Z) = 0$. The union of all $E_k$ is $(\Omega' \cap Z) \setminus S$, so $\nu_s(\Omega' \setminus S) = 0$.
:::

::: example ex:hcov-point-mass (A point mass and a density)
On the line let $\mu$ be Lebesgue measure and $\nu = \delta_0 + f \, dx$ with $f(x) = 1$ for $x < 0$ and $f(x) = 3$ for $x \ge 0$. For $x \ne 0$ and $r < |x|$ the quotient is $f(x)$, so $D_\mu \nu(x) = f(x)$. At $x = 0$ it is
$$ \frac{\nu([-r, r])}{2r} = \frac{1 + r + 3r}{2r} = 2 + \frac{1}{2r} \to \infty . $$
So $S = \{ 0 \}$ and $\nu \llcorner S = \delta_0$. Without the point mass the derivative at $0$ is $2$, the mean of the one-sided values. It is not $f(0) = 3$, and this is allowed at a single point.

In the other order, $D_\nu \mu(x) = 1 / f(x)$ for $x \ne 0$ and $D_\nu \mu(0) = 0$. Here no singular part exists, since $\mu \ll \nu$.
:::

::: corollary cor:hcov-lebesgue-points (Lebesgue points for a Radon measure)
Let $\mu$ be a Radon measure on $\Omega$, let $1 \le p < \infty$, and let $f \colon \Omega \to \mathbb{R}^N$ be a Borel function with $\int_K |f|^p \, d\mu < \infty$ for every compact $K \subset \Omega$. Then for $\mu$-almost every $x$
$$ \lim_{r \to 0} \frac{1}{\mu(\overline{B}(x, r))} \int_{\overline{B}(x, r)} |f(y) - f(x)|^p \, d\mu(y) = 0 . $$ {#eq:hcov-lebesgue-points}
:::

::: proof
For $q \in \mathbb{Q}^N$ the measure $\nu_q = |f - q|^p \mu$ is a Radon measure with $\nu_q \ll \mu$. By @thm:hcov-differentiation and the uniqueness in @thm:radn-radon-nikodym, $D_\mu \nu_q(x) = |f(x) - q|^p$ for $\mu$-almost every $x$. Let $x$ be a point where this holds for all of the countably many $q$. Since $|f(y) - f(x)|^p \le 2^{p-1} \big( |f(y) - q|^p + |q - f(x)|^p \big)$, the upper limit of the means in @eq:hcov-lebesgue-points is at most $2^p |f(x) - q|^p$. This is as small as we like for a suitable $q$.
:::

For $f = 1_E$ with a Borel set $E \subset \Omega$ we get
$$ \lim_{r \to 0} \frac{\mu(E \cap \overline{B}(x, r))}{\mu(\overline{B}(x, r))} = 1_E(x) \qquad \text{for } \mu\text{-almost every } x \in \Omega . $$ {#eq:hcov-density-points}
So a small ball around a typical point of $E$ is almost filled by $E$, as far as $\mu$ can see.

::: check chk:hcov-differentiation
1. Let $\mu = \delta_0$ and let $\nu$ be Lebesgue measure on the line. Find $\operatorname{supp} \mu$, $D_\mu \nu$ and $S$.
2. Let $\mu$ be Lebesgue measure on $\mathbb{R}^2$ and $\nu = \mathcal{H}^1 \llcorner L$ for a line $L$. Find $D_\mu \nu(x)$ for all $x$.
3. In part 1 of @lem:hcov-derivative-bounds we fill $A$ for $\nu$ and not for $\mu$. Which inequality of the proof would fail otherwise?
:::
