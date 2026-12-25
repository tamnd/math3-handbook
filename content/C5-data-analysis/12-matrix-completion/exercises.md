---
title: Exercises
---

::: exercise exr:mcp-two-by-two {level=1}
Show that each $A \in \mathbb{R}^{2 \times 2}$ has $\lVert A \rVert_*^2 = \lVert A \rVert_F^2 + 2 |\det A|$. Find the nuclear norm of the matrix with the rows $(1, 2)$ and $(3, 4)$.
:::

::: exercise exr:mcp-threshold {level=1}
Let $A = \operatorname{diag}(5, 2, 0.5)$. Find $\mathcal{D}_1(A)$ and $H_1(A)$, with their ranks and nuclear norms. Evaluate @eq:mcp-prox with $\lambda = 1$ at both, and check that $\mathcal{D}_1(A)$ gives the smaller value.
:::

::: exercise exr:mcp-degrees {level=1}
Show that each $n \times p$ matrix of rank $r$ is $A B^{\mathsf T}$ with $A$ of size $n \times r$ and $B$ of size $p \times r$, both of rank $r$. Show that $A B^{\mathsf T} = A' B'^{\mathsf T}$ for two such pairs if and only if $A' = A R$ and $B' = B R^{-\mathsf T}$ for an invertible $r \times r$ matrix $R$. Conclude that these matrices have $r (n + p - r)$ free numbers, and find the count for $n = p = 200$ and $r = 5$.
:::

::: exercise exr:mcp-unrecoverable {level=2}
Prove @prop:mcp-unrecoverable.
:::

::: exercise exr:mcp-als-ridge {level=2}
Prove @prop:mcp-als-ridge.
:::

::: exercise exr:mcp-trace-subgradient {level=2}
Let $X = U \Sigma V^{\mathsf T}$ be a compact SVD. Show with the trace inequality @eq:cond-trace-inequality, and without @thm:mcp-subdifferential, that $U V^{\mathsf T}$ is a subgradient of the nuclear norm at $X$.
:::

::: exercise exr:mcp-psd-trace {level=2}
Show that the nuclear norm of a positive semidefinite matrix is its trace, and that a symmetric matrix with the eigenvalues $\lambda_i$ has the nuclear norm $\sum_i |\lambda_i|$. Show that $|\operatorname{tr} A| \le \lVert A \rVert_*$ for each square $A$. When does equality hold for a symmetric $A$?
:::

::: exercise exr:mcp-norm-chain {level=2}
Let $A$ have rank $r \ge 1$. Show that $\lVert A \rVert_2 \le \lVert A \rVert_F \le \lVert A \rVert_* \le \sqrt r \, \lVert A \rVert_F \le r \lVert A \rVert_2$. Which matrices give equality in the third inequality?
:::

::: exercise exr:mcp-diagonal-subdifferential {level=3}
Give a second proof of @thm:mcp-subdifferential. (a) Let $\lVert \cdot \rVert$ be a norm on $\mathbb{R}^d$ with the dual norm $\lVert \cdot \rVert_D$ of @def:cond-dual-norm. Show that $\partial \lVert x \rVert = \{ g : \lVert g \rVert_D \le 1 , \ \langle g, x \rangle = \lVert x \rVert \}$, and find the subdifferential of the 1-norm. (b) Let $\Sigma \in \mathbb{R}^{m \times n}$ be diagonal with $\Sigma_{ii} = \sigma_i > 0$ for $i \le r$ and all other entries 0. Show that the subgradients of $\lVert \cdot \rVert_*$ at $\Sigma$ are the matrices with the blocks $I_r$ and $W$ on the diagonal, zero blocks elsewhere, and $\lVert W \rVert_2 \le 1$. (c) Deduce the theorem from a full SVD $A = \tilde U \Sigma \tilde V^{\mathsf T}$.
:::

::: exercise exr:mcp-balanced {level=3}
Let $Z \in \mathbb{R}^{m \times n}$ and $k \ge \operatorname{rank} Z$. Prove that $\lVert Z \rVert_*$ is the least value of $\lVert U \rVert_F \lVert V \rVert_F$ over the factorizations $Z = U V^{\mathsf T}$ with $k$ columns. Then prove that each minimizer of @eq:mcp-variational is balanced: $U^{\mathsf T} U = V^{\mathsf T} V$. Consider the factors $U (I + t E)$ and $V (I + t E)^{-\mathsf T}$ for small $t$.
:::

