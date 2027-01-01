---
title: Solutions
---

## Check yourself

::: answer chk:wmin-opening
1. For $\theta = \pi/4$ we have $\cos 2\theta = 0$, so the eigenvalues are $(3 + \sqrt{5})/2 \approx 2.618$ and $(3 - \sqrt{5})/2 \approx 0.382$. The value $\lambda_1(A + B) = 5/2$ needs $\sqrt{5 + 4\cos 2\theta} = 2$, so $\cos 2\theta = -1/4$. This angle exists, since $-1/4$ lies in $[-1, 1]$.
2. Write $B = 2uu^*$ for a unit vector $u = (u_1, u_2)$, and put $t = |u_2|^2$. Then $\operatorname{tr}(A + B) = 8$ and $\det(A + B) = (7 - 2t)(1 + 2t) - 4t(1 - t) = 7 + 8t$. So $\lambda_1(A + B) = 4 + \sqrt{9 - 8t}$. As $t$ runs over $[0, 1]$, this takes each value in $[5, 7]$.
3. By @lem:wmin-meet, $\dim(S \cap T) \ge 3 + 4 - 5 = 2$. The value $2$ occurs for $S = \operatorname{span}(e_1, e_2, e_3)$ and $T = \operatorname{span}(e_1, e_2, e_4, e_5)$.
:::

::: answer chk:wmin-ky-fan
1. $U = (e_1, e_2)$ gives $\operatorname{tr}(U^*AU) = 3 + 1 = 4$. $U = (e_1, e_3)$ gives $3 - 2 = 1$.
2. The sum of the $k$ largest diagonal entries is at most $\lambda_1(A) + \dots + \lambda_k(A)$. So $\lambda_1(A) \ge 4$ and $\lambda_1(A) + \lambda_2(A) \ge 4 + 1 = 5$.
3. For $k = 1$ the corollary reads $\lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$. This is the upper bound of @cor:man-weyl for the index $1$.
:::

::: answer chk:wmin-weyl
1. Put $c_i = \lambda_i(A + B)$. Part 1 gives $c_1 \le 5 + 2 = 7$, $c_2 \le 5 - 1 = 4$ and $c_2 \le 1 + 2 = 3$. Part 2 gives $c_1 \ge 5 - 1 = 4$, $c_1 \ge 1 + 2 = 3$ and $c_2 \ge 1 - 1 = 0$. So $c_1 \in [4, 7]$ and $c_2 \in [0, 3]$.
2. Part 1 with $i = k$ and $j = 2$ gives $\lambda_{k + 1}(A + B) \le \lambda_k(A) + \lambda_2(B)$, and $k + 1 \le n$. A positive semidefinite matrix of rank $1$ has the eigenvalue $0$ with multiplicity $n - 1$, so $\lambda_2(B) = 0$.
3. If $B - A$ is positive semidefinite, then its eigenvalues are $\ge 0$, so $\operatorname{tr}(B - A) \ge 0$. For $A = \operatorname{diag}(1, 0)$ and $B = \operatorname{diag}(0, 2)$ we have $\operatorname{tr} A = 1 < 2 = \operatorname{tr} B$. But $B - A = \operatorname{diag}(-1, 2)$ has a negative and a positive eigenvalue, so neither $A \preceq B$ nor $B \preceq A$.
:::

::: answer chk:wmin-interlacing
1. With $n = 5$ and $m = 3$, @eq:wmin-interlacing reads $\lambda_i \ge \mu_i \ge \lambda_{i + 2}$. So $\mu_1 \in [3, 5]$, $\mu_2 \in [2, 4]$ and $\mu_3 \in [1, 3]$.
2. No. @thm:wmin-interlacing gives $\mu_2 \le \lambda_2 = 1$, and $2 > 1$.
3. Write the matrix as $\begin{pmatrix} 1 & b \\ b & d \end{pmatrix}$. The trace gives $1 + d = 2$, so $d = 1$. The determinant gives $1 - b^2 = -3$, so $b = \pm 2$. Take $b = 2$. The matrix $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ has the eigenvalues $3$ and $-1$.
:::

