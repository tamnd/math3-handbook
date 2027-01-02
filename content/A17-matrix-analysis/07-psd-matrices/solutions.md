---
title: Solutions
---

## Check yourself

::: answer chk:psdm-opening
1. $(A/\sqrt 2)^2 = A^2/2 = 2A/2 = A$. The matrix $A/\sqrt 2$ is positive semidefinite, since $x^*Ax = \lvert x_1 + x_2 \rvert^2$. The positive square root is unique by @thm:spec-square-root, so $A^{1/2} = A/\sqrt 2$.
2. Here $d = 9$ and $t = 10$, so $t + 2\sqrt d = 16$ and the root is $(Y + 3I)/4 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Its square is $\begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$.
3. The diagonal entry $a_{22}$ is $0$, but $a_{23} = 1$. Part 3 of @lem:psdm-basics would give $\lvert a_{23} \rvert^2 \le a_{22}a_{33} = 0$, which is false.
:::

::: answer chk:psdm-blocks
1. The corner $1$ is positive, so the matrix is positive semidefinite if and only if $4 \ge t^2/1$, that is, $\lvert t \rvert \le 2$.
2. The corners are $a = 1$ and $c = 1$, and the block is $b = 1$. So $K = a^{-1/2}bc^{-1/2} = 1$, and $\lvert K \rvert \le 1$. Since $a$ and $c$ are positive, this is the only choice.
3. The matrix $L$ has determinant $1$, so $\det M = \det(4) \det S = 4 \cdot (8 - 4) = 16$. The product of the pivots is $4 \cdot 4 \cdot 1 = 16$ too.
:::

::: answer chk:psdm-order
1. Apply part 2 to the pair $I \preceq B$. The matrix $I$ is positive definite, so $B \succ 0$ and $B^{-1} \preceq I^{-1} = I$.
2. Part 2 needs $A \succ 0$. The matrix $A$ of @eq:psdm-pair has determinant $0$, so it is not invertible.
3. The exponent $u = (1/2 + 1)/2 = 3/4$.
:::

::: answer chk:psdm-schur-product
1. $A \circ A = \begin{pmatrix} 4 & 1 \\ 1 & 1 \end{pmatrix}$. Its entry $4$ and its determinant $3$ are positive, so it is positive definite. This agrees with part 2 of @thm:psdm-schur-product, since $A \succ 0$ and the diagonal of $A$ is positive.
2. Take $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, which is positive semidefinite because $x^*Ax = \lvert x_1 - x_2 \rvert^2$. The exponential series has the coefficients $1/k! \ge 0$ and $\rho = \infty$. So $[e^{a_{ij}}]$, which is the given matrix, is positive semidefinite.
3. Part 2 needs the first factor to be positive definite, and $J$ is singular. With the factors in the other order it applies: $I \succ 0$, and $J$ has a positive diagonal. So part 2 gives a sufficient condition, and the order of the factors matters for the test, not for the product.
:::

::: answer chk:psdm-determinants
1. With $p = 1$ the corners are $A = (2)$ and $C = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, with $\det C = 3$. The eigenvalues of $M$ are $4$, $1$ and $1$, so $\det M = 4 \le 2 \cdot 3 = 6$.
2. Let $Ax = 0$ with $x \neq 0$. By @cor:psdm-block-cs also $B^*x = 0$. So $M$ maps the vector $(x, 0) \neq 0$ to $(Ax, B^*x) = 0$, and $M$ is singular.
3. $A + B = 5I$ has $\det(A + B)^{1/2} = 5$. Also $(\det A)^{1/2} + (\det B)^{1/2} = 2 + 2 = 4 \le 5$.
:::

::: answer chk:psdm-kernels
1. The differences $x_k - x_{k - 1}$ are all $1$. So $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 2 \\ 1 & 2 & 3 \end{pmatrix} = f_1f_1^{\mathsf T} + f_2f_2^{\mathsf T} + f_3f_3^{\mathsf T}$ with $f_1 = (1, 1, 1)$, $f_2 = (0, 1, 1)$ and $f_3 = (0, 0, 1)$.
2. The vectors with the sum $0$ are $x = (a, -a)$. For them $x^*Dx = -\bar aa - \bar aa = -2\lvert a \rvert^2 \le 0$. The points $0$ and $1$ on the line have the squared distance $1$.
3. The points $0$, $1$ and $2$ have the squared distances $1$, $4$ and $1$. By @cor:psdm-distances the matrix is conditionally negative definite.
:::

