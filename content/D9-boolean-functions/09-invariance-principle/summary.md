---
title: Summary
---

- The Gaussian noise operator $U_\rho f(z) = \mathbb{E}[f(\rho z + \sqrt{1 - \rho^2} \, W)]$ is symmetric, a contraction on each $L^p(\gamma_n)$ and a semigroup. For $\lvert \rho \rvert < 1$ it makes every $f \in L^1(\gamma_n)$ smooth (@prop:gsip-noise).
- The Hermite polynomials $h_\alpha$ form an orthonormal basis of $L^2(\gamma_n)$ (@thm:gsip-hermite-basis), and $U_\rho h_\alpha = \rho^{\lvert \alpha \rvert} h_\alpha$ (@prop:gsip-eigen).
- The hypercontractive inequality $\lVert U_\rho f \rVert_q \le \lVert f \rVert_p$ for $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$ follows from the cube by the central limit theorem (@thm:gsip-hypercontractive).
- Replacement for sums gives $\lvert \mathbb{E}[\psi(S)] - \mathbb{E}[\psi(Z)] \rvert \le 0.433 M \beta$ and a bound $1.99 \beta^{1/4}$ for distribution functions (@prop:gsip-sums).
- The invariance principle: for a multilinear $F$ of degree at most $k$ and coordinates that satisfy @eq:gsip-moments, the error is at most $\frac{M}{12} 9^k \sum_t \operatorname{Inf}_t[F]^2$ (@thm:gsip-invariance).
- Lipschitz tests cost $1.49 L \delta^{1/4}$, and in degree $1$ distribution functions cost $2.88 (\sum_i a_i^4)^{1/5}$ (@cor:gsip-lipschitz).
- If $f$ has values in $[a, b]$ and small influences of low degree, then $T_{1 - \gamma} f$ on Gaussian inputs stays within $\sqrt{5} \, \varepsilon^{\gamma/6}$ of $[a, b]$ in $L^2$ (@prop:gsip-bounded).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\gamma_n$ | the standard Gaussian measure on $\mathbb{R}^n$ | @sec:gsip-space |
| $\Phi'$ | the standard normal density | @sec:gsip-space |
| $U_\rho$ | the Gaussian noise operator | @sec:gsip-space |
| $H_j$, $h_j$, $h_\alpha$ | the Hermite polynomials, $h_j = H_j/\sqrt{j!}$ and $h_\alpha = \prod_i h_{\alpha_i}(z_i)$ | @sec:gsip-hermite |
| $\hat{f}(\alpha)$ | the Hermite coefficient $\langle f, h_\alpha \rangle$ | @sec:gsip-hermite |
| $\operatorname{Stab}_\rho[f]$ | $\mathbb{E}[f(G) f(G')]$ for a $\rho$-correlated pair | @sec:gsip-hermite |
| $\operatorname{Inf}_t[F]$ | $\sum_{S \ni t} c_S^2$ for a multilinear $F$ | @sec:gsip-invariance |
| $\delta$ | $9^k \sum_t \operatorname{Inf}_t[F]^2$ | @sec:gsip-tests |
| $\psi_\eta$, $c_4$ | the Gaussian smoothing of $\psi$ and $\mathbb{E} \lvert Z^3 - 3Z \rvert$ | @sec:gsip-tests |
| $\zeta$, $\zeta_\eta$ | the squared distance to $[a, b]$ and its smoothing | @sec:gsip-bounded |