::: answer chk:wmin-rank-one
1. $A + vv^* = \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$ has the trace $4$ and the determinant $2$, so its eigenvalues are $2 \pm \sqrt{2}$. The chain is $3.414 \ge 2 \ge 0.586 \ge 0$.
2. No. @eq:wmin-rank-one needs $\lambda_2(B) \ge \lambda_2(A) = 2$, and $1 < 2$. The traces also fail: $5 + 1 = 6$ would give $\lVert v \rVert^2 = 0$, but then the eigenvalues are $4$ and $2$.
3. For $n = 1$ the function is $\varphi(x) = 1 + |v_1|^2/(\alpha_1 - x)$. Its zero is $x = \alpha_1 + |v_1|^2$, the only entry of the $1 \times 1$ matrix $A + vv^*$.
:::

::: answer chk:wmin-wielandt
1. The formula reads
$$ \lambda_2(A) + \lambda_3(A) = \max_{S_1 \subset S_2} \; \min \{ x_1^*Ax_1 + x_2^*Ax_2 : x_1, x_2 \text{ orthonormal}, \ x_1 \in S_1, \ x_2 \in S_2 \} , $$
with $\dim S_1 = 2$ and $\dim S_2 = 3$. So $S_2 = \mathbb{C}^3$. For $A = \operatorname{diag}(3, 1, 0)$ the first part of the proof takes $S_1 = \operatorname{span}(e_1, e_2)$ and $S_2 = \mathbb{C}^3$. On this chain the minimum is $1 + 0 = 1$, at $x_1 = e_2$ and $x_2 = e_3$.
2. Let $L = S_1 = W_2$. The conditions are $\dim(S_1 \cap W_1) = \dim L = 1 \ge 1$, $\dim(S_2 \cap W_1) = 2 \ge 2$ and $\dim(S_2 \cap W_2) = 1 \ge 1$. The space $X$ has dimension $2$, so $X = \mathbb{C}^2$. It meets $S_1$ and $W_2$ in $L$, of dimension $1$, and $S_2$ and $W_1$ in dimension $2$.
3. The set is given by the equations $x_j^*x_l = \delta_{jl}$ and by the conditions $x_j \in S_j$. These are equations between continuous functions of $(x_1, \dots, x_k)$, so the set is closed. It is also bounded, since each $x_j$ is a unit vector. So the continuous function $\sum_j x_j^*Ax_j$ has a minimum on it.
:::

::: answer chk:wmin-congruence
1. $S^*AS = \begin{pmatrix} 2 & 2 \\ 2 & -1 \end{pmatrix}$, with the trace $1$ and the determinant $-6$. So its eigenvalues are $3$ and $-2$. Next, $S^*S = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ has the eigenvalues $(3 \pm \sqrt{5})/2$, so $\sigma_2(S)^2 \approx 0.382$ and $\sigma_1(S)^2 \approx 2.618$. The ratios are $\theta_1 = 3/2$ and $\theta_2 = (-2)/(-3) = 2/3$. Both lie in $[0.382, 2.618]$.
2. $A^*A = \operatorname{diag}(0, 4)$, so $\sigma_1(A) = 2$ and $\sigma_2(A) = 0$, and $A$ has rank $r = 1$. By @lem:wmin-jordan-wielandt, $J(A)$ has the eigenvalues $2$, $-2$, and $0$ with multiplicity $2 + 2 - 2 = 2$.
3. The matrix that remains is $B = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, with $BB^* = \operatorname{diag}(4, 1)$. So $\sigma(B) = (2, 1)$. With $r = 1$, part 3 reads $3 \ge 2 \ge 2$ for $i = 1$ and $2 \ge 1 \ge 1$ for $i = 2$.
:::

::: answer chk:wmin-cube
1. By @eq:wmin-signed-cube,
$$ A_2 = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} . $$
Each row has two entries $\pm 1$, so each diagonal entry of $A_2^2$ is $2$. Two different rows share either no position of a nonzero entry, or two positions. In the second case the products are $1$ and $-1$, for example $1 \cdot 1 + 1 \cdot (-1) = 0$ for the rows $1$ and $4$. So $A_2^2 = 2I$.
2. $Q_2$ is a cycle of length $4$. Any $3$ of its vertices form a path, and the middle vertex of the path has $2$ neighbors in the set, with $2 \ge \sqrt{2}$. For example, in the set $00$, $10$, $01$ the vertex $00$ has $2$ neighbors.
3. The proof bounds each $|x_g|$ by $|x_h|$. This holds for each $g$ only when $|x_h|$ is the largest entry. At another vertex the neighbors can carry larger entries, and the bound $d|x_h|$ can fail.
:::