::: answer chk:psdm-means
1. The matrices commute, so part 6 of @thm:psdm-geometric-mean gives $A \mathbin{\#} B = \operatorname{diag}(\sqrt 9, \sqrt 4) = \operatorname{diag}(3, 2)$.
2. $1 : 1 = (1 + 1)^{-1} = \tfrac12$. Two resistors of $1$ ohm in parallel have the resistance $\tfrac12$ ohm, since the current splits into two equal parts.
3. For $B = A$ the middle matrix is $A^{-1/2}AA^{-1/2} = I$, and $I^{1/2} = I$. So $A \mathbin{\#} A = A^{1/2}IA^{1/2} = A$.
:::

::: answer chk:psdm-maps
1. The blocks are $E_{ij}$, so $C_\Psi = [E_{ij}] = ee^*$ with $e = (1, 0, 0, 1)$, as in the proof of @thm:psdm-choi. This is the matrix with the entries $1$ in the four corners and $0$ elsewhere. Its rank is $1$.
2. $\operatorname{tr} X = \sum_{i = 1}^n e_i^*Xe_i$, so $V_i = e_i \in M_{n, 1}$ for $i = 1, \dots, n$. We need $n$ matrices. Fewer do not suffice. The Choi matrix of the trace is $I_n$. A sum of $r$ terms $V_l^*XV_l$ has a Choi matrix of rank at most $r$, by the computation in the proof of @thm:psdm-choi.
3. The matrix exchanges the second and the third coordinate. So it maps $(0, 1, -1, 0)$ to $(0, -1, 1, 0)$, which is $-1$ times the vector.
:::

## Exercises

::: solution exr:psdm-inertia
Here $B = (2 \;\; 0)$ and $C = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$. So
$$ S = C - B^*A^{-1}B = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} - \begin{pmatrix} 4 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} -3 & 1 \\ 1 & 2 \end{pmatrix} . $$
Then $\det S = -7$ and $\det M = \det A \det S = -7$. The determinant of $S$ is negative, so $S$ has one positive and one negative eigenvalue. The corner $A$ has one positive eigenvalue. By Sylvester's law of inertia, as after @eq:psdm-factor, $M$ has $2$ positive eigenvalues and $1$ negative eigenvalue.
:::

::: solution exr:psdm-four-pairs
1. $B - A = I \succeq 0$, so $A \preceq B$. The squares are $\operatorname{diag}(1, 4)$ and $\operatorname{diag}(4, 9)$, with the difference $\operatorname{diag}(3, 5) \succeq 0$. So $A^2 \preceq B^2$.
2. $B - A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ has the determinant $-1$, so it is not positive semidefinite. The matrix $A - B$ has the diagonal entry $-1$. So neither $A \preceq B$ nor $B \preceq A$ holds.
3. $B - A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} \succeq 0$, so $A \preceq B$. Also $A^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ and $B^2 - A^2 = \begin{pmatrix} 4 & -4 \\ -4 & 4 \end{pmatrix} \succeq 0$. So $A^2 \preceq B^2$.
4. $B - A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} \succeq 0$, so $A \preceq B$. Also $A^2 = 2A$ and $B^2 - A^2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix} \succeq 0$. So $A^2 \preceq B^2$.

In the cases 1, 3 and 4 the matrices $A$ and $B$ commute, and @exr:psdm-commuting-squares explains why the squares keep the order.
:::

::: solution exr:psdm-product-numbers
$A \circ B = \begin{pmatrix} 2 & -1 \\ -1 & 4 \end{pmatrix}$, with $\det(A \circ B) = 7$. Hadamard's inequality says $7 \le 2 \cdot 4 = 8$. Here $\det A = 3$, $b_{11}b_{22} = 2$ and $\det B = 1$. Oppenheim's inequality says $7 \ge 3 \cdot 2 = 6$, and @cor:psdm-oppenheim-det says $7 \ge 3 \cdot 1 = 3$.
:::

