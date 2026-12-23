---
title: Exercises
---

::: exercise exr:kpm-three-points {level=1}
Let $T(x) = x + 1$ on $\mathbb{Z}/3$ with equal weights and $f = 1_{\{0\}}$. Find $\sigma_f$.
:::

::: exercise exr:kpm-mass {level=1}
Prove that $\sigma_f$ has the total mass $\lVert f \rVert^2$, and that $\sigma_f = 0$ only for $f = 0$.
:::

::: exercise exr:kpm-half {level=1}
Find the Fourier coefficients of $\delta_{1/2}$ and of $\frac12(\delta_0 + \delta_{1/2})$.
:::

::: exercise exr:kpm-geometric {level=1}
Which measure on $\mathbb{T}$ has the coefficients $2^{-\lvert n \rvert}$? Find the least and the greatest value of its density.
:::

::: exercise exr:kpm-two-functions {level=2}
Let $U$ be unitary. Prove that $\sigma_{f+g} + \sigma_{f-g} = 2\sigma_f + 2\sigma_g$ for all $f, g$. Show that $\sigma_{f+g} = \sigma_f + \sigma_g$ if $Z(f) \perp Z(g)$, and find $f \perp g$ for which this fails.
:::

::: exercise exr:kpm-shifted {level=2}
Prove that $\sigma_{Uf} = \sigma_f$ for each isometry $U$. Find the density of $\sigma_{f + Uf}$ with respect to $\sigma_f$.
:::

::: exercise exr:kpm-two-atoms {level=2}
Let $\sigma = p\delta_a + q\delta_b$ with $a \ne b$. Prove part 2 of @thm:kpm-wiener for $\sigma$ with a geometric sum, and give a bound for the error at $N$.
:::

::: exercise exr:kpm-two-rotations {level=2}
Let $\alpha, \beta$ be irrational. Prove that the rotations of $\mathbb{T}$ by $\alpha$ and $\beta$ are isomorphic modulo null sets exactly if $\beta = \alpha$ or $\beta = -\alpha$ modulo $1$.
:::

::: exercise exr:kpm-morse-limit {level=2}
Prove that the correlations $\gamma(n)$ of the Thue-Morse sequence do not tend to $0$. Find infinitely many $n$ with $\gamma(n) = 0$.
:::

::: exercise exr:kpm-riemann-lebesgue {level=3}
1. Let $\sigma$ have a density in $L^1(\mathbb{T})$. Prove that $\hat\sigma(n) \to 0$.
2. Let $T$ be invertible on a standard space, and let $f$ have maximal type for $U$ on $L^2_0(\mu)$. Prove that $T$ is mixing if $\sigma_f$ has a density.
:::

::: exercise exr:kpm-multiplicative {level=3}
Let $W : L^2(\nu) \to L^2(\mu)$ be a spectral isomorphism of two systems on standard spaces. Suppose that $W$ and $W^{-1}$ map bounded functions to bounded functions and that $W(gh) = Wg \cdot Wh$ for bounded $g, h$. Prove that the systems are isomorphic modulo null sets.
:::

::: exercise exr:kpm-odometer {level=3}
Prove that the odometer in base $2$ (@def:uqe-odometer) has discrete spectrum, and that its eigenvalues are the roots of unity of the orders $2^k$ with $k \ge 0$.
:::

::: exercise exr:kpm-factor {level=3}
Prove that each factor of an ergodic system with discrete spectrum has discrete spectrum. Use the projections $P_a$.
:::

::: exercise exr:kpm-splitting {level=3}
Prove @prop:kpm-splitting.
:::

::: exercise exr:kpm-wiener-wintner {level=4 source=wienerwintner1938}
Let $n_j = 3^j$ and let $a_1, a_2, \dots$ be numbers in $[-1, 1]$. Let $\sigma_J$ be the measure with the density $\prod_{j \le J} (1 + a_j \cos 2\pi n_j x)$.

1. Prove that $\sigma_J$ converges weakly to a probability measure $\sigma$, and find its coefficients.
2. Let $a_j \to 0$. Prove that $\hat\sigma(n) \to 0$, so $\sigma$ has no atoms.
3. Let $\sum a_j^2 = \infty$. Prove that $\sigma \perp m$.
4. Find a unitary operator $U$ with $\langle U^n\varphi, \psi \rangle \to 0$ for all vectors $\varphi$ and $\psi$ such that $\sigma_\varphi \perp m$ for each $\varphi$.
:::

::: exercise exr:kpm-every-group {level=4 source=halmosvonneumann1942}
Let $\Lambda$ be a countable subgroup of $\mathbb{S}^1$. Prove that $\Lambda$ is the group of the eigenvalues of an ergodic system with discrete spectrum.
:::

::: exercise exr:kpm-rudin-shapiro {level=2 compute=true source=rudin1959}
Let $r_k = 1$ if the word $11$ occurs an even number of times in $k$ in base $2$, and $r_k = -1$ if not. Compute the periodogram for $N = 2^{14}$ at $2N$ points, and compare it with the one of the Thue-Morse sequence. Prove that $I_N \le 2$ for each power of two $N$.
:::

::: exercise exr:kpm-lean {level=2 lean=true}
Let $U$ be a linear isometry of a complex inner product space $H$ onto itself, $f \in H$ and $a(n) = \langle U^n f, f \rangle$ for $n \in \mathbb{Z}$. Prove in Lean that $\sum_{i,j} c_i \overline{c_j} \, a(i - j)$ is the square of a norm for each finite set of integers and all $c_i \in \mathbb{C}$.
:::

## Talk about it

A friend says: "The spectrum of a system is the list of its eigenvalues." Which systems of this chapter agree with this, and what is lost for the others?