## Exercises

::: solution exr:wmin-weyl-two
Put $c_i = \lambda_i(A + B)$. Part 1 of @thm:wmin-weyl gives $c_1 \le 3 + 2 = 5$, $c_2 \le 3 - 2 = 1$ and $c_2 \le 1 + 2 = 3$. Part 2 gives $c_1 \ge 3 - 2 = 1$, $c_1 \ge 1 + 2 = 3$ and $c_2 \ge 1 - 2 = -1$. So $c_1 \in [3, 5]$ and $c_2 \in [-1, 1]$. The sum $\operatorname{diag}(3, 1) + \operatorname{diag}(2, -2) = \operatorname{diag}(5, -1)$ reaches the upper end for $c_1$ and the lower end for $c_2$. The sum $\operatorname{diag}(3, 1) + \operatorname{diag}(-2, 2) = \operatorname{diag}(1, 3)$ has $c_1 = 3$ and $c_2 = 1$, the other two ends.
:::

::: solution exr:wmin-three-corners
The principal submatrices with the rows and columns $\{1, 2\}$ and $\{2, 3\}$ are both $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, with the eigenvalues $3$ and $1$. The one with $\{1, 3\}$ is $2I$, with the eigenvalues $2$ and $2$. With $\lambda(A) \approx (3.414, 2, 0.586)$, @eq:wmin-interlacing for $m = 2$ asks for $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \lambda_3$. For the first two submatrices this is $3.414 \ge 3 \ge 2 \ge 1 \ge 0.586$. For the third it is $3.414 \ge 2 \ge 2 \ge 2 \ge 0.586$, with two equalities.
:::

::: solution exr:wmin-ky-fan-two
The block $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ has the eigenvalues $4$ and $2$, with the eigenvectors $(1, 1)/\sqrt{2}$ and $(1, -1)/\sqrt{2}$, and the last entry gives the eigenvalue $1$. So $\lambda_1(A) + \lambda_2(A) = 6$, and by @thm:wmin-ky-fan the maximum is reached at
$$ U = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \\ 0 & 0 \end{pmatrix} . $$
For $U = (e_1, e_2)$ the matrix $U^*AU$ is the leading $2 \times 2$ corner, with the trace $3 + 3 = 6$. The reason: if $U^*U = I_k$ and $Q$ is a unitary $k \times k$ matrix, then $\operatorname{tr}((UQ)^*A(UQ)) = \operatorname{tr}(Q^*(U^*AU)Q) = \operatorname{tr}(U^*AU)$. So the trace depends only on the span of the columns of $U$. The two matrices have the same span $\operatorname{span}(e_1, e_2)$, and the second is the first times a unitary $2 \times 2$ matrix.
:::

::: solution exr:wmin-delete-column
$AA^* = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the eigenvalues $3$ and $1$. By @lem:wmin-jordan-wielandt, $\sigma_i(A^*) = \sigma_i(A)$, so $\sigma(A) = (\sqrt{3}, 1)$, and $\sigma_3(A) = 0$. The matrix $B$ is $I_2$, with $\sigma(B) = (1, 1)$. One column is deleted, so $r = 1$, and part 3 of @thm:wmin-singular asks for $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + 1}(A)$. This is $\sqrt{3} \ge 1 \ge 1$ for $i = 1$ and $1 \ge 1 \ge 0$ for $i = 2$.
:::

::: solution exr:wmin-trace-unitary
For matrices $X$ of size $n \times p$ and $Y$ of size $p \times n$, $\operatorname{tr}(XY) = \sum_{i, l} X_{il}Y_{li} = \operatorname{tr}(YX)$. With $X = U^*$ and $Y = AU$ this gives $\operatorname{tr}(U^*AU) = \operatorname{tr}(AUU^*) = \operatorname{tr} A$, since $UU^* = I$ for a unitary $U$. In Lean the same two steps prove it:

```lean
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.UnitaryGroup
import Mathlib.Basic.Complex.Basic

theorem trace_conj_unitary {n : ℕ} (A U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) :
    (star U * A * U).trace = A.trace := by
  rw [Matrix.trace_mul_cycle, (Matrix.mem_unitaryGroup_iff).mp hU, Matrix.one_mul]
```

