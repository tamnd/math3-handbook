---
title: Summary
---

- The second derivatives of $g$ at a point leave $\frac{1}{12} n^2(n^2-1)$ numbers that no coordinates remove. They are the components of $R$ (@prop:rcur-dimension), with the symmetries of @prop:rcur-symmetries.
- $R = 0$ exactly if $M$ is locally isometric to $\mathbb{R}^n$ (@thm:rcur-flat).
- The sectional curvatures determine $R$ (@prop:rcur-sectional-determines). The spaces $S^n$, $\mathbb{R}^n$ and $\mathbb{H}^n$ have $K = 1$, $0$ and $-1$ (@ex:rcur-models).
- $\operatorname{Ric}$ and $\operatorname{scal}$ are traces of $R$, and $\operatorname{div} \operatorname{Ric} = \frac{1}{2} d \operatorname{scal}$ (@thm:rcur-bianchi). For $n \ge 3$ curvature that depends only on the point is constant (@thm:rcur-schur). $R = P \odot g + W$ (@prop:rcur-decomposition).
- In normal coordinates $g_{ij} = \delta_{ij} - \frac{1}{3} R_{iklj} x^k x^l + O(|x|^3)$ (@thm:rcur-normal-expansion). Small balls have the volume ratio $1 - \frac{\operatorname{scal}}{6(n+2)} r^2 + O(r^4)$ (@cor:rcur-small-balls).
- $K_M = K_N + \langle \mathrm{II}(u, u), \mathrm{II}(v, v) \rangle - |\mathrm{II}(u, v)|^2$ (@thm:rcur-gauss-codazzi). $K(\sigma)$ is the Gauss curvature of $\exp_p(\sigma)$ at $p$ (@cor:rcur-riemann-meaning).
- $\Omega = d\omega + \omega \wedge \omega$ computes $K$ in a frame (@thm:rcur-cartan-second), for example for $dr^2 + f^2 g_N$ (@prop:rcur-warped). For $e^{2u} g$ see @prop:rcur-conformal.
- Bi-invariant metrics have $K = \frac{1}{4} |[X, Y]|^2$ (@prop:rcur-biinvariant). A Riemannian submersion does not lower the curvature of horizontal planes (@thm:rcur-oneill). $\mathbb{C}P^n$ has $K$ from $1$ to $4$ (@cor:rcur-cpn).
- $\int_M K \, dA = 2\pi \chi(M)$ for each metric on a compact surface (@thm:rcur-gauss-bonnet).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R(X, Y, Z, W)$ | the curvature tensor as a $4$-linear form | @sec:rcur-tensor |
| $R_{ijkl}$ | its components in a chart | @sec:rcur-tensor |
| $K(\sigma)$ | the sectional curvature of the plane $\sigma$ | @sec:rcur-sectional |
| $\operatorname{Ric}$ | the Ricci curvature | @sec:rcur-ricci |
| $\operatorname{scal}$ | the scalar curvature | @sec:rcur-ricci |
| $h \odot k$ | the form @eq:rcur-odot from two symmetric forms | @sec:rcur-ricci |
| $W$ | the Weyl curvature tensor | @sec:rcur-ricci |
| $\mathrm{II}(X, Y)$ | the second fundamental form | @sec:rcur-submanifolds |
| $\vec{H}$ | the mean curvature vector | @sec:rcur-submanifolds |
