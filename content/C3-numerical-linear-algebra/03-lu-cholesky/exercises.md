---
title: Exercises
---

::: exercise exr:luc-two-by-two {level=1}
Let $A = \begin{pmatrix} 4 & 3 \\ 6 & 3 \end{pmatrix}$.

1. Find the LU factors of $A$ without pivoting.
2. Find $P$, $L$ and $U$ with $P A = L U$ by partial pivoting.
3. Solve $A x = b$ for $b = (7, 9)$ with the factors of part 2.
:::

::: exercise exr:luc-blocked-cost {level=1}
Let $n = k b$, and count the flops of right-looking blocked LU of @sec:luc-lu to leading order. Consider the step that starts with an active block of order $m$. The panel has $m$ rows and $b$ columns, the solve for $U_{12}$ has $m - b$ right sides, and the update is a product with inner dimension $b$.

1. Show that the panels cost about $\frac{1}{2} n^{2} b$ flops in all, and that the solves cost about the same.
2. Show that the updates cost $\frac{2}{3} n^{3} - n^{2} b$ flops up to terms of order $n b^{2}$.
3. Only the panels run in level 2. Show that the fraction of flops outside level 3 is about $3b/(4n)$, and evaluate it for $n = 1000$ and $b = 64$.
:::

::: exercise exr:luc-schur-three {level=1}
Let $A = \begin{pmatrix} 4 & 2 & 2 \\ 2 & 5 & 1 \\ 2 & 1 & 6 \end{pmatrix}$.

1. Compute the Schur complement of $a_{11}$ in $A$.
2. Compute the Schur complement of the leading block $A_{11}$ of order 2.
3. Check that the Schur complement of the entry $(1, 1)$ in part 1 equals the number of part 2, and compute $\det A$ in two ways with @prop:luc-schur-det.
:::

::: exercise exr:luc-blas-levels {level=1}
Count the flops and the numbers moved, read once and written once, for each operation. Name its level of the BLAS.

1. The inner product $x^{\mathsf T} y$ of two vectors of length $n$.
2. The update $A_{22} \leftarrow A_{22} - L_{21} U_{12}$ of blocked LU, with $A_{22}$ of size $n \times n$, $L_{21}$ of size $n \times b$ and $U_{12}$ of size $b \times n$.
3. Show that the ratio of part 2 is $n b/(n + b)$, and evaluate it for $n = 1000$ and $b = 64$.
:::

::: exercise exr:luc-small-pivot {level=2}
Let $A_\varepsilon = \begin{pmatrix} \varepsilon & 1 \\ 1 & 0 \end{pmatrix}$ with $0 < \varepsilon < 1$.

1. Find the LDLᵀ factorization of $A_\varepsilon$ with pivots of order 1 and no exchange. What is its growth as $\varepsilon \to 0$?
2. Which case of @def:luc-bunch-kaufman applies to $A_\varepsilon$ when $\varepsilon < \alpha$?
3. Run one step of Bunch-Kaufman pivoting on $\begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \\ 2 & 3 & 0 \end{pmatrix}$. Find the pivot, the Schur complement, and check $\det A$ with it.
:::

::: exercise exr:luc-schur-spd-converse {level=2}
Let $A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix}$ be symmetric with $A_{11}$ positive definite, and let $S$ be the Schur complement of $A_{11}$.

1. Write $A = M \operatorname{diag}(A_{11}, S) M^{\mathsf T}$ with a block unit lower triangular $M$.
2. Prove that $A$ is positive definite if and only if $S$ is.
3. Prove the same with "positive semidefinite" in place of "positive definite" for $S$ and $A$.
:::

::: exercise exr:luc-wilkinson-four {level=2}
Let $W_4$ be Wilkinson's matrix of order 4 from @thm:luc-wilkinson-matrix.

1. Run elimination with partial pivoting by hand and show that the growth factor is 8.
2. Run rook pivoting. In each scan take the first entry of largest absolute value, and move only to an entry that is strictly larger. Which entries are the first two pivots, and what is the growth factor?
3. Run complete pivoting with the same rule for ties, and compare the three growth factors.
:::

