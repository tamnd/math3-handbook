---
title: The Mellin transform
---

## Definition and strip

A function $f \colon (0, \infty) \to \mathbb{C}$ is *locally integrable* if it is measurable and integrable on each interval $[\alpha, \beta]$ with $0 < \alpha < \beta < \infty$. Nothing is asked near 0 or near $\infty$.

::: definition def:melh-transform (Mellin transform) {lean="none: Mathlib has the transform as mellin and its convergence as MellinConvergent; the tie comes with the Lean file of the volume"}
Let $f$ be locally integrable on $(0, \infty)$. Its **Mellin transform** is
$$ f^*(s) = \int_0^\infty f(x) \, x^{s-1} \, dx $$ {#eq:melh-transform}
at each $s \in \mathbb{C}$ where the integral converges absolutely. If all points of an open strip $a < \operatorname{Re} s < b$ are of this kind, with $-\infty \le a < b \le \infty$, then the largest such strip is the **fundamental strip** of $f$.
:::

Here the star is part of the name of the transform. It is not a conjugate and not an adjoint. Since $|x^{s-1}| = x^{\operatorname{Re} s - 1}$, absolute convergence depends only on $\sigma = \operatorname{Re} s$. For $\sigma_1 \le \sigma \le \sigma_2$ we have
$$ x^{\sigma - 1} \le x^{\sigma_1 - 1} + x^{\sigma_2 - 1} , $$ {#eq:melh-convex}
because the first term is larger for $x \le 1$ and the second for $x \ge 1$. So the set of the good $\sigma$ is an interval, and "the largest strip" has a meaning. The end points of the interval may be good or not; they do not belong to the strip.

::: proposition prop:melh-strip (Convergence and holomorphy) {lean="none: Mathlib has the holomorphy as mellin_differentiableAt_of_isBigO_rpow; the tie comes with the Lean file of the volume"}
Let $f$ be locally integrable on $(0, \infty)$.

1. Let $a < b$ be real numbers with $f(x) = O(x^{-a})$ as $x \to 0+$ and $f(x) = O(x^{-b})$ as $x \to \infty$. Then the integral @eq:melh-transform converges absolutely for $a < \operatorname{Re} s < b$.
2. On the fundamental strip $f^*$ is holomorphic, with $(f^*)'(s) = \int_0^\infty f(x) \ln x \; x^{s-1} \, dx$. On each closed strip $\sigma_1 \le \operatorname{Re} s \le \sigma_2$ inside the fundamental strip $f^*$ is bounded.
:::

::: proof
*Part 1.* Let $\sigma = \operatorname{Re} s$. There are $0 < \alpha < \beta$ and $C$ with $|f(x)| \le C x^{-a}$ for $x \le \alpha$ and $|f(x)| \le C x^{-b}$ for $x \ge \beta$. The integrals of $x^{\sigma - a - 1}$ over $(0, \alpha)$ and of $x^{\sigma - b - 1}$ over $(\beta, \infty)$ are finite, because $\sigma > a$ and $\sigma < b$. On $[\alpha, \beta]$ the function $f$ is integrable and $x^{\sigma - 1}$ is bounded.

*Part 2.* For $\sigma_1 \le \operatorname{Re} s \le \sigma_2$ the integrand is at most $|f(x)| (x^{\sigma_1 - 1} + x^{\sigma_2 - 1})$ by @eq:melh-convex. This function is integrable and does not depend on $s$. It bounds $f^*$, and by @lem:gmfn-parameter $f^*$ is holomorphic and may be differentiated under the integral.
:::

So the behavior at 0 fixes the left end of the strip, and the behavior at $\infty$ the right end. A function that is small at $\infty$ has a strip that reaches far to the right. @fig:melh-strips shows six strips.

::: figure fig:melh-strips {fig=n23-melh-strips width=0.85}
The fundamental strips of six functions, as intervals for $\operatorname{Re} s$. An open circle is an end that does not belong to the strip, and an arrow means that the strip has no end on this side. The power of $x$ at 0 gives the left end, and the power at $\infty$ the right end.
:::

A power $x^\lambda$ has no Mellin transform: near 0 the integral needs $\operatorname{Re} s > -\lambda$, and near $\infty$ it needs $\operatorname{Re} s < -\lambda$.

## Rules and a table

Let $f$ and $g$ have the transforms $f^*$ and $g^*$. The rules in the table follow from a substitution or from an integration by parts.

| Function | Transform | Condition |
| --- | --- | --- |
| $f(\lambda x)$ | $\lambda^{-s} f^*(s)$ | $\lambda > 0$ |
| $x^c f(x)$ | $f^*(s + c)$ | $c \in \mathbb{C}$ |
| $f(x^p)$ | $\frac{1}{\lvert p \rvert} f^*\big( \frac sp \big)$ | $p$ real, $p \ne 0$ |
| $f(x) \ln x$ | $(f^*)'(s)$ | $s$ in the fundamental strip |
| $x f'(x)$ | $-s f^*(s)$ | see below |
| $\int_0^\infty f(y) \, g\big( \frac xy \big) \, \frac{dy}{y}$ | $f^*(s) \, g^*(s)$ | $s$ good for $f$ and for $g$ |

Each line holds at the points $s$ where the transform on its right side converges absolutely. For the first and the third line see @exr:melh-rules. With $p = -1$ the third line says that $f(\frac1x)$ has the transform $f^*(-s)$. So $0$ and $\infty$ change places, and every statement about one end gives a statement about the other.

*The rule for* $x f'(x)$. Let $f$ be continuously differentiable, and let the transforms of $f$ and of $x f'(x)$ converge absolutely at $s$. The derivative of $f(x) x^s$ is $(x f'(x) + s f(x)) x^{s-1}$, which is integrable. So $f(x) x^s$ has limits as $x \to 0+$ and as $x \to \infty$. Both limits are 0, because otherwise $|f(x) x^{s-1}|$ would be at least $\frac{\varepsilon}{x}$ near this end, and its integral would be infinite. Hence $\int_0^\infty (x f' + s f) x^{s-1} \, dx = 0$.

*The rule for the product.* Let $\sigma = \operatorname{Re} s$. With $x = yz$ in the inner integral, @thm:fub-tonelli gives
$$ \int_0^\infty \int_0^\infty |f(y)| \, \Big| g \Big( \frac xy \Big) \Big| \, x^{\sigma - 1} \, dx \, \frac{dy}{y} = \int_0^\infty |f(y)| \, y^{\sigma - 1} \, dy \int_0^\infty |g(z)| \, z^{\sigma - 1} \, dz < \infty . $$
So the integral over $y$ converges absolutely for almost all $x$. By @thm:fub-fubini the same calculation without the moduli gives $f^*(s) g^*(s)$.

The first transforms to know are these.

| $f(x)$ | $f^*(s)$ | Fundamental strip |
| --- | --- | --- |
| $e^{-x}$ | $\Gamma(s)$ | $\operatorname{Re} s > 0$ |
| $\frac{1}{1 + x}$ | $\frac{\pi}{\sin \pi s}$ | $0 < \operatorname{Re} s < 1$ |
| $\frac{1}{1 + x^2}$ | $\frac{\pi}{2 \sin (\pi s/2)}$ | $0 < \operatorname{Re} s < 2$ |
| $\frac{1}{e^x - 1}$ | $\Gamma(s) \zeta(s)$ | $\operatorname{Re} s > 1$ |

The first two are @exr:melh-two. The third comes from the second with $p = 2$. For the last we write $\frac{1}{e^x - 1} = \sum_{n \ge 1} e^{-nx}$ and integrate term by term, as in @sec:melh-opening.

::: pitfall pit:melh-strip (A transform is a function together with a strip)
Let $f(x) = \frac{1}{1 + x}$ and $g(x) = -\frac{x}{1 + x}$. The rule for $x^c f(x)$ with $c = 1$ gives $g^*(s) = -f^*(s + 1) = -\frac{\pi}{\sin \pi(s + 1)} = \frac{\pi}{\sin \pi s}$. So $f$ and $g$ have the same formula, but for $f$ it holds in $0 < \operatorname{Re} s < 1$ and for $g$ in $-1 < \operatorname{Re} s < 0$. No strip is common to both. From the formula without its strip one cannot find the function.
:::

Here $g = f - 1$. One can say that the constant $1$ "has the transform 0", since its integrals over $(0, 1)$ and $(1, \infty)$ are $\frac1s$ and $-\frac1s$ in different half-planes. We do not use this way of speaking.

## A Fourier transform in the logarithm

With $x = e^{-u}$, $dx = -x \, du$, a multiplication of $x$ becomes a translation of $u$. For $s = c + it$ we get
$$ f^*(c + it) = \int_{-\infty}^\infty f(e^{-u}) \, e^{-cu} \, e^{-itu} \, du = \hat h_c \Big( \frac{t}{2\pi} \Big) , \qquad h_c(u) = f(e^{-u}) \, e^{-cu} . $$ {#eq:melh-fourier}
So on each vertical line the Mellin transform is a [[fourier-transform]]. The factor $e^{-cu}$ is the price for a function that is not small at both ends, and the strip contains the $c$ for which $h_c$ is integrable, apart from its two edges. In the variable $u$ the transform is $\int_{-\infty}^\infty e^{-su} f(e^{-u}) \, du$, the Laplace integral over the whole line instead of $[0, \infty)$.

By the lemma of Riemann and Lebesgue (@thm:ftr-riemann-lebesgue), $f^*(c + it) \to 0$ as $|t| \to \infty$ for each $c$ in the strip.

::: check chk:melh-transform
1. Find the fundamental strips of $\frac{x^2}{1 + x^5}$ and of $e^{-1/x}$.
2. What is the Mellin transform of $e^{-1/x}$?
3. Compute the transform of $x e^{-x}$ in two ways: with the rule for $x^c f(x)$ and with the rule for $x f'(x)$.
:::
