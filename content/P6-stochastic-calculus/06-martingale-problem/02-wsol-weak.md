---
title: "Weak solutions"
---

A strong solution in the sense of @def:ssde-strong-solution lives on a filtered space chosen in advance, with a Brownian motion $B$ and a start $\xi$ chosen in advance. A weak solution lets us choose all three.

::: definition def:wsol-weak-solution (Weak solution)
Let $\mu$ be a law on $\mathbb{R}^d$. A weak solution of @eq:wsol-sde with the initial law $\mu$ consists of a filtered probability space $(\Omega, \mathcal{F}, (\mathcal{F}_t), \mathbb{P})$, an $(\mathcal{F}_t)$ Brownian motion $B$ in $\mathbb{R}^m$ and a continuous adapted process $X$ in $\mathbb{R}^d$. It is required that $X_0$ has the law $\mu$, that almost surely $\int_0^t ( \lvert b(X_s) \rvert + \lvert \sigma(X_s) \rvert^2 ) \, ds < \infty$ for all $t$, and that
$$ X_t = X_0 + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \, dB_s \qquad \text{for all } t \ge 0 , \text{ almost surely.} $$ {#eq:wsol-integral}
:::

Such a triple is a **weak solution** of @eq:wsol-sde. We write it as $(X, B)$ and leave the space implicit. For $\mu = \delta_x$ it is a weak solution from $x$. In other words, $X$ is a strong solution from $\xi = X_0$ on the space it comes with, and every strong solution is a weak one. @fig:wsol-weak-strong compares the two notions. For Tanaka's equation, Section 6.1 found a weak solution by choosing $X$ first and $B$ second.

Since the space is not fixed, two weak solutions can only be compared through what does not depend on the space: the law of $X$ on $(C^d, \mathcal{C})$.

::: definition def:wsol-uniqueness-in-law (Uniqueness in law)
Take any two weak solutions $(X, B)$ and $(X', B')$ of @eq:wsol-sde with the same initial law, possibly on different spaces. The equation has uniqueness in law if for every such pair the processes $X$ and $X'$ have the same law on $C^d$.
:::

This property is **uniqueness in law**. Pathwise uniqueness (@def:ssde-pathwise-uniqueness) compares two strong solutions on one space with the same Brownian motion. Two weak solutions $(X, B)$ and $(X', B)$ on one filtered space with the same $B$ and $X_0 = X'_0$ are strong solutions of that space, so the definition applies to them. It asks for much more than uniqueness in law: the two paths must agree, not only their laws. Section 6.3 shows that pathwise uniqueness implies uniqueness in law, and Section 6.8 shows that the converse fails.

::: example ex:wsol-indicator (Two solutions from the start 0)
Consider $dX_t = \mathbf{1}_{\{X_t \ne 0\}} \, dB_t$ with $X_0 = 0$, where $d = m = 1$ and $b = 0$. On any space with a Brownian motion $B$, the process $X = 0$ is a solution, since its integrand is $\mathbf{1}_{\{0 \ne 0\}} = 0$. The process $X = B$ is a solution too. Indeed, $B_t - \int_0^t \mathbf{1}_{\{B_s \ne 0\}} \, dB_s = \int_0^t \mathbf{1}_{\{B_s = 0\}} \, dB_s$ is a continuous local martingale with the bracket $\int_0^t \mathbf{1}_{\{B_s = 0\}} \, ds$, and by Fubini's theorem (@thm:fub-fubini) its mean is $\int_0^t \mathbb{P}(B_s = 0) \, ds = 0$. So the bracket is $0$, and the integral vanishes by @cor:qvs-bracket-zero. The two solutions have different laws, so uniqueness in law fails. They live on one space with one $B$, so pathwise uniqueness fails as well. @exr:wsol-indicator-family gives a solution for each law $N(0, 1 - s)$ of $X_1$ with $s \in [0, 1]$.
:::

The integrand $\mathbf{1}_{\{x \ne 0\}}$ vanishes at one point, and this is enough to destroy uniqueness. In Tanaka's equation the integrand $\operatorname{sgn}(x)$ never vanishes, and its square is $1$. There every solution is a Brownian motion, so uniqueness in law holds (Section 6.1), while Section 6.8 shows that pathwise uniqueness fails.

::: check chk:wsol-weak
1. In @ex:wsol-indicator, is $X = -B$ a solution with the Brownian motion $B$?
2. Let $(X, B)$ be a weak solution of $dX_t = dB_t$ from $0$. What is the law of $X$, and does the equation have pathwise uniqueness?
:::
