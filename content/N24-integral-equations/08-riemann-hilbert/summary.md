---
title: Summary
---

- The Riemann-Hilbert problem asks for a function $\Phi$ that is holomorphic off $\Gamma$, has continuous limits from both sides with $\Phi^+ = G\Phi^- + g$, and has finite degree at $\infty$ (@def:rhpr-problem). Three classes are counted: finite degree, bounded at $\infty$, and $\Phi(\infty) = 0$.
- The index $\kappa = \operatorname{wind} G$ is the number of turns of $G(t)$ around 0 when $t$ goes once around $\Gamma$, with the inside on the left. It is additive for products and does not change under small changes. $G$ has a continuous logarithm on $\Gamma$ exactly for $\kappa = 0$, and this logarithm is Hölder continuous if $G$ is (@prop:rhpr-index).
- The canonical solution $X$ comes from the Cauchy integral of $\log(t^{-\kappa}G)$. It has no zeros, $X^+ = GX^-$, and $z^\kappa X(z) \to 1$ at $\infty$. These properties determine it (@thm:rhpr-canonical). For a rational $G$ one can read it from the zeros and poles.
- All solutions of the homogeneous problem are $XP$ with polynomials $P$. For $\kappa \ge 0$ the solutions that are bounded at $\infty$ have the dimension $\kappa + 1$, and those with $\Phi(\infty) = 0$ have the dimension $\kappa$ (@thm:rhpr-homogeneous).
- With a right side $g$ the solutions are $X(\Psi + P)$, where $\Psi$ is the Cauchy integral of $\frac{g}{X^+}$. For a negative $\kappa$ the first moments of $\frac{g}{X^+}$ must be 0. The number of constants minus the number of conditions is $\kappa + 1$ for bounded solutions and $\kappa$ for $\Phi(\infty) = 0$ (@thm:rhpr-nonhomogeneous).
- The equation $a\varphi + bS\varphi = f$ with $a^2 \ne b^2$ is such a problem with $G = \frac{a - b}{a + b}$ and $\Phi(\infty) = 0$. It has a solution in closed form, and $aI + bS$ is a Fredholm operator on $C^\alpha(\Gamma)$ with the index $\kappa$ (@thm:rhpr-dominant).
- On an arc one must say at which ends $\Phi$ is almost bounded. Each of the four classes has its own canonical solution and its own index, and then all counts are the same as on a closed curve (@thm:rhpr-arcs). For $G = -1$ on $[-1, 1]$ the four functions are $(z + 1)^{\pm 1/2} (z - 1)^{\pm 1/2}$. A jump of $G$ on a closed curve is treated in the same way.
- Hilbert's problem $\operatorname{Re}(\bar\lambda F) = c$ in the disc with $\kappa = \operatorname{wind} \lambda$ has $2\kappa + 1$ free real parameters for $\kappa \ge 0$, and $-2\kappa - 1$ real conditions for $\kappa < 0$ (@thm:rhpr-hilbert). The Dirichlet problem has the index 0.
- For a matrix $G$ the factorization $G = X^+ \operatorname{diag}(t^{\kappa_1}, \ldots, t^{\kappa_N}) X^-$ separates the problem into single ones (@thm:rhpr-birkhoff). The partial indices count solutions (@prop:rhpr-partial-indices). Their sum is $\operatorname{wind} \det G$ and is stable, but the single numbers can jump (@ex:rhpr-partial-indices).
- If $G = I + \Delta$ on the unit circle with $\sup|\Delta| = \delta < 1$, there is exactly one solution with $\Phi(\infty) = I$ in the sense of $L^2$. A Neumann series gives it, and $\Phi - I$ is of the order $\delta$ (@thm:rhpr-small-norm).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma$, $D$ | a closed curve of class $C^2$ with its inside $D$ on the left; in @sec:rhpr-arcs $\Gamma$ is an arc | @sec:rhpr-opening |
| $G$ | the coefficient in $\Phi^+ = G\Phi^- + g$ | @sec:rhpr-opening |
| $g$ | the right side in $\Phi^+ = G\Phi^- + g$ | @sec:rhpr-opening |
| $\kappa$, $\operatorname{wind} G$ | the index of the coefficient | @sec:rhpr-index |
| $X$ | the canonical solution, with the limits $X^+$ and $X^-$ on $\Gamma$ | @sec:rhpr-homogeneous |
| $\Omega$ | the Cauchy integral of $\log(t^{-\kappa}G)$ | @sec:rhpr-homogeneous |
| $\Psi$, $\mu_m$ | the Cauchy integral of $\frac{g}{X^+}$ and the moments $\int_\Gamma \frac{g}{X^+} \tau^m \, d\tau$ | @sec:rhpr-nonhomogeneous |
| $Z$ | the function $(a + b)X^+ = (a - b)X^-$ | @sec:rhpr-dominant |
| $B$ | the set of the ends of an arc at which $\Phi$ is almost bounded | @sec:rhpr-arcs |
| $\gamma_a$, $\gamma_b$ | the exponents of the canonical solution at the ends of an arc | @sec:rhpr-arcs |
| $\lambda$ | the direction in Hilbert's problem | @sec:rhpr-hilbert |
| $H$ | the operator of Schwarz: $Hw$ is the holomorphic function in the disc with the real part $w$ on the circle and $\operatorname{Im}(Hw)(0) = 0$ | @sec:rhpr-hilbert |
| $\kappa_1, \ldots, \kappa_N$ | the partial indices of a matrix $G$ | @sec:rhpr-matrix |
| $\Delta$, $\delta$ | the matrix $G - I$ and the largest value of its norm | @sec:rhpr-small-norm |
