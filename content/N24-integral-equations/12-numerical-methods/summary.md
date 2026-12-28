---
title: Summary
---

- Nyström's method replaces the integral in $u = g + Ku$ by a rule with nodes $x_j$ and weights $w_j$. The equation $u_n = g + K_n u_n$ for a function is the same as a linear system for the values at the nodes, and the equation itself gives $u_n$ at all other points (@prop:nyst-system).
- The operators $K_n$ do not converge to $K$ in the norm (@prop:nyst-no-norm). But they are collectively compact, and $K_n u \to Ku$ for each $u$ (@prop:nyst-collective). So $\lVert (K_n - K) K_n \rVert \to 0$ (@lem:nyst-product).
- If $I - K$ is injective, then $I - K_n$ has a bounded inverse for large $n$, with a bound that does not depend on $n$. The error of the solution is at most $C \lVert K_n u - Ku \rVert$, the error of the rule on one function (@thm:nyst-anselone).
- The trapezoid rule gives an error of the order $h^2$ with an expansion in powers of $h$, Simpson's rule gives $h^4$, and the rule of Gauss gives $\rho^{-2n}$ for analytic data (@thm:nyst-rates). The determinants of the matrices tend to $D(\lambda)$ with the rate of the rule (@thm:nyst-determinant).
- On a closed curve equal steps are the best simple rule. For a function that is holomorphic in the strip $|\operatorname{Im} t| < a$ the error is at most $\frac{4\pi M}{e^{aN} - 1}$ (@thm:nyst-periodic). So the program for the Dirichlet problem gains digits in proportion to $N$ (@cor:nyst-closed-curve).
- A kernel with a logarithm on the diagonal is split in a logarithm with special weights and a smooth rest (@prop:nyst-log-weights). For smooth data the errors are smaller than each power of $\frac1n$, also for Symm's equation (@thm:nyst-log-convergence).
- Product integration treats the kernel $(t - s)^{-\alpha}$ (@prop:nyst-product-integration). Meshes that become fine near $t = 0$ or near a corner bring back the full rate (@ex:nyst-graded, @ex:nyst-square).
- At the distance $d$ from the unit circle the plain sum has an error of about $e^{-dN}$ (@prop:nyst-close-example). For other curves it is about $e^{-a'N}$ with the width $a'$ of @eq:nyst-inner-width. To repair it, subtract a constant, take more nodes, or use a local expansion around a center at a safe distance (@prop:nyst-local-expansion).
- Outside a disc the potential of many charges is a logarithm for the whole charge plus a short sum of powers, with an error of at most $A c^{-p}$ for $c \ge 2$ (@thm:nyst-multipole). The translations of these sums (@lem:nyst-translations) and a tree of squares give all $N$ sums in $O \big( N (1 + \log \frac1\varepsilon) \big)$ operations if the points are spread evenly (@thm:nyst-cost).
- For projections with $P_n v \to v$ and a compact $K$ the norms $\lVert (I - P_n) K \rVert$ tend to 0, and the error of the method is of the size of $\lVert u - P_n u \rVert$ (@thm:nyst-projection).
- For an equation of the second kind the residuals of a Krylov method fall faster than each geometric sequence (@thm:nyst-krylov). The number of steps in our examples does not grow with $N$ (@ex:nyst-steps).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K_n$ | the operator $u \mapsto \sum_j w_j k(\cdot, x_j) u(x_j)$ of a rule | @sec:nyst-method |
| $L$ | the inverse $(I - K)^{-1}$ in Sections 3 and 4, and the last level of the tree in Section 8 | @sec:nyst-convergence |
| $\delta_n$ | the number $\lVert L \rVert \, \lVert (K_n - K) K_n \rVert$ | @sec:nyst-convergence |
| $h$ | the step of the trapezoid rule | @sec:nyst-rates |
| $D_n(\lambda)$ | the determinant of the matrix $I - \lambda (w_j k(x_i, x_j))$ | @sec:nyst-rates |
| $T_N$ | the rule with $N$ equal steps on $[0, 2\pi]$, as $T_N f$ | @sec:nyst-periodic |
| $a$, $a'$ | the half width of a strip, for the kernel and for the potential at a point | @sec:nyst-periodic |
| $\mathcal{T}_n$ | the trigonometric polynomials of degree $n$ without $\sin nt$ | @sec:nyst-logarithm |
| $R_j(t)$ | the weights for the logarithm | @sec:nyst-logarithm |
| $\Lambda$ | the operator with the kernel $-\frac{1}{4\pi} \log(4 \sin^2 \frac{t - s}{2})$ | @sec:nyst-logarithm |
| $\Pi_m$ | the interpolation that is linear on each interval of a mesh | @sec:nyst-logarithm |
| $S_N(z)$ | the sum with $N$ equal steps for a Cauchy integral | @sec:nyst-close |
| $a_l$ | the coefficients of a local expansion | @sec:nyst-close |
| $Q$, $a_k$ | the total charge and the coefficients of a multipole expansion | @sec:nyst-multipole |
| $A$ | the sum $\sum_j \lvert q_j \rvert$ of the charges | @sec:nyst-multipole |
| $c$ | the ratio of the distance to the radius, for far squares $2\sqrt2 - 1$ | @sec:nyst-multipole |
| $P_n$ | a projection onto a space of finite dimension | @sec:nyst-projection |
| $\mathcal{K}_m$ | the Krylov space, spanned by $g, Kg, \dots, K^{m-1} g$ | @sec:nyst-projection |