::: exercise exr:luc-alpha {level=2}
1. Show that $\alpha = (1 + \sqrt{17})/8$ is the positive root of $4\alpha^{2} - \alpha - 1 = 0$.
2. Show that for $0 < \alpha < 1$ this equation is equivalent to $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$.
3. Explain why this choice of $\alpha$ makes the bound of @thm:luc-bunch-kaufman-growth the smallest that the proof can give.
:::

::: exercise exr:luc-schur-inverse {level=2}
Let $A$ and $A_{11}$ be invertible, and let $S$ be the Schur complement of $A_{11}$ in $A$.

1. Show that $S$ is invertible.
2. Show that the block $(2, 2)$ of $A^{-1}$ is $S^{-1}$.
3. Write the other three blocks of $A^{-1}$ in terms of $A_{11}^{-1}$, $A_{12}$, $A_{21}$ and $S^{-1}$.
:::

::: exercise exr:luc-lean-lu {level=2 lean=true}
Check the factors of @exr:luc-two-by-two in Lean over $\mathbb{Q}$. The first statement is the factorization without pivoting, and the second is the factorization with the row exchange of partial pivoting.

```lean
import Mathlib

theorem lu_four_three :
    !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 3 / 2, 1] * !![(4 : ℚ), 3; 0, -3 / 2] := by
  sorry

theorem lu_four_three_pivot :
    !![(0 : ℚ), 1; 1, 0] * !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 2 / 3, 1] * !![(6 : ℚ), 3; 0, 1] := by
  sorry
```
:::

::: exercise exr:luc-refinement-steps {level=2}
Use @thm:luc-mixed-refinement with $c = \eta/(1 - \eta)$ and $\beta = \varphi/(1 - \eta) + \psi$.

1. Show that $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 - c^{k})/(1 - c)$.
2. Let $\eta = 0.05$, $\lVert e_0 \rVert = 10^{-3}$, $\varphi = 10^{-15}$ and $\psi = 10^{-16}$, all relative to $\lVert x \rVert$. Find the limit of the bound, and the smallest $k$ for which the bound is below $10^{-14}$.
3. In @fig:luc-refinement each step for $\kappa = 10^{6}$ gains a factor of about $2 \cdot 10^{-4}$, though $u_f \kappa_2(A) \approx 0.06$. Give a reason why the bound is pessimistic.
:::

::: exercise exr:luc-hager-sign {level=3}
Let $B = D C D$, where $D = \operatorname{diag}(d_1, \dots, d_n)$ with $d_i = \pm 1$ and $C$ has positive entries. Write $d = (d_1, \dots, d_n)$. Run @alg:luc-hager in exact arithmetic.

1. Show that at a vertex $x = e_j$ the method computes $\lvert z_l \rvert = \lVert B e_l \rVert_1$ for every $l$. Deduce that it stops at $e_j$ if and only if column $j$ has the largest 1-norm, and that otherwise it moves to such a column and stops there.
2. Suppose that the first vector $y = B x$, with $x = (1/n, \dots, 1/n)$, has the signs $\pm d$. Show that the method returns $\lVert B \rVert_1$ after at most two steps. Show that this holds when $D = I$.
3. Let $B = \begin{pmatrix} 3 & -1 \\ -1 & 3 \end{pmatrix}$. Show that the method stops at the first step with $\gamma = 2$, while $\lVert B \rVert_1 = 4$. Compute $\lVert B v \rVert_1 / \lVert v \rVert_1$ for Higham's extra vector $v = (1, -2)$.
:::

::: exercise exr:luc-blocked-order {level=3}
Consider the right-looking blocked LU of @sec:luc-lu with partial pivoting inside each panel, and the unblocked outer product form with partial pivoting. Assume floating point arithmetic without fused multiply-adds.

