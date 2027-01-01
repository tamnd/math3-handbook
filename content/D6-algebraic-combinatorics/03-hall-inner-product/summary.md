---
title: Summary
---

- The coefficients of $h_\lambda$ and $p_\lambda$ in the basis $m_\mu$ count tables and maps that fit: $N_{\lambda\mu}$ and $R_{\lambda\mu}$. The matrix $R$ is triangular for the dominance order (@prop:hinn-transition).
- The Cauchy kernel $\prod 1/(1 - x_i y_j)$ is $\sum_\lambda h_\lambda(x) m_\lambda(y) = \sum_\lambda p_\lambda(x) p_\lambda(y)/z_\lambda$, and the dual kernel has the same form with $e_\lambda$ and the signs $\varepsilon_\lambda$ (@thm:hinn-cauchy-kernel).
- The Hall inner product makes $h$ and $m$ dual bases (@def:hinn-hall-inner-product). Two families are dual bases if and only if they expand the kernel (@thm:hinn-dual-bases). The form is symmetric and positive definite, the $p_\lambda$ are orthogonal with the norms $z_\lambda$, and $\omega$ is an isometry (@cor:hinn-isometry).
- An orthonormal $\mathbb{Z}$-basis of $\Lambda^n$ is unique up to order and signs (@prop:hinn-orthonormal-unique). The forgotten functions $f_\lambda = \omega(m_\lambda)$ are dual to the $e_\lambda$ (@prop:hinn-forgotten).
- The coproduct $f \mapsto f(x, y)$ is adjoint to the product (@thm:hinn-coproduct). The skewing operator $f^\perp$ is adjoint to the product with $f$. It has the rules of @prop:hinn-skewing, among them $p_k^\perp = k \, \partial/\partial p_k$.
- The number of $k$-regular graphs on $n$ labelled vertices is $\langle h_k^n, G_{nk} \rangle$, and $G$ is an exponential in the power sums (@thm:hinn-regular-graphs).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N_{\lambda\mu}$ | the number of tables with entries in $\mathbb{N}$, row sums $\lambda$ and column sums $\mu$ | @sec:hinn-transition |
| $R_{\lambda\mu}$ | the coefficient of $m_\mu$ in $p_\lambda$ | @sec:hinn-transition |
| $\mathbb{Z}[\![x, y]\!]$ | the formal series of any degree in two sets of variables | @sec:hinn-kernel |
| $K$, $L$ | the Cauchy kernel and the dual Cauchy kernel | @sec:hinn-kernel |
| $\langle f, g \rangle$ | the Hall inner product | @sec:hinn-inner-product |
| $f_\lambda$ | the forgotten symmetric function $\omega(m_\lambda)$ | @sec:hinn-orthonormal |
| $f(x, y)$ | $f$ in the variables $x_1, x_2, \dots, y_1, y_2, \dots$ | @sec:hinn-coproduct |
| $f^\perp$ | the skewing operator of $f$ | @sec:hinn-skewing |
| $r_k(n)$ | the number of $k$-regular graphs on $1, \dots, n$ | @sec:hinn-regular-graphs |
| $G$, $G_d$ | the product $\prod_{i < j} (1 + x_i x_j)$ and its part of degree $d$ | @sec:hinn-regular-graphs |
