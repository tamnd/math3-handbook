---
title: "Link: the linear system"
---

This section compares the relaxation of the last section with the iterative methods of the volume C1.

## The five-point equations in C1 {#sec:plp-c1-link link=C1}

C1 treats the same equations, with the boundary values $0$, as a linear system (@eq:itm-five-point). We multiply it by $h^2$ and write it as $Ax = b$. Then $A$ has $4$ on the diagonal and $-1$ for each pair of neighbors, and $b$ holds the numbers $h^2 f(P)$ and the boundary values next to $P$. Relaxation with $\omega = 1$ is the Gauss-Seidel method (@def:itm-gauss-seidel), and with a general factor it is successive over-relaxation (@def:itm-sor). @prop:plp-relax is a case of @thm:itm-ostrowski-reich, which holds for each symmetric positive definite matrix. Our energy $J$ is then $\frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ plus a constant that depends only on $g$.

C1 also finds the speed. Each sweep multiplies the error by about the spectral radius $\rho$ of a matrix. By @prop:itm-model-rates, $\rho = \cos^2(\pi/N)$ for $\omega = 1$. By @prop:itm-optimal-omega, a result of Young [@young1954], the best factor and its spectral radius are
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sin(\pi/N)} , \qquad \rho = \omega_{\mathrm{opt}} - 1 . $$
For $N = 32$ this gives $\rho = 0.9904$ for $\omega = 1$. The best factor is $1.8215$, with $\rho = 0.8215$. To divide the error by $10$ takes about $239$ sweeps with $\omega = 1$ and about $12$ with the best factor. The gap grows with $N$: the numbers of sweeps grow like $N^2$ and like $N$.

::: check chk:plp-c1-link
1. Compute $\omega_{\mathrm{opt}}$ for $N = 100$. About how many sweeps divide the error by $10$?
2. The maximum principle gives $|E| \le \frac{\tau}{8}$. Which statement about the matrix $A$ does this express?
:::