1. Show that when the panel of columns $k$ to $e - 1$ is factored, its columns hold the same numbers as in the unblocked form after step $k - 1$. Deduce that both forms choose the same pivots.
2. Show that every entry $(i, j)$ receives the same subtractions $- l_{it} u_{tj}$ in both forms, in the order $t = 1, 2, \dots$, and that each subtraction acts on the same numbers.
3. Conclude that both forms give the same factors bit for bit. What can change if the compiler fuses a product and a subtraction in one form but not in the other?
:::

::: exercise exr:luc-rook-search {level=3}
1. Let $B$ be the upper bidiagonal matrix of order 4 with $b_{ii} = 2i - 1$ and $b_{i, i + 1} = 2i$. Run the rook search of @def:luc-rook at the first step, counting the first scan of column 1 as one scan. Show that it needs 8 scans.
2. Prove that the search at a step with an active block of order $m$ needs at most $2m$ scans.
3. Deduce that rook pivoting needs at most about $\frac{2}{3} n^{3}$ comparisons for a matrix of order $n$. Give the order $n$ case of the matrix of part 1 that attains $2n$ scans at the first step.
:::

::: exercise exr:luc-complete-conjecture {level=4 source=higham2002}
For complete pivoting on real matrices it was conjectured that $\rho_n \le n$, and the conjecture stood for more than twenty years.

1. A Hadamard matrix $H$ of order $n$ has entries $\pm 1$ and $H^{\mathsf T} H = n I$. Show that the last pivot of elimination on $H$ is $\pm n$ for every choice of row and column exchanges with which elimination runs to the end, for example complete pivoting, so that $\rho_n \ge n$ for $H$. Check the cases $n = 2$ and $n = 4$.
2. Read Section 9.4 of [@higham2002] and the paper [@gould1991] cited there. Explain how a matrix of order 13 with $\rho_{13} > 13$ was found, and why a result found in floating point arithmetic needed a further check.
3. Compare the size of the known counterexamples with Wilkinson's bound $f(n)$ of @eq:luc-complete-bound for $n = 13$.
:::

::: exercise exr:luc-benoit {level=4 source=benoit1924}
The note of 1924 [@benoit1924] solves a system of linear equations with fewer equations than unknowns, as in the adjustment of a survey.

1. Let $A$ be $m \times n$ with $m < n$ and rank $m$. Show that the solution of $A x = b$ with the least 2-norm is $x = A^{\mathsf T} y$, where $A A^{\mathsf T} y = b$.
2. Show that $A A^{\mathsf T}$ is symmetric positive definite, and write the steps of Cholesky's method that solve $A A^{\mathsf T} y = b$.
3. Count the multiplications to leading order: forming $A A^{\mathsf T}$ with its symmetry, Cholesky's method on it, and elimination that ignores the symmetry. Which cost dominates when $m$ is much smaller than $n$, and which when $m = n$?
:::

::: exercise exr:luc-growth-compute {level=3 compute=true}
Write a program that runs LU with partial, rook and complete pivoting on random matrices with standard normal entries.

1. For $n = 10, 20, 50, 100, 200, 500$ and $1000$, compute the mean growth factor of each strategy over at least 10 matrices, fewer for the largest $n$.
2. Fit a line to $\log \rho_n$ against $\log n$ for each strategy, and compare the slopes with @fig:luc-growth-random and with the rates $n^{2/3}$ and $n^{1/2}$ of Trefethen and Schreiber.
3. Record the mean number of scans per step of rook pivoting, and compare its cost with that of partial pivoting.
:::

## Talk about it

- Partial pivoting has a worst case growth of $2^{n - 1}$, yet LAPACK uses it by default. Is a method with an exponential worst case and a small typical case acceptable? Discuss with @fig:luc-growth-wilkinson and @fig:luc-growth-random.
- A blocked algorithm does the same arithmetic as the unblocked one and runs many times faster. What does this say about counting flops as the measure of cost?
- A condition estimator can be wrong by a large factor, as @exr:luc-hager-sign shows. Should a library report an estimate that it cannot guarantee?
- Small project: extend the package `lu` with refinement in three precisions, with the factors in single precision, the working values in double precision and the residual in a double-double sum. Measure the limit of the error for $\kappa = 10^{6}$ and compare with @fig:luc-refinement.
