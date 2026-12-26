---
title: The Poisson formula
---

## The Poisson formula of N8 {#sec:latw-link-poisson link=N8}

This section links the chapter to N8, and the rest of the book does not depend on it. Section 10.7 stated @eq:latw-poisson without proof. N8 proves the Poisson summation formula, first on the line and then for a lattice in $\mathbb{R}^n$ (@thm:psum-lattice). Here we derive @eq:latw-poisson from it.

N8 writes a lattice as $A\mathbb{Z}^n$, the integer combinations of the columns of a matrix $A$, and its volume as $\operatorname{vol}(L) = \lvert \det A \rvert$. This chapter uses the rows of $B$, so $A = B^{\mathsf T}$ and $\operatorname{vol}(L) = \det L$. The [[dual-lattice|dual lattice]] of @def:psum-lattice-dual is the same set as $L^*$ of @def:latw-dual, and N8's basis $A^{-\mathsf T}$ of it has the columns $d_1, \ldots, d_n$, the rows of $D = (B^{-1})^{\mathsf T}$. N8 uses the Fourier transform $\hat f(\xi) = \int f(x)\, e^{-2\pi i \langle x, \xi \rangle}\, dx$.

::: proof (Proof of @prop:latw-poisson)
Let $f = \rho_s$, that is, $f(y) = e^{-\pi \delta \lvert y \rvert^2}$ with $\delta = 1/s^2$. By part 2 of @thm:ftr-gaussian,
$$ \hat f(\xi) = \delta^{-n/2} e^{-\pi \lvert \xi \rvert^2/\delta} = s^n e^{-\pi s^2 \lvert \xi \rvert^2} = s^n \rho_{1/s}(\xi) . $$
The Gaussian is a Schwartz function, so @thm:psum-lattice applies to it. At the point $x$ it gives
$$ \rho_s(L + x) = \sum_{v \in L} f(x + v) = \frac{1}{\det L} \sum_{w \in L^*} s^n \rho_{1/s}(w)\, e^{2\pi i \langle w, x \rangle} , $$
which is @eq:latw-poisson.
:::

For $n = 1$, $L = \mathbb{Z}$ and $x = 0$ the formula is the law of the theta function (@thm:psum-theta), which Section 10.7 used as a check. The general case adds two things: a lattice in place of $\mathbb{Z}$, which brings in the dual and the factor $1/\det L$, and a shift $x$, which brings in the waves $e^{2\pi i \langle w, x \rangle}$.

The formula gives a fact that Section 10.7 did not need, but that work on discrete Gaussians uses often: a coset never has more Gaussian mass than the lattice itself. At $x = 0$ every term on the right of @eq:latw-poisson is positive. At any other $x$ the same terms are multiplied by numbers of absolute value at most $1$. So
$$ \rho_s(L + x) \le \rho_s(L) \qquad \text{for all } x \in \mathbb{R}^n . $$ {#eq:latw-coset-max}

::: example ex:latw-poisson-running (Both sides for the running lattice)
Take the running lattice $L$, with $\det L = 11$, and the dual basis $(1, 0)$, $\frac{1}{11}(-3, 1)$. We sum both sides of @eq:latw-poisson over the points with coefficients up to $60$ in absolute value.

| $s$ | $x$ | $\rho_s(L + x)$ | $s^2/11$ |
| --- | --- | --- | --- |
| $3$ | $(0, 0)$ | $1.087733$ | $0.818182$ |
| $3$ | $(\frac12, \frac12)$ | $0.981937$ | $0.818182$ |
| $7.5$ | $(0, 0)$ | $5.113641$ | $5.113636$ |
| $7.5$ | $(\frac12, \frac12)$ | $5.113640$ | $5.113636$ |

The two sides agree to $15$ digits in each row. At $s = 3$ the dual sum is far from its term $w = 0$, and the two cosets have different masses. At $s = 7.5$, slightly above $\eta_{2^{-20}}(L) = 7.4908$ of @ex:latw-smoothing, both masses are within a factor $1 \pm 2^{-20}$ of $s^2/11$, as @lem:latw-smoothing (a) says. In each row the coset $(\frac12, \frac12) + L$ has less mass than $L$, as @eq:latw-coset-max says.
:::

The quantum step of Section 10.8 uses the same pair of Gaussians. A periodic Gaussian on $L^*$ of width $d$ has, by @eq:latw-poisson with the roles of $L$ and $L^*$ exchanged, Fourier coefficients that form a Gaussian on $L$ of width $1/d$. The quantum Fourier transform computes these coefficients in place of a classical sum.

::: check chk:latw-link-n8
1. Write @eq:latw-poisson for $L = 2\mathbb{Z}$, $s = 1$ and $x = 0$. Which sum over $\frac12 \mathbb{Z}$ appears on the right?
2. Why does @eq:latw-coset-max need the Gaussian, and not any function $f$ for which @thm:psum-lattice holds?
3. In @ex:latw-poisson-running, find $\rho_3(L)$ from the dual side: what is the sum $\sum_{w \in L^*} \rho_{1/3}(w)$?
:::
