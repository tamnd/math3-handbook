---
title: Exercises
---

::: exercise exr:wmin-weyl-two {level=1}
Let $A, B \in H_2$ with $\lambda(A) = (3, 1)$ and $\lambda(B) = (2, -2)$. Write down the six inequalities of @thm:wmin-weyl, find the interval for each eigenvalue of $A + B$, and find diagonal matrices that reach both ends.
:::

::: exercise exr:wmin-three-corners {level=1}
Let $A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$, with the eigenvalues $2 + \sqrt{2}$, $2$ and $2 - \sqrt{2}$. Find the eigenvalues of its three principal $2 \times 2$ submatrices, and check @eq:wmin-interlacing for each.
:::

::: exercise exr:wmin-ky-fan-two {level=1}
Let $A = \begin{pmatrix} 3 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 1 \end{pmatrix}$. Find $\lambda_1(A) + \lambda_2(A)$ and a $3 \times 2$ matrix $U$ of eigenvectors that reaches it in @eq:wmin-ky-fan. Show that $U = (e_1, e_2)$ reaches it too, and explain why.
:::

::: exercise exr:wmin-delete-column {level=1}
Find the singular values of $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ and of the matrix $B$ that remains when the last column is deleted. Check part 3 of @thm:wmin-singular.
:::

::: exercise exr:wmin-trace-unitary {level=1 lean=true}
Let $A$ be a complex $n \times n$ matrix and $U$ a unitary $n \times n$ matrix. Prove that $\operatorname{tr}(U^*AU) = \operatorname{tr} A$. Then prove it in Lean with Mathlib. There `Matrix.unitaryGroup (Fin n) ℂ` is the group of the unitary matrices, and `star U` is the conjugate transpose of `U`.

```lean
theorem trace_conj_unitary {n : ℕ} (A U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) :
    (star U * A * U).trace = A.trace := by
  sorry
```
:::

::: exercise exr:wmin-weyl-equality-top {level=2}
Let $A, B \in H_n$. Prove that $\lambda_1(A + B) = \lambda_1(A) + \lambda_1(B)$ if and only if $A$ and $B$ have a common unit eigenvector for their largest eigenvalues. Give such a pair in $H_3$ that does not commute, and show that $H_2$ has no such pair.
:::

::: exercise exr:wmin-smallest-sum {level=2}
Prove that $\lambda_{n - k + 1}(A) + \dots + \lambda_n(A)$ is the minimum of $\operatorname{tr}(U^*AU)$ over the $n \times k$ matrices $U$ with $U^*U = I_k$, and that this sum is a concave function on $H_n$.
:::

::: exercise exr:wmin-lambda2-not-convex {level=2}
Show that $\lambda_1$ is a convex function on $H_3$. Then find matrices that show that $\lambda_2$ is neither convex nor concave on $H_3$.
:::

::: exercise exr:wmin-independent-set {level=2}
A graph on $n$ vertices has a set of $a$ vertices with no edge between them. Prove that its adjacency matrix has at least $a$ eigenvalues $\ge 0$ and at least $a$ eigenvalues $\le 0$, counted with multiplicity.
:::

::: exercise exr:wmin-singular-perturb {level=2}
Let $A$ and $B$ be complex $m \times n$ matrices. Prove that $|\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$ for each $i$.
:::

::: exercise exr:wmin-rank-r {level=2}
Let $A, B \in H_n$, and let $B$ have rank $r$. Prove that $\lambda_{i + r}(A) \le \lambda_i(A + B)$ for $1 \le i \le n - r$, and that $\lambda_{i + r}(A + B) \le \lambda_i(A)$.
:::

::: exercise exr:wmin-inertia-sum {level=2}
For $A \in H_n$ let $\pi(A)$ be the number of positive eigenvalues. Prove that $\pi(A + B) \le \pi(A) + \pi(B)$, and find $A, B \in H_2$ with $\pi(A + B) < \pi(A) + \pi(B)$.
:::

::: exercise exr:wmin-secular-data {level=3}
Find a real vector $v$ such that $\operatorname{diag}(3, 1, 0) + vv^*$ has the eigenvalues $4$, $2$ and $1/2$. Check the sum of the numbers $v_i^2$ against the traces.
:::

::: exercise exr:wmin-det-max {level=3}
Let $A$ be positive definite and $1 \le k \le n$. Prove that $\lambda_1(A) \cdots \lambda_k(A)$ is the maximum of $\det(U^*AU)$ over the $n \times k$ matrices $U$ with $U^*U = I_k$.
:::

::: exercise exr:wmin-ostrowski-tight {level=3}
Let $A = \operatorname{diag}(1, 0)$, $s_1 \ge s_2 > 0$, and $S = R\operatorname{diag}(s_1, s_2)$ with $R$ the rotation by the angle $\phi$. Show that $\sigma_i(S) = s_i$, find $\theta_1$ of @thm:wmin-ostrowski as a function of $\phi$, and show that it takes each value in $[s_2^2, s_1^2]$.
:::

::: exercise exr:wmin-converse-compression {level=4 source=fanpall1957}
Let $\lambda_1 \ge \dots \ge \lambda_n$ and $\mu_1 \ge \dots \ge \mu_m$ satisfy $\lambda_i \ge \mu_i \ge \lambda_{i + n - m}$ for $i = 1, \dots, m$. Prove that there is a real symmetric matrix with the eigenvalues $\lambda_i$ whose leading $m \times m$ corner has the eigenvalues $\mu_i$.

1. Put $\nu_i = \max(\mu_i, \lambda_{i + 1})$ for $i \le m$ and $\nu_i = \lambda_{i + 1}$ for $m < i \le n - 1$. Show that $\nu$ interlaces with $\lambda$ as in @thm:wmin-inverse-interlacing, and that $\nu_i \ge \mu_i \ge \nu_{i + n - 1 - m}$.
2. Two real symmetric matrices with the same eigenvalues are $W^{\mathsf T}CW$ and $C$ for an orthogonal $W$. Use this, @thm:wmin-inverse-interlacing and induction on $n - m$ to finish the proof.
:::

## Talk about it

- Explain to a friend, with the opening example, why the eigenvalues of $A$ and $B$ do not fix those of $A + B$, and what Weyl's inequalities give instead.
- For a compression the interlacing inequalities are the full answer, while for a sum the full answer is the longer list of Horn in Chapter 10. Discuss what makes the case of a compression easier.
- Small project: run `examples/A17/interlace` on random matrices of size $6$, and see how close the Weyl bounds come to the eigenvalues.
