---
title: Eigenvalues of elliptic operators
---

## The min-max principle in N11 {#sec:mmax-link-n11 link=N11}

N11 Chapter 8 works with the forms $a$ and $\langle \cdot, \cdot \rangle_\rho$ of @eq:eei-forms on $H_0^1(U)$ for a bounded $U$. In $L^2(U, \rho \, dx)$ the form $a$ is closed and bounded below, and its operator $\rho^{-1}(-\operatorname{div}(A \nabla \cdot) + c)$ has a compact resolvent. So @eq:eei-minmax is @thm:mmax-min-max with $\Sigma = \infty$, and the minimum is attained. @cor:eei-monotone is @cor:mmax-monotone: in part 1 the forms grow on one space, and in part 2, for $c \ge 0$, each Rayleigh quotient decreases as $\rho$ grows. The Neumann eigenvalues of @prop:eei-neumann come from the same principle on $H^1(U)$. They are not monotone in $U$ (@pit:eei-neumann-monotone), so @thm:mmax-bracketing uses the Neumann condition only on pieces that cover $U$.

Courant's nodal domain bound @thm:eei-courant is also a min-max argument. By @lem:eei-piece, the restrictions of an eigenfunction for $\lambda_k$ to $m$ nodal domains span an $m$-dimensional subspace of $H_0^1(U)$, and there the Rayleigh quotient is at most $\lambda_k$. Hadamard's formula @prop:eei-hadamard moves a simple eigenvalue with the domain, and @eq:eei-faber-krahn bounds $\lambda_1$ below by the area. On the computing side, @cor:eei-min-max gives lower bounds for $\lambda_1$ from positive functions, with no gap $\nu$ as in @thm:mmax-temple, and @eq:eei-weyl-two adds the boundary term to @exr:mmax-weyl-box.

::: check chk:mmax-link-n11
1. Let $c \ge 0$ and $\rho \le \tilde \rho$. Show from @eq:eei-minmax that $\lambda_k \ge \tilde \lambda_k$.
2. Why does the minimum in @eq:eei-minmax exist, while @eq:mmax-mu is an infimum?
:::