::: exercise exr:mcp-svt-trace {level=3}
Give a second proof of @thm:mcp-svt that does not use @thm:mcp-subdifferential. Show with @eq:cond-trace-inequality that @eq:mcp-prox is at least $\sum_i \big( \frac12 (\sigma_i(A) - \sigma_i(Z))^2 + \lambda \sigma_i(Z) \big)$, minimize this over the numbers $\sigma_i(Z) \ge 0$, and check that $\mathcal{D}_\lambda(A)$ reaches the bound. Why is the minimizer unique?
:::

::: exercise exr:mcp-soft-impute-rate {level=3}
Let $Z^*$ minimize @eq:mcp-objective. Extend @thm:mcp-soft-impute: show that the iterates of soft-impute satisfy $f(Z_K) - f^* \le \lVert Z_0 - Z^* \rVert_F^2 / (2K)$ for $K \ge 1$. Use the inequality $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$ from the proof of the theorem at $Z = Z^*$.
:::

::: exercise exr:mcp-certificate {level=4 source=candes2009}
Let $M$ have rank $r$ and the compact SVD $U \Sigma V^{\mathsf T}$. Let $T$ be the set of matrices $U A^{\mathsf T} + B V^{\mathsf T}$, and let $P_{T^\perp}(H) = (I - U U^{\mathsf T}) H (I - V V^{\mathsf T})$ and $P_T = I - P_{T^\perp}$. Suppose that (a) the only $H \in T$ with $P_\Omega(H) = 0$ is $H = 0$, and (b) some $\Lambda$ with $P_\Omega(\Lambda) = \Lambda$ has $P_T(\Lambda) = U V^{\mathsf T}$ and $\lVert P_{T^\perp}(\Lambda) \rVert_2 < 1$. Prove that $M$ is the unique solution of @eq:mcp-nuclear-min.
:::

::: exercise exr:mcp-tangent-bound {level=4 source=recht2011}
Let $M \in \mathbb{R}^{n_1 \times n_2}$ and $T$ be as in @exr:mcp-certificate, with the column space $\mathcal{U}$ and the row space $\mathcal{V}$ of coherence at most $\mu_0$. Show that $\lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2 = \alpha + \beta - \alpha \beta$ with $\alpha = \lVert P_{\mathcal U} e_a \rVert^2$ and $\beta = \lVert P_{\mathcal V} e_b \rVert^2$, and conclude that it is at most $\mu_0 r (n_1 + n_2) / (n_1 n_2)$. For $\Omega$ of the Bernoulli model with probability $q$, show that $\mathbb{E} \, P_T P_\Omega P_T = q P_T$. Explain why the first bound matters for a proof that $q^{-1} P_T P_\Omega P_T$ is close to $P_T$.
:::

::: exercise exr:mcp-fractions {level=2 compute=true}
Complete the digits from 30, 50 and 70 percent of their entries, with the masks of seed 12 of @sec:mcp-opening. Use soft-impute along the path of @alg:mcp-soft-impute, and ALS with $k = 16$ and $\lambda = \lambda_3$ from the start of seed 1. Print the relative error @eq:mcp-test-error on the hidden entries for both methods and for the column means.
:::

::: exercise exr:mcp-phase {level=2 compute=true}
Repeat @fig:mcp-phase with the package `complete`, for the ranks 1 to 6 and the fractions 0.1 to 0.9, with the seeds of @sec:mcp-problem. Count a trial as a recovery when the relative error of the whole matrix is below $10^{-3}$. Then repeat with $60 \times 60$ matrices and compare the borders.
:::

::: exercise exr:mcp-rpca-border {level=2 compute=true}
Run `RPCA` on the matrices of @fig:mcp-rpca for the ranks 1 to 5 and the probabilities of a wrong entry from 0.05 to 0.3. Record the number of rounds, the relative error of $L$ and whether $S$ has the support of $S_0$.
:::

::: exercise exr:mcp-lean-rank {level=2 lean=true}
In Lean with Mathlib, prove that $\operatorname{rank}(X^{\mathsf T} X) = \operatorname{rank} X$ for a real matrix $X$. This is why the eigenvalues of $A^{\mathsf T} A$ in @alg:mcp-svt count the singular values that are not zero. Mathlib has the fact as `Matrix.rank_transpose_mul_self`.

```lean
import Mathlib

open Matrix

theorem mcp_rank_gram {m n : Type*} [Fintype m] [Fintype n] (X : Matrix m n ℝ) :
    (Xᵀ * X).rank = X.rank := by
  sorry
```
:::

::: lean exr:mcp-lean-rank
:::