The lemma `Matrix.trace_mul_cycle` turns the trace of $XYZ$ into the trace of $ZXY$, here $U U^* A$. The lemma `Matrix.mem_unitaryGroup_iff` says that $U U^* = 1$ for $U$ in the unitary group.
:::

::: solution exr:wmin-weyl-equality-top
Part 3 of @thm:wmin-weyl with $i = j = 1$ says that equality holds if and only if a unit vector $x$ satisfies $Ax = \lambda_1(A)x$, $Bx = \lambda_1(B)x$ and $(A + B)x = \lambda_1(A + B)x$. Such an $x$ is a common unit eigenvector for the largest eigenvalues. Conversely, let $x$ be such a common eigenvector. Then $(A + B)x = (\lambda_1(A) + \lambda_1(B))x$, so $\lambda_1(A + B) \ge \lambda_1(A) + \lambda_1(B)$, and part 1 gives the other inequality.

In $H_3$ take $A = (2) \oplus \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $B = (2) \oplus \operatorname{diag}(1, 0)$. Both have the largest eigenvalue $2$ with the eigenvector $e_1$. The sum $A + B = (4) \oplus \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ has $\lambda_1 = 4 = 2 + 2$, since the second block has the eigenvalues $(1 \pm \sqrt{5})/2$. The $2 \times 2$ blocks do not commute: their products in the two orders are $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. So $AB \ne BA$.

In $H_2$, let $x$ be a common unit eigenvector, and let $y$ be a unit vector orthogonal to $x$. For a Hermitian $A$ with $Ax = ax$ we have $x^*Ay = (Ax)^*y = a x^*y = 0$, so $Ay$ is a multiple of $y$. So $y$ is an eigenvector of $A$ and of $B$. In the basis $x, y$ both matrices are diagonal, and so they commute.
:::

::: solution exr:wmin-smallest-sum
The eigenvalues of $-A$ are $\lambda_i(-A) = -\lambda_{n - i + 1}(A)$. @thm:wmin-ky-fan for $-A$ gives
$$ -\big(\lambda_{n - k + 1}(A) + \dots + \lambda_n(A)\big) = \max_U \operatorname{tr}(U^*(-A)U) = -\min_U \operatorname{tr}(U^*AU) , $$
over the $U$ with $U^*U = I_k$. This is the first claim. Call the sum $s(A)$. For each $U$ the map $A \mapsto \operatorname{tr}(U^*AU)$ is linear. So for $0 \le t \le 1$,
$$ \operatorname{tr}\big(U^*(tA + (1 - t)B)U\big) = t \operatorname{tr}(U^*AU) + (1 - t)\operatorname{tr}(U^*BU) \ge t s(A) + (1 - t)s(B) . $$
The minimum over $U$ of the left side is $s(tA + (1 - t)B)$, so $s$ is concave.
:::

::: solution exr:wmin-lambda2-not-convex
For $0 \le t \le 1$, @cor:wmin-fan-sum with $k = 1$ gives $\lambda_1(tA + (1 - t)B) \le \lambda_1(tA) + \lambda_1((1 - t)B) = t\lambda_1(A) + (1 - t)\lambda_1(B)$. Here $\lambda_1(cA) = c\lambda_1(A)$ for $c \ge 0$. So $\lambda_1$ is convex.

Take $A = \operatorname{diag}(1, 0, 0)$ and $B = \operatorname{diag}(0, 1, 0)$. Then $\lambda_2(A) = \lambda_2(B) = 0$, and the midpoint $\operatorname{diag}(1/2, 1/2, 0)$ has $\lambda_2 = 1/2 > 0$. So $\lambda_2$ is not convex. Take $A = \operatorname{diag}(1, 1, 0)$ and $B = \operatorname{diag}(0, 1, 1)$. Then $\lambda_2(A) = \lambda_2(B) = 1$, and the midpoint $\operatorname{diag}(1/2, 1, 1/2)$ has $\lambda_2 = 1/2 < 1$. So $\lambda_2$ is not concave.
:::

