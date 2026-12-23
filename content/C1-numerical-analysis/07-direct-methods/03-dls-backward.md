---
title: The backward error of elimination
---

Solve $H_8 x = b$, where $H_8$ is the Hilbert matrix of order 8 with entries $1/(i + j - 1)$ rounded to double precision and $b$ is the vector of ones. LU with partial pivoting returns $\hat{x}$ with a relative error of about $10^{-8}$: half the digits are wrong. Yet the residual is tiny. The backward error $\lVert b - H_8 \hat{x} \rVert_\infty / (\lVert H_8 \rVert_\infty \lVert \hat{x} \rVert_\infty + \lVert b \rVert_\infty)$ is about $4 \cdot 10^{-18}$, below $u$. So $\hat{x}$ is the exact solution of a system that differs from the stored one in the last bit, and the lost digits come from the condition number $\kappa_\infty(H_8) \approx 3.4 \cdot 10^{10}$, not from the algorithm. This section proves that this is the general behaviour of elimination, with the growth factor as the only factor that can spoil it.

## Wilkinson's theorem

We use the [[backward-error|backward error]] of Chapter 1 in the componentwise form of @thm:dls-triangular-backward. Write $\lvert M \rvert$ for the matrix of the absolute values of the entries of $M$, and read inequalities between matrices entry by entry.

