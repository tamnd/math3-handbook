---
title: The theorem of Kato and Rellich
---

::: theorem thm:krel-kato-rellich (The Kato-Rellich theorem)
Let $A$ be self-adjoint, and let $B$ be symmetric and $A$-bounded with relative bound below $1$, so that @eq:krel-relative holds with some $a < 1$.

1. $A + B$, with the domain $D(A)$, is self-adjoint.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
2. If $D$ is a core of $A$, then $A + B$ on $D$ is essentially self-adjoint, with the closure $A + B$ of part 1.
3. If $A \ge m$, that is $\langle x, A x \rangle \ge m \lVert x \rVert^2$ on $D(A)$, then $A + B \ge m - \frac{a|m| + b}{1 - a}$.
:::

This is the **Kato-Rellich theorem**. The bound $a < 1$ cannot be weakened to $a = 1$: $B = -A$ has relative bound $1$, and $A + B = 0$ on $D(A)$ is not closed when $A$ is not bounded.

::: proof
*Part 1.* $A + B$ is symmetric on the dense domain $D(A)$, since $A$ and $B$ are. By @prop:krel-relative-resolvent there is a $\mu > 0$ with $\lVert B (A \mp i\mu)^{-1} \rVert \le c < 1$ for both signs. Then $I + B (A \mp i\mu)^{-1}$ is invertible on $\mathcal{H}$ by the Neumann series, and
$$ A + B \mp i\mu = \big( I + B (A \mp i\mu)^{-1} \big) (A \mp i\mu) $$
maps $D(A)$ onto $\mathcal{H}$. So $\mu^{-1}(A + B)$ is symmetric with $\operatorname{ran}(\mu^{-1}(A + B) \mp i) = \mathcal{H}$, and it is self-adjoint by @thm:sadj-basic-criterion, as is $A + B$.

*Part 2.* For $x \in D(A)$ choose $x_n \in D$ with $x_n \to x$ and $A x_n \to A x$. By @eq:krel-relative, $B x_n \to B x$, so $(A + B) x_n \to (A + B) x$. So the closure of $A + B$ on $D$ contains $A + B$ on $D(A)$, which is closed by part 1, and the two are equal.

