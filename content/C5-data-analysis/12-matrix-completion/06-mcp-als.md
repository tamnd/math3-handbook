---
title: Alternating least squares
---

Soft-impute needs an SVD at each step, and it stores the full matrix $Z$. A service for films has millions of users, and this is too much. A matrix of rank $k$ is $U V^{\mathsf T}$, and the factors hold only $(m + n) k$ numbers. The variational form @eq:mcp-variational tells us which penalty to put on them.

## The objective

::: definition def:mcp-als (Alternating least squares)
Let $Y$, $\Omega$ and $\lambda > 0$ be as in @eq:mcp-objective, and $k \ge 1$. For $U \in \mathbb{R}^{m \times k}$ and $V \in \mathbb{R}^{n \times k}$ let
$$ F(U, V) = \tfrac12 \lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F^2 + \tfrac{\lambda}{2} \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) . $$ {#eq:mcp-als}
**Alternating least squares**, or **ALS**, starts from $V_0$ and repeats: $U_{t+1}$ minimizes $F(\cdot, V_t)$, then $V_{t+1}$ minimizes $F(U_{t+1}, \cdot)$.
:::

::: lean def:mcp-als
:::

For fixed $V$, the function $F(U, V)$ is a sum over the rows of $U$. Let $\Omega_i = \{ j : (i, j) \in \Omega \}$, let $V_i$ hold the rows $j \in \Omega_i$ of $V$, and let $y_i$ hold the entries $Y_{ij}$, $j \in \Omega_i$.

::: proposition prop:mcp-als-ridge (Each row is a ridge regression)
For fixed $V$, the minimizer of $F(\cdot, V)$ is unique, and its row $i$ is
$$ u_i = (V_i^{\mathsf T} V_i + \lambda I)^{-1} V_i^{\mathsf T} y_i , $$
the ridge regression of $y_i$ on the rows of $V_i$ with the penalty $\lambda$. The same holds for $V$ with $U$ fixed, with the columns of $Y$ in place of the rows.
:::

::: lean prop:mcp-als-ridge
:::

The proof is @exr:mcp-als-ridge. Ridge regression is @prop:ols-ridge-svd of P2, and Chapter 4 of this volume studies it. A row with no samples gets $u_i = 0$.

::: algorithm alg:mcp-als (Alternating least squares)
Input: $Y$ and the mask of $\Omega$, $k$, $\lambda > 0$, a start $V_0 \in \mathbb{R}^{n \times k}$ and the number of steps $T$.
1. repeat $T$ times:
2. for each row $i$: solve $(V_i^{\mathsf T} V_i + \lambda I) u_i = V_i^{\mathsf T} y_i$ by the Cholesky factorization
3. for each column $j$: solve $(U_j^{\mathsf T} U_j + \lambda I) v_j = U_j^{\mathsf T} y^j$, with $U_j$ the rows $i$ of $U$ with $(i, j) \in \Omega$ and $y^j$ the observed entries of column $j$
4. return $U$ and $V$, and the guess $U V^{\mathsf T}$
:::

A step costs about $|\Omega| k^2 + (m + n) k^3$ operations. The rows are independent, so the work splits over many machines. The function `ALS` of the package `complete` follows the algorithm, and `RidgeRows` does step 2.

## The link with the nuclear norm

::: theorem thm:mcp-als-descent (ALS decreases the objective)
Let $f$ be @eq:mcp-objective with the same $\lambda$. Then:

1. $F(U_{t+1}, V_{t+1}) \le F(U_{t+1}, V_t) \le F(U_t, V_t)$ for each $t \ge 1$, where $U_t$ and $V_t$ are the factors after round $t$ from the start $V_0$, so $F(U_t, V_t)$ converges;
2. $F(U, V) \ge f(U V^{\mathsf T}) \ge f^*$ for all $U$ and $V$;
3. if a minimizer $\hat Z$ of $f$ has $\operatorname{rank} \hat Z \le k$, then the least value of $F$ is $f^*$, and the factors of $\hat Z$ in @thm:mcp-variational reach it.
:::

::: proof
Part 1: each half step minimizes $F$ over one factor with the other fixed, so it does not increase $F$, and $F \ge 0$. Part 2: the proof of @thm:mcp-variational shows $\lVert U V^{\mathsf T} \rVert_* \le \frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$ for all $U$ and $V$, so $F(U, V) \ge f(U V^{\mathsf T})$. Part 3: for $U = [U_z \Sigma^{1/2}, 0]$ and $V = [V_z \Sigma^{1/2}, 0]$ from the SVD of $\hat Z$, equality holds in @eq:mcp-variational, so $F(U, V) = f(\hat Z) = f^*$.
:::

::: lean thm:mcp-als-descent
:::

So for $k$ at least the rank of the solution, the problem in the factors has the same least value as the convex problem. But $F$ is not convex, and ALS may stop at a point that is not a minimizer. Ge, Lee and Ma studied a symmetric $d \times d$ matrix $M = Z Z^{\mathsf T}$ of rank $r$ and condition number $\kappa$, with incoherence $\mu$. They fit $U U^{\mathsf T}$ to the samples, with $U$ of $r$ columns and a penalty on the rows of $U$ of large norm. Each entry is observed independently with a probability $p$ of the order of a polynomial in $\mu$, $r$ and $\kappa$ times $\log^2 d / d$. They proved that then every local minimum is a global minimum, with high probability [@ge2016]. So local methods do not get stuck there, although nothing in this chapter proves it for $F$.

@fig:mcp-als runs ALS on the centred digits at $f = \frac12$ and $\lambda_3 = 105.90$, where soft-impute gives a solution of rank 16 and $f^* = 406745.80$. The 20 starts $V_0$ hold standard normal numbers of the seeds 1 to 20. With $k = 12$ every run stops at a gap $F - f^*$ near 362.7: the factors have too few columns for the solution of rank 16. With $k = 16$ the gap after 100 steps lies between about $10^{-7}$ and $2.9$, since some runs stay longer on a plateau. With $k = 20$ it lies between $3.6 \times 10^{-3}$ and $8.7 \times 10^{-3}$.

::: figure fig:mcp-als {fig=c5-mcp-als width=0.85}
The gap $F(U_t, V_t) - f^*$ of alternating least squares on the centred digits at $f = \frac12$ and $\lambda = 105.90$, with $k = 12$, 16 and 20 columns from 20 random starts each, on a log scale.
:::

::: check chk:mcp-als
1. With $V$ fixed, what is $u_i$ when row $i$ has no samples?
2. Show from @eq:mcp-variational that $F(U, V) \ge f(U V^{\mathsf T})$.
3. How many numbers do the factors of the digits hold for $k = 16$, against the 115008 entries?
:::
