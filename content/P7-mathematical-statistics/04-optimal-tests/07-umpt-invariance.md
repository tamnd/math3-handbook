---
title: Tests that respect a symmetry
---

The theorem on unbiased tests is about one number $\theta$. The F test of P2 asks whether several means are equal. This problem has a symmetry: it does not change if we rotate, shift or rescale the data in a suitable way.

## Invariant tests

Let a group $G$ act on the sample space $\mathcal{X}$ by measurable maps $x \mapsto g x$. We say that the *testing problem is invariant* under two conditions. For each $g$ and each $\theta$, the law of $g X$ under $P_\theta$ is again a law $P_{\bar g \theta}$ of the model. And $\bar g$ maps $\Theta_0$ onto $\Theta_0$ and $\Theta_1$ onto $\Theta_1$. Then a decision should not change with the units: two people who use different units should reach the same one. The *orbit* of a point $x$ is the set of all points $g x$ with $g \in G$.

::: definition def:umpt-invariant (Invariant tests and maximal invariants)
A test is an **invariant test** if $\phi(g x) = \phi(x)$ for all $x$ and all $g$. A measurable map $M$ on $\mathcal{X}$ is a **maximal invariant** if $M(x) = M(x')$ holds exactly if $x$ and $x'$ are on the same orbit of $G$.
:::

::: proposition prop:umpt-maximal-invariant (Tests from the maximal invariant) {lean="none: Mathlib has group actions and orbits, but no invariant tests"}
Let $M : \mathcal{X} \to \mathcal{Y}$ be a maximal invariant for an invariant testing problem.

1. A test $\phi$ is invariant if and only if $\phi = \psi \circ M$ for some function $\psi$ on $M(\mathcal{X})$.
2. Suppose that a measurable $s : \mathcal{Y} \to \mathcal{X}$ exists such that $s(M(x))$ is on the orbit of $x$ for every $x \in \mathcal{X}$. Then $\psi$ can be chosen measurable, on all of $\mathcal{Y}$.
3. The law of $M(X)$ is the same for $\theta$ and $\bar g \theta$.
:::

::: proof
*Part 1.* The function $\psi \circ M$ is constant on orbits. If $\phi$ is constant on orbits, let $\psi(M(x)) = \phi(x)$. This is well defined, because equal values of $M$ mean equal orbits. *Part 2.* The function $\psi = \phi \circ s$ is measurable, and $\psi(M(x)) = \phi(s(M(x))) = \phi(x)$. *Part 3.* We have $M(gX) = M(X)$, and $gX$ has the law $P_{\bar g \theta}$ if $X$ has the law $P_\theta$.
:::

The map $s$ chooses one point on each orbit. For the shifts $x \mapsto x + c \mathbf{1}$ of $\mathbb{R}^n$ a maximal invariant is $M(x) = (x_2 - x_1, \ldots, x_n - x_1)$, with $s(y) = (0, y_1, \ldots, y_{n - 1})$. If the choice is possible only outside a null set that all $g$ map to itself, remove this set first. The equation $\phi(gx) = \phi(x)$ is required for *all* $x$. If it holds only for almost every $x$, with a null set that depends on $g$, part 1 is not available.

By part 3 the law of $M$ depends only on the orbit of the parameter. Often this leaves one number, and a monotone likelihood ratio gives a best test.

## The F test

Let $Y$ have the law $N(\mu, \sigma^2 \mathbf{1}_n)$, where $\mu$ is in a linear subspace $V$ of $\mathbb{R}^n$ with the dimension $p$ and $\sigma > 0$ is unknown (@def:nlm-normal-linear-model). The hypothesis says that $\mu \in V_0$, for a linear subspace $V_0 \subset V$ with the dimension $p - q$. Let $q \ge 1$ and $p < n$. Let $Z_1$, $Z_2$ and $Z_3$ be the orthogonal projections of $Y$ to the part of $V$ that is orthogonal to $V_0$, to $V_0$, and to the space orthogonal to $V$. The F statistic of @thm:nlm-f-test is
$$ F = \frac{\lvert Z_1 \rvert^2 / q}{\lvert Z_3 \rvert^2/(n - p)} . $$ {#eq:umpt-f}

Let $G$ be the group of all maps $y \mapsto c K y + b$ with $c > 0$, $b \in V_0$, and an orthogonal matrix $K$ that maps $V$ onto $V$ and $V_0$ onto $V_0$. It changes $\mu$ to $c K \mu + b$ and $\sigma$ to $c \sigma$, so the problem is invariant. @fig:umpt-orbits shows three orbits in the smallest case.

::: figure fig:umpt-orbits {fig=p7-umpt-orbits width=0.62}
Orbits for $q = 1$ and $n - p = 1$ in the plane of $(Z_1, Z_3)$. The group rescales the plane and reflects it in both axes. Each of the three orbits is a pair of lines through $0$, without the point $0$. Dashed, dotted and solid lines belong to $F = 0.25$, $1$ and $4$. The test that rejects for $F > 4$ rejects in the tinted region.
:::

::: lemma lem:umpt-noncentral-mlr (The noncentral F laws have a monotone ratio) {lean="none: Mathlib has no F laws"}
Let $q, m \ge 1$. The laws $F(q, m, \lambda)$, $\lambda \ge 0$, have a monotone likelihood ratio: for $\lambda < \lambda'$ the ratio of the densities is strictly increasing on $(0, \infty)$.
:::

::: proof
Let $f$ have the law $F(q, m, \lambda)$ of @def:nlm-noncentral-chi-squared. By @prop:nlm-noncentral-mean the numerator is a mixture: if $J$ is Poisson with the mean $\lambda/2$, then given $J = j$ it is $\chi^2_{q + 2j}$, divided by $q$. So, given $J = j$, the variable $y = \frac{q f}{q f + m}$ has the beta law with the parameters $\frac q2 + j$ and $\frac m2$. Its density is
$$ e^{-\lambda/2} \, y^{q/2 - 1} (1 - y)^{m/2 - 1} \sum_{j = 0}^\infty b_j \lambda^j y^j , \qquad b_j = \frac{\Gamma(\frac{q + m}{2} + j)}{2^j \, j! \; \Gamma(\frac q2 + j) \, \Gamma(\frac m2)} > 0 . $$
The series converges for all $y$. So the ratio for $\lambda'$ and $\lambda$ is a constant times $r(y) = \sum_j b_j \lambda'^j y^j \big/ \sum_j b_j \lambda^j y^j$. For $\lambda = 0$ the denominator is $b_0$, and $r$ is strictly increasing. Let $\lambda > 0$. Then $r(y) = E_y (\lambda'/\lambda)^J$, where $J$ now has chances in proportion to $b_j \lambda^j y^j$. For $y < y'$ let $g(j)$ be the ratio of the chances of $j$ for $y'$ and $y$. It is a constant times $(y'/y)^j$, so it is strictly increasing in $j$, and $r(y') - r(y)$ is the covariance of $g(J)$ and $(\lambda'/\lambda)^J$ for $y$. By @eq:umpt-two-copies it is positive. Finally $y$ is a strictly increasing function of $f$, and the change of the variable cancels in the ratio.
:::

::: theorem thm:umpt-f-test (The F test is the best invariant test) {lean="none: Mathlib has no F laws and no normal linear model"}
Let $0 < \alpha < 1$, $q \ge 1$ and $p < n$. The test that rejects $\mu \in V_0$ for $F > F_{q, n - p, \alpha}$ is UMP with the level $\alpha$ among all tests that are invariant under $G$.
:::

::: proof
*The maximal invariant.* Let $M(y) = F$ if $Z_3 \ne 0$, $M(y) = \infty$ if $Z_3 = 0 \ne Z_1$, and $M(y) = -1$ if $Z_1 = Z_3 = 0$. The group multiplies $\lvert Z_1 \rvert$ and $\lvert Z_3 \rvert$ by the same number $c$, so $M$ is invariant. Let $M(y) = M(y')$, with the projections $Z_i$ and $Z_i'$. Then for some $c > 0$ we have $\lvert Z_1' \rvert = c \lvert Z_1 \rvert$ and $\lvert Z_3' \rvert = c \lvert Z_3 \rvert$. There is an orthogonal matrix $K$ that is the identity on $V_0$ and maps $c Z_1$ to $Z_1'$ and $c Z_3$ to $Z_3'$, each inside its own subspace. With $b = Z_2' - c Z_2$ we get $c K y + b = y'$. So $M$ is a maximal invariant.

*The choice of a point.* Let $e_1$ and $e_3$ be fixed unit vectors in the subspaces of $Z_1$ and $Z_3$. For $0 \le f < \infty$ let $s(f) = \sqrt{q f/(n - p)} \, e_1 + e_3$, and let $s(\infty) = e_1$ and $s(-1) = 0$. This map is measurable and $M(s(f)) = f$. By @prop:umpt-maximal-invariant every invariant test is $\psi(M)$ with a measurable $\psi$.

*The best test.* We have $Z_3 \ne 0$ almost surely. So $M = F$ has the law $F(q, n - p, \lambda)$ with $\lambda = \lvert \mu - P_0 \mu \rvert^2/\sigma^2$, where $P_0$ is the projection to $V_0$. The hypothesis is $\lambda = 0$. By @lem:umpt-noncentral-mlr and @thm:hyt-karlin-rubin the test that rejects for large $F$ is UMP among all tests that use $F$ only.
:::

For $q = 1$ this is the two-sided t test, which is also UMPU by a proof like that of @prop:umpt-t. For $q \ge 2$ the theorem compares it with invariant tests only.

::: example ex:umpt-batches (Do the batches differ?)
Six batches of a dye with five samples each give the mean square $11271.5$ between the batches and $2451.25$ within them. These are the data of @sec:unbi-random-effects [@davies1972]. In the model $X_{ij} = m + A_i + \varepsilon_{ij}$ all $A_i$ have the law $N(0, \sigma_A^2)$ and all $\varepsilon_{ij}$ the law $N(0, \sigma^2)$, independent. The batch means are independent with the variance $\sigma_A^2 + \sigma^2/5$, and independent of the variation inside the batches. So the F test with $F = 4.60$ is exact: $F \big/ (1 + 5 \sigma_A^2/\sigma^2)$ has the law $F_{5, 24}$. For $\sigma_A = 0$ the chance of $4.60$ or more is $0.0044$. The cut for the size $0.05$ is $2.621$. If the two variances are equal, the power is $P(F_{5, 24} > 2.621/6) = 0.818$. This is not the model of @thm:umpt-f-test, and we do not claim that the test is best here.
:::

## Hunt and Stein

Do we lose something with invariant tests only? For some groups we do not, if we judge a test by its smallest power. Let the group $G$ be locally compact with a complete separable metric. It is *amenable* if it has compact sets $A_1, A_2, \ldots$ of positive Haar measure such that, for every $g \in G$, the share of $A_k$ that lies in $g A_k$ tends to $1$. The intervals $[-k, k]$ show this for the shifts of $\mathbb{R}$. Compact and commutative groups are amenable, but the group of all invertible $d \times d$ matrices with $d \ge 2$ is not [@perezortiz2024].

::: theorem thm:umpt-hunt-stein (Hunt and Stein, stated from [@orbanz2024]) {lean="none: stated here without a proof"}
Let the group $G$ be amenable and act on the data, a Borel set in a Euclidean space, such that $(g, x) \mapsto g x$ is measurable. Let two sets of laws $\{P_\theta : \theta \in \Theta_0\}$ and $\{P_\theta : \theta \in \Theta_1\}$ be mapped onto themselves by $G$. Suppose that all these laws have densities for a σ-finite measure $\mu$ that $G$ does not change. Let a test have the largest value of $\inf_{\theta \in \Theta_1} E_\theta \phi$ among all tests with the level $\alpha$. Then there is a test $\phi'$ with the same property and with $\phi'(gx) = \phi'(x)$ for $\mu$-almost every $x$, for each $g \in G$.
:::

@exr:umpt-hunt-stein proves the theorem for the shifts along a line, with means of $\phi(gx)$ over larger and larger sets of $g$. The group of the F test is amenable: it is built from two commutative groups, the shifts by $V_0$ and the scales $c > 0$, and from a compact group of rotations and reflections. The measure $\lvert Z_3 \rvert^{-n} \, dy$ is σ-finite, does not change under the group, and all laws of the model have densities for it. So the theorem leads to this statement [@lehmann2009]: no test with the level $\alpha$ has a larger least power over the alternatives with $\lambda \ge \delta$ than the F test. We do not prove this. Two more steps are needed: a best test exists, and an almost invariant test agrees almost everywhere with an invariant one.

::: check chk:umpt-invariance
1. Let $G$ be the group of all rotations of $\mathbb{R}^n$ around $0$, with $n \ge 2$. Name a maximal invariant and a map $s$.
2. Let $n \ge 2$. What does the F statistic become in the case $q = 1$, $V_0 = \{0\}$ and $V$ the line through $(1, \ldots, 1)$?
3. Why is a test that rejects for large $\lvert Z_1 \rvert$ not invariant under the group $G$ of the F test?
:::
