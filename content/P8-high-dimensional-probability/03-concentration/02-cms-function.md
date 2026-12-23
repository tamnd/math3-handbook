---
title: Large sets fill the space
---

The half $\{ \xi_1 \le 0 \}$ of the sphere in $\mathbb{R}^{1000}$ has the measure $\frac12$. By @prop:cms-cap the points with $\xi_1 \le \frac1{10}$ have more than $0.99$. So the half and the points near it are almost everything. Do all sets with half of the measure have this property?

::: definition def:cms-concentration-function (Concentration function) {lean="none: a new definition of the handbook, not in Mathlib"}
Let $(T, d)$ be a metric space with a probability measure $\mu$ on its Borel sets. The open $t$-neighborhood of a nonempty set $A \subseteq T$ is $A_t = \{ x \in T : d(x, A) < t \}$. The **concentration function** of $(T, d, \mu)$ is
$$ \alpha(t) = \sup \big\{ 1 - \mu(A_t) : A \subseteq T \text{ is a Borel set with } \mu(A) \ge \tfrac12 \big\} \qquad (t > 0) . $$ {#eq:cms-alpha}
:::

So outside the $t$-neighborhood of a set with at least half of the measure, there is at most the measure $\alpha(t)$. The function $\alpha$ does not increase, and it is at most $\frac12$. @fig:cms-function shows one set and two neighborhoods in the plane with the Gaussian measure.

::: figure fig:cms-function {fig=p8-cms-function width=0.62}
A set $A$ in the plane with $\gamma^2(A) = 0.50$ (dark) and its neighborhoods $A_{1/2}$ and $A_1$. Their measures are $0.83$ and $0.95$. We drew $400$ points with the law $\gamma^2$; those outside the picture are left out.
:::

The spaces of this chapter come in families, with one space for each dimension $n$. We speak of **concentration of measure** when $\alpha(t)$ is close to $0$ already for a $t$ that is small against the distance between two typical points. On the sphere two typical points have a distance near $\sqrt2$, and we will find $\alpha(t) \le 2e^{-cnt^2}$. In Gauss space the typical distance is near $\sqrt{2n}$, and we will find $\alpha(t) \le 2e^{-ct^2}$ with a $c$ that does not depend on $n$.

## From sets to functions and back

The useful form of concentration is about functions. We write $Mf$ for a [[median|median]] of $f$ under $\mu$, so $\mu(f \le Mf) \ge \frac12$ and $\mu(f \ge Mf) \ge \frac12$.

::: proposition prop:cms-equivalence (Sets and Lipschitz functions) {lean="none: a new tie, planned for this chapter"}
Let $\alpha$ be the concentration function of $(T, d, \mu)$, and let $t > 0$.

1. For each $1$-Lipschitz $f : T \to \mathbb{R}$ and each median $Mf$ of $f$,
$$ \mu(f \ge Mf + t) \le \alpha(t) , \qquad \mu(f \le Mf - t) \le \alpha(t) , \qquad \mu(\lvert f - Mf \rvert \ge t) \le 2\alpha(t) . $$ {#eq:cms-median-tail}
2. Let $\beta \ge 0$ be a number with $\mu(f \ge Mf + t) \le \beta$ for each $1$-Lipschitz $f$ and each median $Mf$ of $f$. Then $\alpha(t) \le \beta$.
:::

For a function $f$ we use the set $\{ f \le Mf \}$, and for a set $A$ the distance to $A$.

::: proof
1. The set $A = \{ f \le Mf \}$ has at least the measure $\frac12$. If $x \in A_t$, there is a $y \in A$ with $d(x, y) < t$, so $f(x) \le f(y) + d(x, y) < Mf + t$. So $\{ f \ge Mf + t \}$ and $A_t$ are disjoint. The function $-f$ has the median $-Mf$, which gives the lower tail. The two-sided set is the union of the two. @exr:cms-sets-functions asks for the details and for an $L$-Lipschitz function.

2. Let $\mu(A) \ge \frac12$. The function $f(x) = d(x, A)$ is $1$-Lipschitz, because $d(x, a) \le d(x, y) + d(y, a)$ for each $a \in A$. It is $0$ on $A$ and nowhere negative, so $0$ is a median. The set $\{ f \ge t \}$ is the complement of $A_t$. So $1 - \mu(A_t) = \mu(f \ge 0 + t) \le \beta$. Take the supremum over $A$.
:::

So $\alpha(t)$ is the supremum of $\mu(f \ge Mf + t)$ over the $1$-Lipschitz functions $f$ and their medians.

## The mean in place of the median

The median fits sets, but proofs with exponential moments give the mean. We can exchange the two and lose only a constant factor in the exponent.

::: lemma lem:cms-median-mean (Median and mean) {lean="none: a new tie, planned for this chapter"}
Let $Y$ be a random variable and let $K > 0$.

1. Suppose that $\mathbb{P}(\lvert Y - m \rvert \ge t) \le 2e^{-t^2/K^2}$ for some $m \in \mathbb{R}$ and all $t \ge 0$. Then $Y$ is integrable, $\lvert \mathbb{E} Y - m \rvert \le \sqrt\pi \, K$, and $\mathbb{P}(\lvert Y - \mathbb{E} Y \rvert \ge t) \le 2e^{-t^2/(12K^2)}$ for all $t \ge 0$.
2. Suppose that $Y$ is integrable and that $\mathbb{P}(\lvert Y - \mathbb{E} Y \rvert \ge t) \le 2e^{-t^2/K^2}$ for all $t \ge 0$. Then each median $m$ of $Y$ has $\lvert m - \mathbb{E} Y \rvert \le K \sqrt{\log 4}$, and $\mathbb{P}(\lvert Y - m \rvert \ge t) \le 2e^{-t^2/(10K^2)}$ for all $t \ge 0$.
:::

The hypotheses bound a $\psi_2$ norm, and the triangle inequality moves the centre. @exr:cms-median-mean has the steps.

::: check chk:cms-function
1. Compute $\alpha(t)$ for the space with two points at the distance $1$ and the measure $\frac12$ for each.
2. Let $f$ be $L$-Lipschitz with $L > 0$. Which bound do you get for $\mu(f \ge Mf + t)$?
3. What does part 1 of the proposition say for a constant function?
:::