::: solution exr:psdm-parallel-numbers
All matrices are diagonal, so we compute entry by entry. $A : B = \operatorname{diag}\bigl(\tfrac{2 \cdot 2}{4}, \tfrac{3 \cdot 6}{9}\bigr) = \operatorname{diag}(1, 2)$. By part 6 of @thm:psdm-geometric-mean, $A \mathbin{\#} B = \operatorname{diag}(2, \sqrt{18}) = \operatorname{diag}(2, 3\sqrt 2)$. Also $(A + B)/2 = \operatorname{diag}(2, \tfrac92)$.

So $2(A : B) = \operatorname{diag}(2, 4)$, and @eq:psdm-means says $4 \le 3\sqrt 2 \le \tfrac92$ in the second entry. This holds, since $16 \le 18 \le \tfrac{81}{4}$. In the first entry all three means are $2$, because the two numbers are equal, and each mean of $a$ and $a$ is $a$.
:::

::: solution exr:psdm-commuting-squares
The matrices $A$ and $B$ are Hermitian and commute. By @thm:spec-commuting they have a common orthonormal basis of eigenvectors $u_1, \dots, u_n$. Write $Au_i = a_iu_i$ and $Bu_i = b_iu_i$. Then $0 \le a_i = u_i^*Au_i \le u_i^*Bu_i = b_i$. The function $t \mapsto t^r$ is increasing on $[0, \infty)$, so $a_i^r \le b_i^r$. By @eq:psdm-power,
$$ B^r - A^r = \sum_{i = 1}^n (b_i^r - a_i^r)u_iu_i^* \succeq 0 . $$
For the pair @eq:psdm-pair we have $0 \preceq A \preceq B$, but $A^2 \preceq B^2$ fails. If the matrices commuted, the case $r = 2$ would give $A^2 \preceq B^2$. So they do not commute.
:::

::: solution exr:psdm-log-det
Put $C = B^{-1/2}AB^{-1/2}$. It is positive definite, so its eigenvalues $\mu_i$ are positive, and $\prod_i \mu_i = \det C = \det A/\det B$. Now
$$ tA + (1 - t)B = B^{1/2}\bigl(tC + (1 - t)I\bigr)B^{1/2} , $$
and the eigenvalues of $tC + (1 - t)I$ are $t\mu_i + (1 - t)$. So $\det(tA + (1 - t)B) = \det B \prod_i (t\mu_i + 1 - t)$. The logarithm is concave, so $\log(t\mu_i + (1 - t) \cdot 1) \ge t\log\mu_i + (1 - t)\log 1 = t\log\mu_i$. Add these inequalities:
$$ \log\det\bigl(tA + (1 - t)B\bigr) \ge \log\det B + t(\log\det A - \log\det B) = t\log\det A + (1 - t)\log\det B . $$

Second proof. Apply @thm:psdm-minkowski to $tA$ and $(1 - t)B$. Since $\det(tA)^{1/n} = t(\det A)^{1/n}$, we get
$$ \det\bigl(tA + (1 - t)B\bigr)^{1/n} \ge t(\det A)^{1/n} + (1 - t)(\det B)^{1/n} . $$
The logarithm is increasing and concave, so the logarithm of the right side is at least $t\log(\det A)^{1/n} + (1 - t)\log(\det B)^{1/n}$. Multiply by $n$.
:::

::: solution exr:psdm-block-inverse
1. The corner $A$ is positive definite by @lem:psdm-basics, and $S \succ 0$ by part 1 of @thm:psdm-block. So $A \oplus S$ is invertible, and @eq:psdm-factor gives $M^{-1} = L^{-1}(A^{-1} \oplus S^{-1})(L^{-1})^*$. Multiplication shows
$$ L^{-1} = \begin{pmatrix} I & -A^{-1}B \\ 0 & I \end{pmatrix} , \qquad (L^{-1})^* = \begin{pmatrix} I & 0 \\ -B^*A^{-1} & I \end{pmatrix} . $$
The second block row of $L^{-1}$ is $(0 \;\; I)$, and the second block column of $(L^{-1})^*$ has the blocks $0$ and $I$. So the lower right block of $M^{-1}$ is $S^{-1}$.
2. $S = C - B^*A^{-1}B \preceq C$, and $S \succ 0$. Part 2 of @prop:psdm-order-rules gives $C^{-1} \preceq S^{-1}$.
3. Here $S = \begin{pmatrix} 4 & 2 \\ 2 & 2 \end{pmatrix}$, so $S^{-1} = \begin{pmatrix} 1/2 & -1/2 \\ -1/2 & 1 \end{pmatrix}$. Multiplication by $M$ confirms
$$ M^{-1} = \begin{pmatrix} 7/8 & -1/2 & 3/4 \\ -1/2 & 1/2 & -1/2 \\ 3/4 & -1/2 & 1 \end{pmatrix} , $$
and its lower right block is $S^{-1}$.
:::

::: solution exr:psdm-hilbert-four
Take $x_i = y_i = i - \tfrac12$ for $i = 1, 2, 3, 4$. The numbers $x_j - x_i = j - i$ with $i < j$ are $1, 2, 3, 1, 2, 1$, with the product $12$. The numerator of @eq:psdm-cauchy-det is $12^2 = 144$. The denominator is the product of all $i + j - 1$. The four rows give $1 \cdot 2 \cdot 3 \cdot 4 = 24$, $2 \cdot 3 \cdot 4 \cdot 5 = 120$, $3 \cdot 4 \cdot 5 \cdot 6 = 360$ and $4 \cdot 5 \cdot 6 \cdot 7 = 840$. Their product is $870912000$, and $144/870912000 = 1/6048000$.
:::

::: solution exr:psdm-cp-rules
1. Let $[X_{ij}] \in M_{kn}$ be positive semidefinite. Then $[(\Psi + \Phi)(X_{ij})] = [\Psi(X_{ij})] + [\Phi(X_{ij})]$ is a sum of two positive semidefinite matrices. For the composition put $Y = [\Psi(X_{ij})] \succeq 0$. Then $[\Phi(\Psi(X_{ij}))] = [\Phi(Y_{ij})] \succeq 0$, since $\Phi$ is $k$-positive.
2. $\Psi_C(E_{ij}) = c_{ij}E_{ij}$. So the block $(i, j)$ of the Choi matrix has the single entry $c_{ij}$ in the place $(i, j)$. In $M_{n^2}$ this is the row $(i - 1)n + i$ and the column $(j - 1)n + j$. So the Choi matrix holds $C$ in the rows and the columns $(i - 1)n + i$, and zeros elsewhere. After a permutation of the coordinates it is $C \oplus 0$, so it is positive semidefinite if and only if $C$ is. Now if $C \succeq 0$, @thm:psdm-choi shows that $\Psi_C$ is completely positive, and then it is positive. If $\Psi_C$ is positive, then $\Psi_C(J) = C \circ J = C$ is positive semidefinite, since $J \succeq 0$.

For $C = \sum_l w_lw_l^*$, @eq:psdm-rank-one-product gives $\Psi_C(X) = \sum_l D_{w_l}XD_{w_l}^*$. This is the form of part 4 of @thm:psdm-choi with the diagonal matrices $V_l = D_{w_l}^*$.
:::

::: solution exr:psdm-commuting-blocks
1. The matrix $B$ commutes with $B^*$, so it is normal. The set $\{A, B, C\}$ is a set of commuting normal matrices. By @thm:spec-commuting there is a unitary $U$ with $U^*AU = \operatorname{diag}(a_i)$, $U^*BU = \operatorname{diag}(b_i)$ and $U^*CU = \operatorname{diag}(c_i)$, where $a_i$ and $c_i$ are real. Then $U^*B^*U = \operatorname{diag}(\bar b_i)$. The congruence with $U \oplus U$ turns the block matrix into the one with the blocks $\operatorname{diag}(a_i)$, $\operatorname{diag}(b_i)$, $\operatorname{diag}(\bar b_i)$ and $\operatorname{diag}(c_i)$. Each of the four is a diagonal matrix. Reorder the coordinates as $1, n + 1, 2, n + 2, \dots$. We get the direct sum of the $2 \times 2$ matrices $M_i = \begin{pmatrix} a_i & b_i \\ \bar b_i & c_i \end{pmatrix}$. A direct sum is positive semidefinite if and only if each summand is.

   If $a_i > 0$, part 1 of @thm:psdm-block says $M_i \succeq 0$ if and only if $c_i \ge \lvert b_i \rvert^2/a_i$. If $a_i = 0$, part 3 of @lem:psdm-basics says $M_i \succeq 0$ if and only if $b_i = 0$ and $c_i \ge 0$. In both cases $M_i \succeq 0$ if and only if $a_i \ge 0$, $c_i \ge 0$ and $a_ic_i - \lvert b_i \rvert^2 \ge 0$. On the other side, $A \succeq 0$ means $a_i \ge 0$ for all $i$, and $C \succeq 0$ means $c_i \ge 0$. Also $AC - B^*B = U\operatorname{diag}(a_ic_i - \lvert b_i \rvert^2)U^*$. So the two sets of conditions agree.

2. $AC = \operatorname{diag}(4, 4)$ and $B^*B = B^2 = 4I$, so $AC - B^*B = 0$. The block matrix is
$$ \begin{pmatrix} 1 & 0 & 0 & 2 \\ 0 & 4 & 2 & 0 \\ 0 & 2 & 4 & 0 \\ 2 & 0 & 0 & 1 \end{pmatrix} , $$
and $x = (1, 0, 0, -1)$ gives $x^*Mx = 1 - 4 + 1 = -2$. The hypothesis of commuting fails: $AB = \begin{pmatrix} 0 & 2 \\ 8 & 0 \end{pmatrix}$ and $BA = \begin{pmatrix} 0 & 8 \\ 2 & 0 \end{pmatrix}$.
:::

::: solution exr:psdm-square-roots
Put $D = \operatorname{diag}(1, 4)$. A solution $X$ commutes with $X^2 = D$, since $XX^2 = X^2X$. The entry $(1, 2)$ of $XD = DX$ gives $4x_{12} = x_{12}$, so $x_{12} = 0$, and the entry $(2, 1)$ gives $x_{21} = 0$. So $X = \operatorname{diag}(x_1, x_2)$ with $x_1^2 = 1$ and $x_2^2 = 4$. The solutions are the four matrices $\operatorname{diag}(\pm 1, \pm 2)$. All of them are Hermitian, and only $\operatorname{diag}(1, 2)$ is positive semidefinite. This agrees with the uniqueness of the positive square root in @thm:spec-square-root.

For $X^2 = I$, let $u$ be a unit vector and $X = I - 2uu^*$. Then $X$ is Hermitian and $X^2 = I - 4uu^* + 4u(u^*u)u^* = I$. For $u = (\cos\theta, \sin\theta)$ with $0 \le \theta < \pi$, the eigenspace of $X$ for the eigenvalue $-1$ is the line through $u$. Different angles give different lines, so they give infinitely many solutions.
:::

::: solution exr:psdm-lean-schur
Mathlib has the whole statement as `Matrix.PosSemidef.hadamard`. The proof here does not use it. It starts from `Matrix.PosSemidef.kronecker`, which says that the Kronecker product of two positive semidefinite matrices is positive semidefinite. Mathlib also has `Matrix.PosSemidef.submatrix`, which keeps positivity for the submatrix along any map of the indices. The map $i \mapsto (i, i)$ picks the entries $a_{ij}b_{ij}$, which are the entries of `A ⊙ B`.

```lean
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped Kronecker ComplexOrder

variable {n : Type*}

/-- The Schur product theorem: the entrywise product of two positive
semidefinite complex matrices is positive semidefinite. The matrix `A ⊙ B`
is the principal submatrix of `A ⊗ₖ B` on the pairs `(i, i)`. -/
theorem schur_product_posSemidef {A B : Matrix n n ℂ}
    (hA : A.PosSemidef) (hB : B.PosSemidef) : (A ⊙ B).PosSemidef := by
  have h : ((A ⊗ₖ B).submatrix (fun i => (i, i)) (fun i => (i, i))).PosSemidef :=
    (hA.kronecker hB).submatrix (fun i => (i, i))
  have e : (A ⊗ₖ B).submatrix (fun i => (i, i)) (fun i => (i, i)) = A ⊙ B := by
    ext i j
    simp [Matrix.kroneckerMap_apply, Matrix.hadamard_apply]
  rwa [e] at h
```

This proof was checked with Lean 4 and Mathlib on our test machine.
:::

::: solution exr:psdm-gcd
1. Fix $m$. For $k \in \{1, \dots, m\}$ let $g = \gcd(k, m)$ and $d = m/g$. Then $k = gj$ with $1 \le j \le d$, and $\gcd(j, d) = 1$, since $\gcd(gj, gd) = g\gcd(j, d)$. Conversely, a divisor $d$ of $m$ and a number $j \le d$ prime to $d$ give $k = (m/d)j$ with $\gcd(k, m) = m/d$. So the numbers $1, \dots, m$ fall into classes, one for each divisor $d$ of $m$, and the class of $d$ has $\varphi(d)$ elements. Count them: $\sum_{d \mid m} \varphi(d) = m$.
2. The entry $(i, j)$ of $E\,\operatorname{diag}(\varphi(d))\,E^{\mathsf T}$ is $\sum_d e_{id}\varphi(d)e_{jd}$. This is the sum of $\varphi(d)$ over the common divisors $d$ of $i$ and $j$. These are the divisors of $\gcd(i, j)$, all at most $n$, so part 1 gives $\gcd(i, j)$.
3. A divisor $d$ of $i$ satisfies $d \le i$, and $e_{ii} = 1$. So $E$ is lower triangular with ones on the diagonal, $\det E = 1$, and $E$ is invertible. The diagonal matrix has the positive entries $\varphi(d) \ge 1$, so it is positive definite. By part 2 of @lem:psdm-basics with the invertible $X = E^{\mathsf T}$, $G$ is positive definite. Also $\det G = \det E \cdot \prod_d \varphi(d) \cdot \det E^{\mathsf T} = \prod_d \varphi(d)$. For $n = 8$ the values $\varphi(1), \dots, \varphi(8)$ are $1, 1, 2, 2, 4, 2, 6, 4$, and $\det G = 768$.
:::

::: solution exr:psdm-koteljanskii
The determinant of a principal submatrix does not change when we list its indices in another order, since rows and columns move together. Put $K = S \cap T$, $P = S \setminus T$ and $Q = T \setminus S$. If $P = \varnothing$, then $S \subseteq T$, so $S \cup T = T$ and $S \cap T = S$, and both sides are equal. The same holds if $Q = \varnothing$. Let $P$ and $Q$ be nonempty.

If $K = \varnothing$, the claim reads $\det M[P \cup Q] \le \det M[P] \det M[Q]$. This is part 1 of @thm:psdm-fischer for $M[P \cup Q]$, listed with $P$ first. It is positive definite by @lem:psdm-basics.

Let $K \neq \varnothing$. The matrix $M[K]$ is positive definite. Let $N'$ be the Schur complement of $M[K]$ in $M[K \cup P \cup Q]$, with rows and columns in $P \cup Q$:
$$ N' = M[P \cup Q] - M[P \cup Q, K] \, M[K]^{-1} M[K, P \cup Q] . $$
It is positive definite by part 1 of @thm:psdm-block. Each entry of $N'$ uses only its own row and column in $P \cup Q$. So the Schur complement of $M[K]$ in $M[K \cup P] = M[S]$ is $N'[P]$, and in $M[T]$ it is $N'[Q]$. The determinant formula after @eq:psdm-factor gives
$$ \begin{aligned} \det M[S \cup T] &= \det M[K] \det N' , \\ \det M[S] &= \det M[K] \det N'[P] , \qquad \det M[T] = \det M[K] \det N'[Q] . \end{aligned} $$
Since $\det M[K] > 0$, the claim is equivalent to $\det N' \le \det N'[P] \det N'[Q]$. This is part 1 of @thm:psdm-fischer for $N'$.
:::

::: solution exr:psdm-fiedler
1. The matrix $M_1 = \begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix}$ is positive semidefinite by part 1 of @thm:psdm-block, since the Schur complement of $A$ is $A^{-1} - A^{-1} = 0$. In the same way $M_2 = \begin{pmatrix} A^{-1} & I \\ I & A \end{pmatrix} \succeq 0$. Put $P = A \circ A^{-1}$. The Schur product is commutative and $I \circ I = I$, so @thm:psdm-schur-product gives
$$ M_1 \circ M_2 = \begin{pmatrix} P & I \\ I & P \end{pmatrix} \succeq 0 . $$
The matrix $P$ is Hermitian, since both factors are. For $x \in \mathbb{C}^n$, the vector $(x, -x)$ gives $2x^*Px - 2x^*x \ge 0$. So $P \succeq I$.
2. Put $B = A^{-1}$ and $Q = A \circ B^{\mathsf T}$, with the entries $q_{ij} = a_{ij}b_{ji}$. It is Hermitian: $\bar q_{ji} = \bar a_{ji}\bar b_{ij} = a_{ij}b_{ji}$. For $x \in \mathbb{C}^n$ the entry $(i, i)$ of $D_x^*AD_xB$ is $\sum_j \bar x_ia_{ij}x_jb_{ji}$. So $x^*Qx = \operatorname{tr}(D_x^*AD_xB)$. Put $Z = A^{1/2}D_xA^{-1/2}$. Then $Z^*Z = A^{-1/2}D_x^*AD_xA^{-1/2}$, and $\operatorname{tr} Z^*Z = \operatorname{tr}(D_x^*AD_xA^{-1}) = x^*Qx$. The matrix $Z$ is similar to $D_x$, so its eigenvalues are $x_1, \dots, x_n$. By Schur's inequality,
$$ x^*x = \sum_i \lvert x_i \rvert^2 \le \lVert Z \rVert_F^2 = x^*Qx . $$
So $Q \succeq I$.
3. Let $e = (1, \dots, 1)$. Then $(Qe)_i = \sum_j a_{ij}b_{ji} = (AB)_{ii} = 1$, so $Qe = e$.