*Part 3.* Since $\lVert A x \rVert \le \lVert (A - m) x \rVert + |m| \lVert x \rVert$, @eq:krel-relative holds for $B$ and $A' = A - m \ge 0$ with $a$ and $b' = a|m| + b$. For $\lambda < 0$, the functional calculus gives $\lVert A' (A' - \lambda)^{-1} \rVert \le \sup_{t \ge 0} \frac{t}{t - \lambda} \le 1$ and $\lVert (A' - \lambda)^{-1} \rVert \le \frac{1}{|\lambda|}$ (@prop:ston-calculus-rules). So
$$ \lVert B (A' - \lambda)^{-1} \rVert \le a + \frac{b'}{|\lambda|} < 1 \qquad \text{for } \lambda < -\frac{b'}{1 - a} . $$
For such $\lambda$, $A' + B - \lambda = (I + B (A' - \lambda)^{-1})(A' - \lambda)$ is a bijection of $D(A)$ onto $\mathcal{H}$, with a bounded inverse. So $\sigma(A' + B) \subset [-\frac{b'}{1 - a}, \infty)$, and $\langle x, (A' + B) x \rangle = \int \lambda \, d\mu_x \ge -\frac{b'}{1 - a} \lVert x \rVert^2$ for the spectral measures $\mu_x$ of $A' + B$ (@prop:spub-integral). Adding $m$ gives part 3.
:::

## Kato's theorem

For $-\Delta + V$ we need to bound $\lVert V u \rVert$ by $\lVert \Delta u \rVert$. In three dimensions the functions in $H^2$ are bounded.

::: lemma lem:krel-sobolev-infinity (Bounded functions in $H^2(\mathbb{R}^3)$)
Every $u \in H^2(\mathbb{R}^3)$ has $\hat u \in L^1(\mathbb{R}^3)$, so $u$ is equal almost everywhere to a bounded continuous function. For every $a > 0$,
$$ \lVert u \rVert_\infty \le a \lVert \Delta u \rVert + \frac{1}{64 \pi^2 a^3} \lVert u \rVert . $$ {#eq:krel-sobolev-infinity}
:::

Continuity is the case $s = 2 > \frac32$ of @thm:tdis-sobolev-embedding. The new point is that $a$ can be arbitrarily small; @exr:krel-sobolev-infinity proves @eq:krel-sobolev-infinity by the Cauchy-Schwarz inequality for $\int |\hat u|$.

::: theorem thm:krel-kato (Kato's theorem)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Let $V = V_1 + V_2$ be real, with $V_1 \in L^2(\mathbb{R}^3)$ and $V_2 \in L^\infty(\mathbb{R}^3)$. Then $V$ has relative bound $0$ with respect to $H_0 = -\Delta$, and $H = -\Delta + V$ is self-adjoint on $H^2(\mathbb{R}^3)$, essentially self-adjoint on $C_c^\infty(\mathbb{R}^3)$, and bounded below.
:::

::: proof
For $u \in H^2(\mathbb{R}^3)$, @lem:krel-sobolev-infinity gives $V_1 u \in L^2$, and
$$ \lVert V u \rVert \le \lVert V_1 \rVert_2 \lVert u \rVert_\infty + \lVert V_2 \rVert_\infty \lVert u \rVert \le a \lVert V_1 \rVert_2 \lVert \Delta u \rVert + \Big( \frac{\lVert V_1 \rVert_2}{64 \pi^2 a^3} + \lVert V_2 \rVert_\infty \Big) \lVert u \rVert $$ {#eq:krel-kato-bound}
for every $a > 0$. So $H^2 \subset D(M_V)$ and the relative bound of $M_V$ is $0$. $M_V$ is symmetric since $V$ is real, $H_0$ is self-adjoint on $H^2$ (@prop:sadj-laplacian), and $C_c^\infty$ is a core of it (@prop:ubd-laplacian-core). The Kato-Rellich theorem gives the rest, with $m = 0$.
:::

This is **Kato's theorem on Schrödinger operators**. @exr:krel-atoms extends it to atoms in $\mathbb{R}^{3N}$, as in Kato's paper.

::: example ex:krel-hydrogen (Hydrogen)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Split $V = -1/|x|$ at the radius $1$: $V_1 = V \chi_{\{|x| < 1\}}$ and $V_2 = V \chi_{\{|x| \ge 1\}}$ (@fig:krel-split). By polar coordinates $\lVert V_1 \rVert_2^2 = 4\pi \int_0^1 r^{-2} r^2 \, dr = 4\pi$, and $\lVert V_2 \rVert_\infty = 1$. So the hydrogen operator @eq:krel-hydrogen is essentially self-adjoint, and its closure is $-\Delta - 1/|x|$ on $H^2(\mathbb{R}^3)$.

For a lower bound take the relative bound $\frac12$, that is $a \lVert V_1 \rVert_2 = 2\sqrt\pi \, a = \frac12$ in @eq:krel-kato-bound. Then $64 \pi^2 a^3 = \sqrt\pi$, so $b = \frac{2\sqrt\pi}{\sqrt\pi} + 1 = 3$, and part 3 of @thm:krel-kato-rellich gives $H \ge -\frac{3}{1/2} = -6$. The true lower bound is $-\frac14$ (Chapter 10). The method gives a bound, not the sharp constant.
:::

::: figure fig:krel-split {fig=n12-krel-split width=0.95}
(a) The two parts of $V = -1/r$ in @ex:krel-hydrogen: $V_1$ on $r < 1$, and the bounded rest $V_2$. (b) The square of $V_1$ against $r$ with the weight $4\pi r^2$ of polar coordinates, which is the constant $4\pi$; its area is $\lVert V_1 \rVert_2^2 = 4\pi$.
:::

::: check chk:krel-kato-rellich
1. Split $V = -1/|x|$ at the radius $R$ instead of $1$. Find $\lVert V_1 \rVert_2$ and $\lVert V_2 \rVert_\infty$.
2. Let $A$ be self-adjoint and $B$ bounded and symmetric. Which $a$ and $b$ does part 3 give, and is it the bound $A + B \ge m - \lVert B \rVert$?
:::
