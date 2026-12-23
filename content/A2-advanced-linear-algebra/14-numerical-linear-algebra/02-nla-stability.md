---
title: Backward stability
---

An algorithm computes a map $f$ from data to answers, such as $(A, b) \mapsto A^{-1} b$, and it returns $\hat{y}$ in place of $y = f(x)$. The distance from $\hat{y}$ to $y$ is the forward error. It is often hard to bound directly, and @fig:nla-backward-error shows the other question to ask: for which data is $\hat{y}$ the exact answer?

::: figure fig:nla-backward-error {fig=a2-nla-backward-error width=0.9}
The exact map $f$ takes $x$ to $y$, and the algorithm returns $\hat{y}$. If $\hat{y} = f(\hat{x})$, the distance from $x$ to $\hat{x}$ is a backward error, and the distance from $y$ to $\hat{y}$ is the forward error.
:::

::: definition def:nla-backward-stable (Backward stable algorithm) {lean="none: the rounding model is an assumption about the hardware; the proofs of backward stability are in C3"}
An algorithm for $f$ is **backward stable** if for each input $x$ its output $\hat{y}$ under @eq:nla-model is $f(\hat{x})$ for some $\hat{x}$ with $\lVert \hat{x} - x \rVert \le c \, u \lVert x \rVert$. Here $c$ depends on the size of the problem but not on $x$ or $u$.
:::

The data of a computation are rarely exact. They come from measurements or from an earlier computation with its own errors. A backward stable algorithm gives the exact answer to a problem within the uncertainty of its data, and no algorithm can be asked for more. The inner product is backward stable by @prop:nla-dot, with $c = \gamma_n / u \approx n$, if we let only $y$ change. The forward error then follows from the condition number of the problem: as long as $\kappa \, c \, u$ is small,
$$ \text{relative forward error} \lesssim \kappa \times \text{relative backward error} . $$ {#eq:nla-rule}
For a linear system this is @thm:man-perturbation with $E = \hat{A} - A$ and $e = 0$. So a backward stable solver loses about $\log_{10} \kappa(A)$ of the 16 decimal digits of `float64`, as @fig:man-error-bound showed, and the loss comes from the problem, not from the solver.

Not every accurate algorithm is backward stable. The outer product $x y^{\mathsf T}$ is computed with a relative error at most $u$ in each entry, but the computed matrix usually has rank 2 (@exr:nla-outer-product), so it is not $\hat{x} \hat{y}^{\mathsf T}$ for any vectors.

## Householder QR and elimination

The two factorizations of A1 behave differently. Householder QR (@alg:householder-qr) multiplies by reflections, which are orthogonal, and an orthogonal map does not enlarge errors in the 2-norm.

::: proposition prop:nla-householder-stable (Householder QR is backward stable) {lean="none: the rounding model is an assumption about the hardware; the proofs of backward stability are in C3"}
Let $\hat{R}$ be the triangular factor that @alg:householder-qr computes for an $m \times n$ matrix $A$ under @eq:nla-model. There is an orthogonal $Q$ with $A + \Delta A = Q \hat{R}$, and each column satisfies $\lVert \Delta a_j \rVert_2 \le c_{mn} u \lVert a_j \rVert_2$ with $c_{mn}$ a modest multiple of $mn$.
:::

We do not prove this; [@higham2002], Chapter 19, does. Elimination is different, because its multipliers can be large. With partial pivoting each multiplier has size at most 1, but the entries of $U$ can still grow. The [growth factor]{.idx} of elimination on $A$ is
$$ \rho_n = \frac{\max_{i, j} \lvert u_{ij} \rvert}{\max_{i, j} \lvert a_{ij} \rvert} , $$
where the maximum in the numerator runs over all the intermediate matrices of the elimination. The error analysis of Wilkinson [@wilkinson1961], in the form of [@higham2002], Chapter 9, shows that the computed $\hat{L}$ and $\hat{U}$ satisfy $\hat{L} \hat{U} = PA + \Delta A$ with $\lvert \Delta A \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert$ entry by entry. With $\lvert \hat{l}_{ij} \rvert \le 1$ this gives $\lvert \Delta a_{ij} \rvert \le \gamma_n \, n \rho_n \max \lvert a_{ij} \rvert$. So elimination with partial pivoting is backward stable when $\rho_n$ is small.

::: proposition prop:nla-growth (The growth factor) {lean="none: the proof follows the entries through each step of elimination with partial pivoting, and it is long"}
Elimination with partial pivoting on an invertible $n \times n$ matrix has $\rho_n \le 2^{n - 1}$. The bound is attained by the matrix $W_n$ with 1 on the diagonal and in the last column, $-1$ below the diagonal and 0 elsewhere.
:::

::: proof
A step replaces $a_{ij}$ by $a_{ij} - l_{ik} a_{kj}$ with $\lvert l_{ik} \rvert \le 1$, so the largest entry at most doubles. There are $n - 1$ steps. For $W_n$ no rows are exchanged, since all the candidates for a pivot have size 1, and step $k$ doubles the last column below row $k$. So the last column of $U$ is $(1, 2, 4, \dots, 2^{n - 1})$. @fig:nla-growth-factor compares this bound with the growth for random matrices.
:::

::: figure fig:nla-growth-factor {fig=a2-nla-growth-factor width=0.95}
The growth factor of elimination with partial pivoting for $n = 2, \dots, 40$. Wilkinson's matrix $W_n$ (dots) attains $2^{n - 1}$. For random matrices with independent normal entries (circles, the mean of 25 matrices for each $n$) the growth stays below 10.
:::

For $n = 60$ the bound $2^{59}$ times $u$ is larger than 1, so the bound promises nothing. @fig:nla-growth-factor shows that matrices met in practice behave far better. Why large growth is so rare is still not fully understood; [@trefethenbau1997], Lecture 22, discusses it. Libraries use partial pivoting because it is cheap and, in practice, stable.

::: check chk:nla-stability
1. A solver for $Ax = b$ with $\kappa(A) = 10^{8}$ is backward stable with $c = 10$. How many correct digits can you expect in `float64`?
2. Run elimination with partial pivoting on $W_3$ and find $\rho_3$.
3. Why does an orthogonal $Q$ give $\lVert Q (v + e) - Qv \rVert_2 = \lVert e \rVert_2$?
:::