For a real $A$ the matrix $A^{-1}$ is real and symmetric, so the two products agree. Then part 3 shows that the smallest eigenvalue of $A \circ A^{-1}$ is exactly $1$.
:::

::: solution exr:psdm-reduction
1. Let $X \succeq 0$ have the eigenvalues $\lambda_1, \lambda_2 \ge 0$. Then $\Psi_c(X)$ has the same eigenvectors and the eigenvalues $(1 - c)\lambda_1 + \lambda_2$ and $\lambda_1 + (1 - c)\lambda_2$. For $c \le 1$ both are at least $0$. For $c > 1$ the matrix $\Psi_c(E_{11}) = \operatorname{diag}(1 - c, 1)$ is not positive semidefinite.
2. $\Psi_c(E_{ij}) = \delta_{ij}I - cE_{ij}$, where $\delta_{ij}$ is $1$ for $i = j$ and $0$ otherwise. So $C_{\Psi_c} = I_4 - c[E_{ij}] = I_4 - c\,ee^*$ with $e = (1, 0, 0, 1)$, as in the proof of @thm:psdm-choi. The vector $e$ has $\lvert e \rvert^2 = 2$. So $C_{\Psi_c}e = (1 - 2c)e$, and each vector orthogonal to $e$ is an eigenvector for $1$. The eigenvalues are $1, 1, 1$ and $1 - 2c$. By @thm:psdm-choi, $\Psi_c$ is completely positive if and only if $1 - 2c \ge 0$, that is, $c \le \tfrac12$.
3. Take $[E_{ij}] = ee^* \succeq 0$ in $M_4$. Its image is $C_{\Psi_c}$, which has the eigenvalue $1 - 2c < 0$. So $\Psi_c$ is positive and not $2$-positive.

