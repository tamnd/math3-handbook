---
title: The model problem again
---

Throughout the chapter, $A = D - L - U$ is a square matrix with an invertible diagonal part $D$, a strictly lower part $-L$ and a strictly upper part $-U$. The three classical methods of C1 are splittings $A = M - N$ (@def:itm-splitting) with the iteration matrices
$$ G_J = D^{-1}(L + U) , \qquad G_{GS} = (D - L)^{-1} U , \qquad G_\omega = (D - \omega L)^{-1} \bigl( (1 - \omega) D + \omega U \bigr) $$ {#eq:cit-three}
of Jacobi, Gauss-Seidel and SOR (@def:itm-sor). Each converges for every start exactly when the spectral radius of its matrix is below 1 (@thm:itm-splitting-converges).

## The model problem

Our test matrix is the 5-point matrix $A$ of the $m \times m$ grid with the points numbered row by row. It has 4 on the diagonal and $-1$ for each pair of neighbours, so it is $h^{2}$ times the discrete Laplacian $A_2$ of @def:itm-discrete-laplacian, with $h = 1/(m + 1)$. Scaling does not change any of the iterations. By @prop:itm-laplacian-eigen, the eigenvalues of $A$ are $4 - 2\cos k\pi h - 2\cos l\pi h$ for $1 \le k, l \le m$. Here $D = 4I$, so $G_J = I - A/4$ has the eigenvalues
$$ \mu_{kl} = \tfrac{1}{2} (\cos k\pi h + \cos l\pi h) , \qquad \rho(G_J) = \cos \pi h . $$ {#eq:cit-jacobi-eig}
@fig:cit-jacobi-spectrum shows them for $m = 7$.

::: figure fig:cit-jacobi-spectrum {fig=c3-cit-jacobi-spectrum width=0.85}
The 49 eigenvalues $\mu_{kl}$ of $G_J$ for the $7 \times 7$ grid, $h = 1/8$. A column of dots is an eigenvalue of higher multiplicity, and 0 has multiplicity 7. The set is symmetric about 0, and $\rho(G_J) = \cos(\pi/8) = 0.924$.
:::

The spectrum is symmetric: $\mu_{m + 1 - k, m + 1 - l} = -\mu_{kl}$. @sec:cit-young shows that this symmetry holds for a whole class of matrices, and that it fixes the eigenvalues of SOR.

## Four rates

C1 found the rates of Jacobi and Gauss-Seidel on the model problem (@prop:itm-model-rates) and the best SOR parameter (@prop:itm-optimal-omega). @sec:cit-chebyshev adds Chebyshev acceleration. With $d = 6$ digits, @eq:itm-steps predicts $6 \ln 10 / (-\ln \rho)$ steps, which we round up. For $m = 31$:

| Method | $\rho$ | for $h = 1/32$ | predicted | measured |
| --- | --- | --- | --- | --- |
| Jacobi | $\cos \pi h$ | 0.99518 | 2,863 | 2,825 |
| Gauss-Seidel | $\cos^{2} \pi h$ | 0.99039 | 1,432 | 1,414 |
| SOR, $\omega_{\mathrm{opt}} = 1.8215$ | $\omega_{\mathrm{opt}} - 1$ | 0.8215 | 71 | 94 |
| Chebyshev | $\sqrt{\omega_{\mathrm{opt}} - 1}$ | 0.9063 | 141 | 147 |

The predictions are close, except for SOR. At $\omega_{\mathrm{opt}}$ two eigenvalues of $G_\omega$ meet and $G_\omega$ has a Jordan block, so the error behaves like $k \rho^{k}$ and not like $\rho^{k}$. The gaps $1 - \rho$ are of the order $h^{2}$ for Jacobi and Gauss-Seidel, and of the order $h$ for the other two. When $h$ is halved, the first two need 4 times as many steps and the other two need twice as many.

The plan of the chapter follows these numbers. @sec:cit-m-matrices and @sec:cit-regular prove that Jacobi and Gauss-Seidel converge for a large class of matrices, and that Gauss-Seidel is faster. @sec:cit-young proves the relation between SOR and Jacobi. @sec:cit-chebyshev explains the Chebyshev rate, and @sec:cit-ssor treats symmetric and block variants.

::: check chk:cit-opening
1. What are the largest and the smallest eigenvalue of $G_J$ for the $3 \times 3$ grid?
2. About how many Jacobi steps does the $63 \times 63$ grid need for six digits?
3. Why does Gauss-Seidel need about half as many steps as Jacobi?
:::