::: solution exr:wmin-independent-set
The adjacency matrix $M$ is real and symmetric, so it lies in $H_n$. The rows and columns of the independent set give a principal $a \times a$ submatrix that is zero. It is the compression $V^*MV$ for the matrix $V$ of the standard basis vectors of the set. @thm:wmin-interlacing with $m = a$ gives $\lambda_i(M) \ge 0 \ge \lambda_{i + n - a}(M)$ for $i = 1, \dots, a$. So $\lambda_1(M), \dots, \lambda_a(M)$ are $\ge 0$, and $\lambda_{n - a + 1}(M), \dots, \lambda_n(M)$ are $\le 0$.
:::

::: solution exr:wmin-singular-perturb
Write $A = B + (A - B)$. Part 1 of @thm:wmin-singular with $j = 1$ gives $\sigma_i(A) \le \sigma_i(B) + \sigma_1(A - B)$. By @eq:wmin-sigma-bounds, $\sigma_1(A - B) = \lVert A - B \rVert$. So $\sigma_i(A) - \sigma_i(B) \le \lVert A - B \rVert$. The same step with $A$ and $B$ exchanged gives $\sigma_i(B) - \sigma_i(A) \le \lVert B - A \rVert = \lVert A - B \rVert$.
:::

::: solution exr:wmin-rank-r
A Hermitian matrix of rank $r$ has exactly $r$ eigenvalues different from $0$. So $-B$ has at most $r$ positive eigenvalues, and $\lambda_{r + 1}(-B) \le 0$. In the same way $\lambda_{r + 1}(B) \le 0$. Let $1 \le i \le n - r$. Write $A = (A + B) + (-B)$. Part 1 of @thm:wmin-weyl with the indices $i$ and $j = r + 1$, where $i + j - 1 = i + r \le n$, gives
$$ \lambda_{i + r}(A) \le \lambda_i(A + B) + \lambda_{r + 1}(-B) \le \lambda_i(A + B) . $$
Part 1 for $A + B$ with the same indices gives $\lambda_{i + r}(A + B) \le \lambda_i(A) + \lambda_{r + 1}(B) \le \lambda_i(A)$.
:::

::: solution exr:wmin-inertia-sum
Put $p = \pi(A)$ and $q = \pi(B)$. If $p + q \ge n$, there is nothing to prove. Otherwise part 1 of @thm:wmin-weyl with $i = p + 1$ and $j = q + 1$, where $i + j - 1 = p + q + 1 \le n$, gives
$$ \lambda_{p + q + 1}(A + B) \le \lambda_{p + 1}(A) + \lambda_{q + 1}(B) \le 0 . $$
So at most $p + q$ eigenvalues of $A + B$ are positive. For $A = \operatorname{diag}(1, -1)$ and $B = \operatorname{diag}(-1, 1)$ we have $\pi(A) = \pi(B) = 1$, and $A + B = 0$ has $\pi(A + B) = 0 < 2$.
:::

::: solution exr:wmin-secular-data
The lists interlace: $4 \ge 3 \ge 2 \ge 1 \ge 1/2 \ge 0$. With $f(x) = (x - 4)(x - 2)(x - 1/2)$ and $g(x) = (x - 3)(x - 1)x$, @eq:wmin-rank-one-weights gives $v_i^2 = -f(\alpha_i)/g'(\alpha_i)$:
$$ \begin{aligned} v_1^2 &= -\frac{(-1)(1)(5/2)}{(2)(3)} = \frac{5}{12} , \qquad v_2^2 = -\frac{(-3)(-1)(1/2)}{(-2)(1)} = \frac{3}{4} , \\ v_3^2 &= -\frac{(-4)(-2)(-1/2)}{(-3)(-1)} = \frac{4}{3} . \end{aligned} $$
So $v = (\sqrt{5/12}, \sqrt{3}/2, 2/\sqrt{3})$ is one answer, and each change of the signs of its entries gives another. The sum is $5/12 + 9/12 + 16/12 = 5/2$. The traces give the same: $(4 + 2 + 1/2) - (3 + 1 + 0) = 5/2$.
:::

