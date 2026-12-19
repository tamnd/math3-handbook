---
title: The energy norm and polynomials
---

The optimality of CG is a statement about vectors. This section turns it into a statement about polynomials, which the next section solves.

## The residual polynomial

A vector of $\mathcal{K}_k(A, b)$ is $q(A) b$ for a polynomial $q$ of degree less than $k$. With $b = A x^{*}$ its error is
$$ x^{*} - q(A) b = \bigl( I - A q(A) \bigr) x^{*} = p(A) e_0 , \qquad p(\lambda) = 1 - \lambda q(\lambda) . $$
As in Chapter 11, let $\mathcal{P}_k^0$ be the set of real polynomials $p$ of degree at most $k$ with $p(0) = 1$. Every $p \in \mathcal{P}_k^0$ arises in this way, so the optimality @eq:cgm-pythagoras says $\lVert e_k \rVert_A = \min_{p \in \mathcal{P}_k^0} \lVert p(A) e_0 \rVert_A$. This is the first half of @prop:itm-cg-polynomial, where C1 writes $\mathcal{P}_k$ for $\mathcal{P}_k^0$.

Write $e_0 = \sum_i c_i u_i$ with orthonormal eigenvectors $u_i$ of $A$. Then
$$ \lVert p(A) e_0 \rVert_A^{2} = \sum_{i = 1}^{n} \lambda_i c_i^{2} \, p(\lambda_i)^{2} . $$ {#eq:cgm-weighted}
So CG solves a weighted least squares problem for polynomials on the eigenvalues, with the weights $\lambda_i c_i^{2}$. The bound @eq:itm-cg-minmax of C1 replaces the weighted sum by the largest $p(\lambda_i)^{2}$:
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \min_{p \in \mathcal{P}_k^0} \max_{i} \lvert p(\lambda_i) \rvert . $$ {#eq:cgm-minmax}
The right side does not depend on $b$. For each $k$ there is a start for which equality holds, so @eq:cgm-minmax is the best bound that uses the eigenvalues only through their positions [@greenbaum1997].

## The zeros are Ritz values

The polynomial $p_k$ of step $k$, with $e_k = p_k(A) e_0$, has a simple description. By @eq:cgm-galerkin, $r_k = p_k(A) b$ is a multiple of $v_{k + 1}$. Chapter 10 showed that $v_{k + 1}$ is a multiple of $\pi_k(A) v_1$, where $\pi_k$ is the characteristic polynomial of the Lanczos matrix (@sec:arn-lanczos). A polynomial of degree at most $k$ is determined by the vector $p(A) b$ as long as $k$ is less than the degree of the minimal polynomial of $b$. Hence $p_k$ is a multiple of $\pi_k$, and $p_k(0) = 1$ fixes it:
$$ p_k(\lambda) = \frac{\pi_k(\lambda)}{\pi_k(0)} = \prod_{j = 1}^{k} \Bigl( 1 - \frac{\lambda}{\theta_j^{(k)}} \Bigr) , $$ {#eq:cgm-ritz-poly}
where $\theta_1^{(k)}, \dots, \theta_k^{(k)}$ are the Ritz values of step $k$, the eigenvalues of $J_k$. CG places the zeros of its polynomial at the Ritz values. When a Ritz value is close to an eigenvalue, the matching term of @eq:cgm-weighted is nearly removed. @sec:cgm-superlinear uses this.

## Termination

If $A$ has $d$ distinct eigenvalues, the polynomial with zeros at all of them is in $\mathcal{P}_d^0$, and @eq:cgm-minmax gives $e_d = 0$. This is @cor:itm-cg-distinct. The same holds when $e_0$ has components along only $d$ eigenvalues. For a $2 \times 2$ matrix CG ends in two steps, as @fig:cgm-conjugate shows.

In practice $n$ is large and $d$ is close to $n$, so termination matters less than the speed before it. The minimum over the discrete set $\{\lambda_i\}$ is hard to compute without the eigenvalues. If we know only that they lie in an interval $[a, b]$ with $a > 0$, we can bound the minimum over the set by the minimum over the whole interval. That is the problem of the next section.

::: check chk:cgm-polynomial
1. Why does $p(0) = 1$ hold for every residual polynomial?
2. Which eigenvalues matter little in @eq:cgm-weighted when $e_0$ is smooth, with $c_i$ small for the large $\lambda_i$?
3. Find $p_1$ for CG on the $2 \times 2$ example of @exr:cgm-hand from $\theta_1^{(1)} = \delta_1$.
:::
