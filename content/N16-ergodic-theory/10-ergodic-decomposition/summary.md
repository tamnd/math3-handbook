---
title: Summary
---

- On a standard space the invariant σ-algebras of an invertible system are the σ-algebras of its invertible factors, up to null sets. The conditional expectation on an invariant σ-algebra commutes with $T$.
- For each σ-algebra $\mathcal{Y}$ on a standard space there are measures $\mu_x$ with $\int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x)$. They are unique almost everywhere, and $T_*\mu_x = \mu_{Tx}$ if $\mathcal{Y}$ is invariant and $T$ is invertible.
- For $\mathcal{Y} = \mathcal{I}$ almost every $\mu_x$ is invariant and ergodic. So $\mu$ is a mean of ergodic measures, in one way only.
- $\mu \times_{\mathcal{Y}} \mu$ chooses two independent points on the same fiber. The integral of $f(x) \, g(x')$ is $\int \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \, d\mu$.
- The identity is disjoint from each ergodic system, and discrete spectrum from weak mixing.
- $\mathbb{E}[f \overline{g} \mid \mathcal{Y}]$ is a scalar product with functions of the factor as scalars. The convolution $H * f$ is a matrix on each fiber.

| σ-algebra $\mathcal{Y}$ | Conditional measure $\mu_x$ | $\mu \times_{\mathcal{Y}} \mu$ |
| --- | --- | --- |
| $\{\emptyset, X\}$ | $\mu$ | $\mu \times \mu$ |
| a partition into sets $A_i$ of positive measure | $\mu(\,\cdot \mid A_i)$ for $x \in A_i$ | $\sum_i \mu(A_i) \, \mu(\,\cdot \mid A_i)^2$ |
| first coordinate of the torus | $\delta_x \times m$ | law of $(x, y), (x, y')$ |
| σ-algebra $\mathcal{I}$ of the invariant sets | the ergodic part of $x$ | two points in one part |
| $\mathcal{B}$ | $\delta_x$ | law of $(x, x)$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{Y}$ | σ-algebra in $\mathcal{B}$, often $\pi^{-1}\mathcal{C}$ | @sec:edc-factors |
| $\pi$ | factor map to the factor $(Y, \mathcal{C}, \nu, S)$ | @sec:edc-factors |
| $\mu_x$, $\mu_y$ | conditional measures, by the point of $X$ or of $Y$ | @sec:edc-disintegration |
| $\mathcal{I}$ | σ-algebra of the invariant sets | @sec:edc-ergodic |
| $\mathcal{M}(X)$, $\mathcal{E}(X, T)$ | probability measures, and the ergodic ones among them | @sec:edc-unique |
| $\mu \times_{\mathcal{Y}} \mu$ | relatively independent joining | @sec:edc-relative |
| $X \times_Y X$ | pairs of points on the same fiber | @sec:edc-relative |
| $H * f$ | convolution over the factor | @sec:edc-module |