::: solution exr:wmin-det-max
Let $U^*U = I_k$ and $B = U^*AU$. For $y \ne 0$ we have $Uy \ne 0$ and $y^*By = (Uy)^*A(Uy) > 0$, so $B$ is positive definite. By @thm:wmin-interlacing, its eigenvalues $\gamma_1 \ge \dots \ge \gamma_k$ satisfy $0 < \gamma_i \le \lambda_i(A)$. So
$$ \det(U^*AU) = \gamma_1 \cdots \gamma_k \le \lambda_1(A) \cdots \lambda_k(A) , $$
as a product of positive numbers that each grow. For $U = (u_1, \dots, u_k)$, the first $k$ vectors of an eigenbasis, $U^*AU = \operatorname{diag}(\lambda_1(A), \dots, \lambda_k(A))$, and equality holds.
:::

::: solution exr:wmin-ostrowski-tight
Put $D = \operatorname{diag}(s_1, s_2)$. Then $S^*S = DR^{\mathsf T}RD = D^2$, so $\sigma_1(S) = s_1$ and $\sigma_2(S) = s_2$. Next, $A = e_1e_1^{\mathsf T}$, so $S^*AS = ww^{\mathsf T}$ with
$$ w = DR^{\mathsf T}e_1 = (s_1 \cos\phi, \ -s_2 \sin\phi) . $$
This matrix has the eigenvalues $\lVert w \rVert^2$ and $0$. With $\lambda_1(A) = 1$,
$$ \theta_1 = \lambda_1(S^*AS) = s_1^2 \cos^2\phi + s_2^2 \sin^2\phi . $$
It is a continuous function of $\phi$, with the value $s_1^2$ at $\phi = 0$ and $s_2^2$ at $\phi = \pi/2$. By the intermediate value theorem it takes each value in $[s_2^2, s_1^2]$. So each number that @thm:wmin-ostrowski allows for $\theta_1$ occurs, the two ends included.
:::

::: solution exr:wmin-converse-compression
Step 1. For $i \le m$, $\nu_i \ge \lambda_{i + 1}$ by the definition, and $\nu_i \le \lambda_i$ since $\mu_i \le \lambda_i$ and $\lambda_{i + 1} \le \lambda_i$. For $m < i \le n - 1$, $\nu_i = \lambda_{i + 1}$. So $\lambda_i \ge \nu_i \ge \lambda_{i + 1}$ for each $i$, which is the chain of @thm:wmin-inverse-interlacing. Next, $\nu_i \ge \mu_i$ for $i \le m$ by the definition. Let $l = i + n - 1 - m$. If $l > m$, then $\nu_l = \lambda_{i + n - m} \le \mu_i$. If $l \le m$, then $\nu_l = \max(\mu_l, \lambda_{i + n - m})$, and both numbers are at most $\mu_i$, since $l \ge i$. So $\nu_l \le \mu_i$.

Step 2. We use induction on $n - m$. For $n = m$ the hypothesis forces $\mu = \lambda$, and $\operatorname{diag}(\lambda_1, \dots, \lambda_n)$ is a solution. Let $n > m$. By step 1, the list $\nu$ of length $n - 1$ and the list $\mu$ satisfy the hypothesis with $n - 1$ in place of $n$. By induction there is a real symmetric $(n - 1) \times (n - 1)$ matrix $C$ with the eigenvalues $\nu_i$ whose leading $m \times m$ corner has the eigenvalues $\mu_i$. By @thm:wmin-inverse-interlacing there is a real symmetric $n \times n$ matrix $A_1$ with the eigenvalues $\lambda_i$ whose leading $(n - 1) \times (n - 1)$ corner $C_1$ has the eigenvalues $\nu_i$.

The matrices $C$ and $C_1$ are real symmetric with the same eigenvalues. By the spectral theorem $C = Q\Lambda Q^{\mathsf T}$ and $C_1 = Q_1 \Lambda Q_1^{\mathsf T}$ with orthogonal $Q$, $Q_1$ and $\Lambda = \operatorname{diag}(\nu_1, \dots, \nu_{n - 1})$. So $W = Q_1Q^{\mathsf T}$ is orthogonal, and $W^{\mathsf T}C_1W = C$. Put $\widetilde{W} = W \oplus (1)$ and $A = \widetilde{W}^{\mathsf T}A_1\widetilde{W}$. It is real symmetric and has the eigenvalues of $A_1$, the $\lambda_i$. Its leading $(n - 1) \times (n - 1)$ corner is $W^{\mathsf T}C_1W = C$. So the leading $m \times m$ corner of $A$ is that of $C$, with the eigenvalues $\mu_i$.
:::
