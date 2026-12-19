---
title: The milestone in one picture
---

Let $A$ be a symmetric positive definite $n \times n$ matrix and $x^{*}$ the solution of $A x = b$. Conjugate gradients start from $x_0 = 0$ and take $x_k$ in the Krylov subspace $\mathcal{K}_k(A, b)$. The error is $e_k = x^{*} - x_k$, and we measure it in the norm $\lVert e \rVert_A = (e^{\mathsf T} A e)^{1/2}$ of @def:cgm-energy-norm. With $\kappa = \lambda_n / \lambda_1$, the ratio of the largest to the smallest eigenvalue, C1 proved $\lVert e_k \rVert_A \le 2 \sigma^k \lVert e_0 \rVert_A$ with
$$ \sigma = \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} . $$ {#eq:cgm-sigma}

@fig:cgm-opening runs CG on the 5-point matrix of the $m \times m$ grid of @sec:cit-opening with a right side from the generator of the Go tests. Its condition number is $\kappa = \cot^{2}(\pi / (2(m + 1)))$, which is 103.1, 414.3 and 1659.4 for $m = 15$, $31$ and $63$. The rates are $\sigma = 0.8207$, $0.9063$ and $0.9521$. The value 0.9063 is the rate of Chebyshev acceleration of Jacobi in Chapter 9 for the same grid. CG reaches it without being told the interval of the eigenvalues.

Three things stand out in the figure. The error stays under the bound at every step, as it must. Doubling $m$ doubles $\sqrt{\kappa}$ and about doubles the number of steps: 42, 83 and 166 steps bring the error to $10^{-6}$. And CG needs only a little more than half the steps of the bound, which asks for 74, 148 and 296.

The chapter explains each of these. @sec:cgm-derivation derives CG from the Lanczos process and shows why its iterates are optimal. @sec:cgm-polynomial turns the optimality into a problem about polynomials. @sec:cgm-chebyshev solves that problem on an interval and proves that no better bound follows from $\kappa$. @sec:cgm-superlinear shows how the eigenvalues inside the interval let CG beat the bound. @sec:cgm-finite studies CG in floating point, and @sec:cgm-normal applies CG to least squares.

::: check chk:cgm-opening
1. Show that $\sqrt{\kappa} \approx 2(m + 1)/\pi$ for large $m$. Why does the number of steps grow like $m$?
2. Find $\sigma$ from $\kappa = 414.3$.
3. Which norm of the error does CG make as small as possible over $\mathcal{K}_k(A, b)$?
:::