::: theorem thm:dls-wilkinson (Backward error of Gaussian elimination) {lean="none: the proof is long: an induction on the steps of elimination in the standard model of this library"}
Let $A$ be an $n \times n$ matrix with $3nu < 1$, and suppose that elimination in floating point with the row exchanges $P$ runs to the end with computed factors $\hat{L}$ and $\hat{U}$. Then
$$ \hat{L} \hat{U} = PA + \Delta A_1 , \qquad \lvert \Delta A_1 \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert . $$
If $\hat{x}$ is computed from $\hat{L}$ and $\hat{U}$ by forward and back substitution, then
$$ (A + \Delta A) \hat{x} = b , \qquad \lvert \Delta A \rvert \le \gamma_{3n} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert . $$ {#eq:dls-wilkinson}
:::

::: proof
Row exchanges are exact, so we may assume that the rows of $A$ were exchanged first and prove the result for $PA$, which we call $A$ again. Fix $(i, j)$ with $i \le j$. Elimination changes the entry $a_{ij}$ at the steps $k = 1, \dots, i - 1$ by $s_k = \operatorname{fl}(s_{k - 1} - \operatorname{fl}(\hat{l}_{ik} \hat{u}_{kj}))$ with $s_0 = a_{ij}$, and then $\hat{u}_{ij} = s_{i - 1}$. This is the computation of one row of forward substitution without the final division. The steps of the proof of @thm:dls-triangular-backward give
$$ a_{ij} = \sum_{k < i} \hat{l}_{ik} \hat{u}_{kj} (1 + \theta_{k}) + \hat{u}_{ij} (1 + \theta_{i}) , $$
where each $1 + \theta_k$ is a product of at most $n$ factors $1 + \delta$ with $\lvert \delta \rvert \le u$, so $\lvert \theta_k \rvert \le \gamma_n$ by @lem:nla-gamma. For $i > j$ the entry is changed at the steps $k < j$ and then divided: $\hat{l}_{ij} = \operatorname{fl}(s_{j - 1} / \hat{u}_{jj})$. This is a full row of forward substitution, and the same argument gives $a_{ij} = \sum_{k \le j} \hat{l}_{ik} \hat{u}_{kj} (1 + \theta_k)$ with $\lvert \theta_k \rvert \le \gamma_n$. In both cases $(\hat{L} \hat{U})_{ij} - a_{ij} = -\sum_k \hat{l}_{ik} \hat{u}_{kj} \theta_k$, which is at most $\gamma_n (\lvert \hat{L} \rvert \lvert \hat{U} \rvert)_{ij}$ in size. This proves the first statement.

For the solve, @thm:dls-triangular-backward gives $(\hat{L} + \Delta L) \hat{y} = Pb$ and $(\hat{U} + \Delta U) \hat{x} = \hat{y}$ with $\lvert \Delta L \rvert \le \gamma_n \lvert \hat{L} \rvert$ and $\lvert \Delta U \rvert \le \gamma_n \lvert \hat{U} \rvert$. Hence
$$ (\hat{L} + \Delta L)(\hat{U} + \Delta U) \hat{x} = (PA + \Delta A_1 + \hat{L} \Delta U + \Delta L \hat{U} + \Delta L \Delta U) \hat{x} = Pb . $$
The four error terms are bounded by $(3 \gamma_n + \gamma_n^{2}) \lvert \hat{L} \rvert \lvert \hat{U} \rvert$. With $t = nu$,
$$ 3 \gamma_n + \gamma_n^{2} = \frac{3t - 2t^{2}}{(1 - t)^{2}} \le \frac{3t}{1 - 3t} = \gamma_{3n} , $$
since cross-multiplying gives $3t - 11t^{2} + 6t^{3} \le 3t - 6t^{2} + 3t^{3}$, that is $3t^{3} \le 5t^{2}$, which holds for $t < 1$. Multiply by $P^{\mathsf T}$ to get @eq:dls-wilkinson.
:::

The bound is in terms of the computed factors, so it is a statement about the size of their entries. If $\lvert \hat{L} \rvert \lvert \hat{U} \rvert$ is of the size of $\lvert A \rvert$, elimination is backward stable in the strongest sense. If the entries grew, the bound grows with them. This is the growth factor of @sec:dls-pivoting.

::: corollary cor:dls-normwise (Normwise backward error) {lean="none: the proof needs the backward error of Gaussian elimination, which this library has not stated yet"}
Under partial pivoting the solution of @thm:dls-wilkinson satisfies $(A + \Delta A) \hat{x} = b$ with
$$ \lVert \Delta A \rVert_\infty \le \gamma_{3n} \, n^{2} \rho_n \lVert A \rVert_\infty , $$
where $\rho_n$ is the growth factor of the computed elimination.
:::

::: proof
Partial pivoting gives $\lvert \hat{l}_{ij} \rvert \le 1$, so every row sum of $\lvert \hat{L} \rvert$ is at most $n$. Every entry of $\hat{U}$ is an entry of one of the matrices of the elimination, so $\lvert \hat{u}_{ij} \rvert \le \rho_n \max \lvert a_{ij} \rvert \le \rho_n \lVert A \rVert_\infty$, and every row sum of $\lvert \hat{U} \rvert$ is at most $n \rho_n \lVert A \rVert_\infty$. The $\infty$-norm is the largest row sum, it is the same for $M$ and $\lvert M \rvert$, it does not change under a permutation of the rows, and it is submultiplicative. So $\lVert \Delta A \rVert_\infty \le \gamma_{3n} \cdot n \cdot n \rho_n \lVert A \rVert_\infty$.
:::

The factor $n^{2}$ is a worst case; the rounding errors of a long computation tend to cancel, and in practice $\lVert \Delta A \rVert / \lVert A \rVert$ is a modest multiple of $u$ whenever $\rho_n$ is small. The true difficulty is $\rho_n$, and @prop:dls-growth-bound says that it can be $2^{n - 1}$.

## From backward error to forward error

The backward error bound turns into a forward error bound by the perturbation theorem of A2. Put $E = \Delta A$ and $e = 0$ in @thm:man-perturbation:
$$ \frac{\lVert \hat{x} - x \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{\kappa_\infty(A) \, \epsilon}{1 - \kappa_\infty(A) \, \epsilon} , \qquad \epsilon = \gamma_{3n} \, n^{2} \rho_n . $$
In words: forward error $\lesssim$ [[condition-number|condition number]] $\times$ backward error. The algorithm controls the second factor; the first belongs to the problem, and no algorithm in the same precision can remove it.

@fig:dls-backward shows both errors for matrices with a prescribed condition number. The backward error does not depend on $\kappa$ at all; the forward error grows in proportion to $\kappa$. The estimate $\kappa u$ is realistic: for $\kappa \ge 10^{4}$ the observed errors lie within three powers of ten below it, and most lie within one.

::: figure fig:dls-backward {fig=c1-dls-backward width=0.9}
Backward error (dots) and forward error (hollow accent circles) of LU with partial pivoting for random $20 \times 20$ matrices with $\kappa_2(A) = 1, 10, \dots, 10^{13}$, five matrices for each value, on scales of powers of ten in both axes. The backward error stays below $u \approx 1.1 \cdot 10^{-16}$ for every matrix. The forward error follows the dashed line $\kappa u$: it stays below $20 \kappa u$, and for $\kappa \ge 10^{4}$ above $\kappa u / 10^{3}$.
:::

Example: for $H_8$ above, $\kappa_\infty u \approx 3.4 \cdot 10^{10} \cdot 1.1 \cdot 10^{-16} \approx 3.8 \cdot 10^{-6}$, and the observed error $10^{-8}$ is below it.

Non-example: a small residual is not evidence of a small error. For $H_8$ the residual is at the level of rounding, and the error is $10^{-8}$. For an ill conditioned matrix the residual measures only the backward error. To learn the forward error one needs an estimate of $\kappa$, which LAPACK computes from the factors in $O(n^{2})$ flops [@higham2002, Chapter 15].

::: pitfall pit:dls-residual
A program that checks its answer by computing $b - A\hat{x}$ and finding it small has checked the algorithm, not the answer. Report the condition number, or an estimate of it, next to the solution.
:::

::: check chk:dls-backward
1. Why is the bound of @thm:dls-wilkinson stated with $\lvert \hat{L} \rvert \lvert \hat{U} \rvert$ and not with $\lvert A \rvert$?
2. A system has $\kappa_\infty(A) = 10^{6}$ and $\rho_n = 4$. About how many correct digits does LU with partial pivoting give in double precision?
3. Which of the two errors in @fig:dls-backward would change if we used complete pivoting?
:::