For $c = 1$, $\Psi_1(X) = \begin{pmatrix} x_{22} & -x_{12} \\ -x_{21} & x_{11} \end{pmatrix}$, and this equals $WX^{\mathsf T}W^*$ with $W = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. So $\Psi_1$ is the transpose followed by a unitary congruence. For $\tfrac12 < c < 1$ we get other examples.
:::

::: solution exr:psdm-riccati
1. Put $C = A^{-1/2}BA^{-1/2}$, so that $G = A^{1/2}C^{1/2}A^{1/2}$. Then
$$ GA^{-1}G = A^{1/2}C^{1/2}A^{1/2}A^{-1}A^{1/2}C^{1/2}A^{1/2} = A^{1/2}CA^{1/2} = B . $$
Let $X \succ 0$ with $XA^{-1}X = B$, and put $Y = A^{-1/2}XA^{-1/2}$. Then $Y \succ 0$ by @lem:psdm-basics, and $Y^2 = A^{-1/2}XA^{-1}XA^{-1/2} = C$. By the uniqueness in @thm:spec-square-root, $Y = C^{1/2}$. So $X = A^{1/2}C^{1/2}A^{1/2} = G$.
2. Invert both sides of $GA^{-1}G = B$: $G^{-1}AG^{-1} = B^{-1}$. So $X = G^{-1} \succ 0$ solves $X(A^{-1})^{-1}X = B^{-1}$. This is the equation of part 1 for the pair $A^{-1}$ and $B^{-1}$. By part 1, $G^{-1} = A^{-1} \mathbin{\#} B^{-1}$.
3. From $GA^{-1}G = B$ we get $A^{-1} = G^{-1}BG^{-1}$, and so $A = GB^{-1}G$. Thus $G$ is a positive definite solution of $XB^{-1}X = A$. By part 1 for the pair $(B, A)$, $G = B \mathbin{\#} A$.
:::

::: solution exr:psdm-distance-powers
Put $d_{ij} = \lvert p_i - p_j \rvert^2$. The matrix $D = [d_{ij}]$ is conditionally negative definite by @cor:psdm-distances, and this is the case $r = 2$.

Let $0 < r < 2$. First, $c_r$ is a finite positive number. For $0 < v \le 1$ the integrand is at most $v \cdot v^{-1 - r/2} = v^{-r/2}$, and $r/2 < 1$. For $v \ge 1$ it is at most $v^{-1 - r/2}$, and $r/2 > 0$. For $s > 0$ substitute $v = us^2$ in the integral of the formula. Then $du = s^{-2}dv$ and $u^{-1 - r/2} = s^{2 + r}v^{-1 - r/2}$, so the integral is $s^rc_r$. For $s = 0$ both sides are $0$.

Let $x \in \mathbb{C}^n$ with $\sum_i x_i = 0$, and put $E_u = [e^{-ud_{ij}}]$. Since $x^*Jx = \lvert \sum_i x_i \rvert^2 = 0$, we get $x^*[1 - e^{-ud_{ij}}]x = -x^*E_ux$. The formula with $s = \lvert p_i - p_j \rvert$ gives $\lvert p_i - p_j \rvert^r = c_r^{-1}\int_0^\infty (1 - e^{-ud_{ij}})u^{-1 - r/2}\,du$. Each of these $n^2$ integrals converges, so we may add them:
$$ \sum_{i, j} \bar x_ix_j\lvert p_i - p_j \rvert^r = -\frac{1}{c_r}\int_0^\infty x^*E_ux \; u^{-1 - r/2} \, du \le 0 , $$
since $E_u \succeq 0$ for every $u > 0$ by @thm:psdm-schoenberg.

The matrix $[\lvert p_i - p_j \rvert^r]$ is real and symmetric with zero diagonal. By @cor:psdm-distances there are points $q_1, \dots, q_n \in \mathbb{R}^{n - 1}$ with $\lvert q_i - q_j \rvert^2 = \lvert p_i - p_j \rvert^r$, that is, $\lvert q_i - q_j \rvert = \lvert p_i - p_j \rvert^{r/2}$. For the points $0, 1, 2$ and $r = 1$ we need the squared distances $1$, $1$ and $2$. The points $q_1 = (1, 0)$, $q_2 = (0, 0)$ and $q_3 = (0, 1)$ have them.
:::
