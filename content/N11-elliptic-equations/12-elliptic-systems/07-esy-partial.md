---
title: Regular almost everywhere
---

## The scaled energy

Let $u \in H^1(U; \mathbb{R}^N)$ and $B_r(x) \subset U$. We measure the energy in small balls by
$$ E(x, r) = r^{2 - n} \int_{B_r(x)} |\nabla u|^2 \, dy . $$ {#eq:esy-scaled-energy}
This number does not depend on the unit of length: for $v(y) = u(x + ry)$ it is $\int_{B_1} |\nabla v|^2 \, dy$. By Poincaré's inequality it bounds the mean square of $u - u_{x,r}$, where $u_{x,r}$ is the mean of $u$ over $B_r(x)$:
$$ \frac{1}{|B_r|} \int_{B_r(x)} |u - u_{x,r}|^2 \, dy \le C_P \, E(x, r) , \qquad C_P = C_P(n) . $$ {#eq:esy-poincare}
For the hedgehog $E(0, r) = 8\pi$ for all $r$. At all other points $E(x, r) \to 0$. We will show that this is the general picture. If $E(x, r)$ is small for *one* radius, then it goes to $0$ like a power of the radius. And it can stay away from $0$ only on a small set.

In this section $A(x, z)$ depends on $x \in U$ and $z \in \mathbb{R}^N$. We assume the Legendre condition with $a_0$, the bound $a_1$, and that the coefficients are uniformly continuous on $U \times \mathbb{R}^N$. Then there is an increasing concave function $\chi \colon [0, \infty) \to [0, 2 a_1]$ with $\chi(t) \to 0$ as $t \to 0$ and
$$ |A(x, z) - A(y, w)| \le \chi \big( |x - y|^2 + |z - w|^2 \big) . $$ {#eq:esy-modulus}
To find it, let $\chi_0(t)$ be the supremum of the left side over all pairs of points with $|x - y|^2 + |z - w|^2 \le t$. It increases, it is at most $2 a_1$, and it goes to $0$ as $t \to 0$. Let $\chi$ be the infimum of all functions $\alpha + \beta t$ with $\alpha, \beta \ge 0$ that are above $\chi_0$. If $\chi_0 \le \alpha$ on $[0, \delta]$, then $\alpha + \frac{2 a_1}{\delta} t$ is one of them. So $\chi(t) \to 0$.

## Small energy is enough

::: lemma lem:esy-meyers (Higher integrability for systems)
Let $A$ be measurable on $B_R$ with the Legendre condition and the constants $a_0$, $a_1$. There are $p > 2$ and $C$ that depend only on $n$, $N$, $a_0$ and $a_1$ such that for each weak solution $u \in H^1(B_R; \mathbb{R}^N)$ of $\operatorname{div}(A \nabla u) = 0$ in $B_R$
$$ \Big( \frac{1}{|B_{R/2}|} \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{1/p} \le C \Big( \frac{1}{|B_R|} \int_{B_R} |\nabla u|^2 \, dx \Big)^{1/2} . $$ {#eq:esy-meyers}
:::

::: proof
As for @thm:ecz-meyers we may take $R = 1$. For a ball $B_{2r}(x) \subset B_1$ use @lem:esy-caccioppoli (a), where $m$ is the mean of $u$ over $B_{2r}(x)$. Then apply @cor:esm-sobolev-poincare to each component, with $s = \frac{2n}{n+2}$. The result is the reverse Hölder inequality @eq:ecz-meyers-reverse with $f = 0$, and @lem:ecz-gehring for $g = |\nabla u|^s$, $q = \frac2s$ and $h = 0$ gives the claim.
:::

::: lemma lem:esy-small-energy (Small energy decays)
Let $A(x, z)$ be as above, let $u \in H^1(U; \mathbb{R}^N)$ be a weak solution of $\operatorname{div}(A(x, u) \nabla u) = 0$ in $U$, and let $0 < \gamma < 1$. There are $\varepsilon > 0$, $R_0 \in (0, 1]$ and $C$ that depend only on $n$, $N$, $a_0$, $a_1$, $\chi$ and $\gamma$ with the following property. If $B_R(x_0) \subset U$, $R \le R_0$ and $E(x_0, R) \le \varepsilon$, then
$$ E(x_0, r) \le C \Big( \frac rR \Big)^{2\gamma} E(x_0, R) \qquad \text{for } 0 < r \le R . $$ {#eq:esy-small-energy}
:::

*Plan.* Freeze the coefficients at $x_0$ and at the mean value of $u$. The error is large only where $u$ is far from its mean, and by @eq:esy-poincare this happens only on a small part of the ball. A square integrable function could still have all its energy there. But $|\nabla u|$ is in $L^p$ with $p > 2$, and this excludes it.

::: proof
All balls have the center $x_0$, and $E(r) = E(x_0, r)$. The coefficients $\tilde A(x) = A(x, u(x))$ are measurable. Let $m$ be the mean of $u$ over $B_R$, and let $A_0 = A(x_0, m)$. Then $-\operatorname{div}(A_0 \nabla u) = -\operatorname{div} F$ with $F = (A_0 - \tilde A) \nabla u$.

*The error.* Let $g(x) = |x - x_0|^2 + |u(x) - m|^2$. By @eq:esy-modulus $|F| \le \chi(g) |\nabla u|$. Take $p$ from @lem:esy-meyers. By Hölder's inequality with the exponents $\frac p2$ and $\frac{p}{p-2}$
$$ \int_{B_{R/2}} |F|^2 \, dx \le \Big( \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{\frac2p} \Big( \int_{B_{R/2}} \chi(g)^{\frac{2p}{p-2}} \, dx \Big)^{\frac{p-2}{p}} . $$
By @eq:esy-meyers the first factor is at most $C R^{n (\frac2p - 1)} \int_{B_R} |\nabla u|^2 \, dx$. In the second factor $\chi^{\frac{2p}{p-2}} \le C \chi$, because $\chi \le 2 a_1$ and the exponent is above $1$. The function $\chi$ is concave and $g > 0$ for $x \ne x_0$. By Jensen's inequality (@prop:lsp-jensen) for $-\chi$ and by @eq:esy-poincare
$$ \frac{1}{|B_R|} \int_{B_R} \chi(g) \, dx \le \chi \Big( \frac{1}{|B_R|} \int_{B_R} g \, dx \Big) \le \chi \big( R^2 + C_P E(R) \big) . $$
The powers of $R$ cancel. With $\kappa = \chi \big( R^2 + C_P E(R) \big)^{\frac{p-2}{p}}$ we have
$$ \int_{B_{R/2}} |F|^2 \, dx \le C \kappa \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esy-small-error}
*One step.* By @eq:esy-comparison-size on $B_{R/2}$ and @eq:esy-small-error there is a constant $K \ge 1$ with
$$ \int_{B_r} |\nabla u|^2 \, dx \le K \Big( \Big( \frac rR \Big)^n + \kappa \Big) \int_{B_R} |\nabla u|^2 \, dx \qquad \text{for } r \le R . $$
For $r > \frac R2$ this is trivial if $K \ge 2^n$. Multiply by $r^{2-n}$, with $r = \tau R$: $E(\tau R) \le K ( \tau^2 + \tau^{2-n} \kappa ) \, E(R)$. Choose first $\tau \in (0, \frac12)$ with $2K \tau^2 \le \tau^{2\gamma}$. This is possible because $\gamma < 1$. Then choose $\varepsilon$ and $R_0$ so small that $\chi(R_0^2 + C_P \varepsilon)^{\frac{p-2}{p}} \le \tau^n$. Now $E(R) \le \varepsilon$ and $R \le R_0$ imply
$$ E(\tau R) \le 2 K \tau^2 E(R) \le \tau^{2\gamma} E(R) . $$
*All radii.* The right side is at most $\varepsilon$ again. So we can repeat the step for $\tau R$, $\tau^2 R$ and so on, and $E(\tau^k R) \le \tau^{2\gamma k} E(R)$. For $\tau^{k+1} R < r \le \tau^k R$ we have $E(r) \le \tau^{2 - n} E(\tau^k R) \le \tau^{2 - n - 2\gamma} (\frac rR)^{2\gamma} E(R)$.
:::

## The set of large density

::: lemma lem:esy-density-set (The set of large density)
Let $g \in L^1(U)$ be nonnegative and $0 \le s < n$. Then
$$ S = \Big\{ x \in U : \limsup_{r \to 0} \, r^{-s} \int_{B_r(x)} g \, dy > 0 \Big\} \qquad \text{satisfies} \quad \mathcal{H}^s(S) = 0 . $$ {#eq:esy-density-set}
:::

Here $\mathcal{H}^s$ is the [[hausdorff-measure|Hausdorff measure]] of N6. For $s = 0$ the set $S$ is empty.

::: proof
Extend $g$ by $0$ to $\mathbb{R}^n$. For $\eta > 0$ let $S_\eta$ be the set of the points where the upper limit is above $\eta$. By Lebesgue's theorem (@thm:ldiff-lebesgue-differentiation) for almost all $x$ the integral is at most $C_x r^n$ for small $r$. Since $s < n$, these points are not in $S$. So $|S_\eta| = 0$.

Let $\delta, \kappa > 0$. Since $|S_\eta| = 0$, there is an open set $V$ with $S_\eta \subset V \subset U$ and $\int_V g \, dx < \kappa$. For each $x \in S_\eta$ there is a ball $B_r(x) \subset V$ with $10 r \le \delta$ and $\int_{B_r(x)} g \, dy > \eta r^s$. By Vitali's lemma (part 2 of @thm:ldiff-vitali-lemma) countably many of these balls, $B_{r_k}(x_k)$, are disjoint, and the balls $B_{5 r_k}(x_k)$ cover $S_\eta$. So
$$ \mathcal{H}^s_\delta(S_\eta) \le \sum_k (10 r_k)^s \le \frac{10^s}{\eta} \sum_k \int_{B_{r_k}(x_k)} g \, dy \le \frac{10^s}{\eta} \int_V g \, dy \le \frac{10^s \kappa}{\eta} . $$
Let $\kappa \to 0$ and then $\delta \to 0$: $\mathcal{H}^s(S_\eta) = 0$. The set $S$ is the union of the sets $S_{1/j}$, $j = 1, 2, \dots$
:::

## The theorem

::: theorem thm:esy-partial (Partial regularity)
Let $U \subset \mathbb{R}^n$ be open. Let $A(x, z)$ satisfy the Legendre condition with $a_0$, and let its coefficients be bounded and uniformly continuous on $U \times \mathbb{R}^N$. Let $u \in H^1(U; \mathbb{R}^N)$ be a weak solution of $\operatorname{div}(A(x, u) \nabla u) = 0$ in $U$, and let
$$ S = \Big\{ x \in U : \limsup_{r \to 0} \, r^{2 - n} \int_{B_r(x)} |\nabla u|^2 \, dy > 0 \Big\} . $$ {#eq:esy-singular-set}
Then $S$ is closed in $U$, and $\mathcal{H}^{n-2}(S) = 0$. After a change on a null set, $u$ is Hölder continuous on each compact subset of $U \setminus S$, with every exponent $\gamma < 1$.
:::

::: proof
*The size.* This is @lem:esy-density-set with $g = |\nabla u|^2$ and $s = n - 2$.

*The rest.* Let $x_0 \in U \setminus S$ and $0 < \gamma < 1$, and take $\varepsilon$ and $R_0$ from @lem:esy-small-energy. Since $E(x_0, r) \to 0$, there is $R \le R_0$ with $\bar B_R(x_0) \subset U$ and $E(x_0, R) < \varepsilon$. For fixed $R$ the integral of $|\nabla u|^2$ over $B_R(y)$ is continuous in $y$, by @thm:mct-dominated. So there is $\rho > 0$ such that $B_R(y) \subset U$ and $E(y, R) < \varepsilon$ for all $y \in B_\rho(x_0)$. The lemma gives
$$ E(y, r) \le C \varepsilon \Big( \frac rR \Big)^{2\gamma} \qquad \text{for all } y \in B_\rho(x_0) , \ 0 < r \le R . $$
In particular no point of $B_\rho(x_0)$ is in $S$, and so $S$ is closed in $U$. By @eq:esy-poincare
$$ \int_{B_r(y)} |u - u_{y,r}|^2 \, dx \le \omega_n r^n \, C_P \, E(y, r) \le C \varepsilon R^{-2\gamma} \, r^{n + 2\gamma} . $$
This is the hypothesis of @thm:esc-campanato for each component, with $V = B_\rho(x_0)$. So $u$ is Hölder continuous with the exponent $\gamma$ near $x_0$. A compact subset of $U \setminus S$ is covered by finitely many such balls.
:::

This kind of result is called **partial regularity**: the solution is regular outside of a closed set that is small. The set $S$ is the **singular set** of $u$. It is also the set of the points that have no neighborhood where $u$ is continuous. Indeed, if $u$ is continuous near $x$, then @lem:esy-caccioppoli (a) with $m = u(x)$ gives $E(x, r) \le C \sup_{B_{2r}(x)} |u - u(x)|^2 \to 0$.

::: figure fig:esy-density {fig=n11-esy-density width=0.95}
The scaled energy for $n = 3$ on logarithmic axes. (a) The hedgehog $\frac{x}{|x|}$: at the singular point $E(0, r) = 8\pi$ for all $r$, and at a point $x$ with $|x| = 1$ it falls like $r^2$. (b) De Giorgi's field $x |x|^{-\gamma}$ at $0$: here $E(0, r) = 34.86 \, r^{2 - 2\gamma}$ grows as $r \to 0$.
:::

What does the theorem say about the examples? For the hedgehog $S = \{0\}$, and $\mathcal{H}^{n-2}(\{0\}) = 0$ for $n \ge 3$. In De Giorgi's example $S = \{0\}$ too. But this linear system is not covered by the theorem, since $A(x)$ is not continuous. For a linear system with continuous coefficients there is no term with $u$ in $g$, the smallness of $\kappa$ is a condition on $R$ only, and $S$ is empty.

::: remark rem:esy-partial-better (Refinements)
1. If $u$ is bounded, then it is enough that $A$ is continuous on $\bar U \times \mathbb{R}^N$ with bounded $U$. The values of $A$ for large $|z|$ play no role.
2. If the coefficients are Hölder continuous in $x$ and $z$, then $A(x, u(x))$ is Hölder continuous on compact subsets of $U \setminus S$. By @thm:esy-linear $\nabla u$ is Hölder continuous there. If $A$ is smooth, then $u$ is smooth in $U \setminus S$, step by step.
3. The set is a little smaller than the theorem says. For $p$ from @lem:esy-meyers Hölder's inequality gives $E(x, r) \le C \big( r^{p - n} \int_{B_r(x)} |\nabla u|^p \, dy \big)^{2/p}$, and $|\nabla u|^p$ is integrable on compact subsets. If $p < n$, then $\mathcal{H}^{n-p}(S) = 0$ by @lem:esy-density-set. If $p \ge n$, then $S$ is empty.
:::

::: check chk:esy-partial
1. Let $n = 3$. Can $S$ be a curve of length $1$? Can it be a Cantor set of dimension $\frac12$?
2. Compute $E(0, r)$ for $u(x) = Mx$ with a constant matrix $M$.
3. Where does the proof of @lem:esy-small-energy use $p > 2$?
4. Why do we need the uniform continuity of $A$ in $z$, and not only continuity?
:::
