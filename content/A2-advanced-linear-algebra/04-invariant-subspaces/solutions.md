---
title: Solutions
---

## Check yourself

::: answer chk:inv-direct-sums
No. The vector $(1, 1, 0)$ is in the sum of the first two lines, so test 3 fails for $j = 3$. Test 4 fails too: the three lines add up to the plane $z = 0$, of dimension $2$, not $3$. Each pair of lines meets only at $0$, as in @pit:inv-pairwise.
:::

::: answer chk:inv-projections
Yes: $P^2 = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix} = P$. Its image is the line through $(1, 0)$, and its kernel is the line through $(1, -1)$, so it projects onto the first line along the second. It is not orthogonal, because $P^{\mathsf T} \neq P$ (@prop:inv-orthogonal-case).
:::

::: answer chk:inv-invariant
$\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}(1, 1) = (3, 3)$, so the line is invariant: $(1, 1)$ is an eigenvector. $\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}(1, 1) = (3, 1)$ is not on the line, so the line is not invariant under the second matrix.
:::

::: answer chk:inv-block-triangular
$Ae_1 = (1, 0, 4)$, $Ae_2 = (2, 3, 5)$ and $Ae_3 = (0, 0, 6)$. Only $\operatorname{span}(e_1, e_3)$ is invariant. In the basis $e_1, e_3, e_2$ the matrix is $\begin{bmatrix} 1 & 0 & 2 \\ 4 & 6 & 5 \\ 0 & 0 & 3 \end{bmatrix}$. The block $\begin{bmatrix} 1 & 0 \\ 4 & 6 \end{bmatrix}$ has eigenvalues $1$ and $6$, and the quotient has the eigenvalue $3$. So the eigenvalues of $A$ are $1$, $6$ and $3$.
:::

::: answer chk:inv-triangularization
Its characteristic polynomial is $x^2 + 1$, which does not split over $\mathbb{R}$. So it is not triangularizable over $\mathbb{R}$, by @thm:inv-triangularization. Over $\mathbb{C}$ it is, with $i$ and $-i$ on the diagonal.
:::

::: answer chk:inv-commuting
The eigenspaces of $S$ are the lines of $e_1$ and $e_2$. If $ST = TS$, both lines are invariant under $T$, so $Te_1$ is a multiple of $e_1$ and $Te_2$ a multiple of $e_2$: $T$ is diagonal. Each diagonal $T$ commutes with $S$. So the answer is: the diagonal matrices.
:::

## Exercises

::: solution exr:inv-direct-test
1. Direct: the three vectors are the columns of a triangular matrix with determinant $1$, so they are a basis (test 5).
2. Not direct: $\dim U + \dim W = 3 + 2 > 4$. The intersection is the line through $(0, 0, 1, 1)$, so $(0, 0, 1, 1) = (0, 0, 1, 1) + 0 = 0 + (0, 0, 1, 1)$ splits in two ways.
3. Direct: $1$, $x$ and $1 + x + x^2$ are independent, so they are a basis of $\mathcal{P}_2$.
4. Direct: a matrix with $A^{\mathsf T} = A$ and $A^{\mathsf T} = -A$ has $A = -A$, so $A = 0$. The sum is the whole space, because $A = \tfrac{1}{2}(A + A^{\mathsf T}) + \tfrac{1}{2}(A - A^{\mathsf T})$.
:::

::: solution exr:inv-projection-along
1. $M = \begin{bmatrix} 1 & 1 \\ 2 & -1 \end{bmatrix}$ and $M^{-1} = \tfrac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & -1 \end{bmatrix}$. By @eq:inv-oblique, $P = \tfrac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}$. Then $P(1, -1) = 0$, $P(1, 2) = (1, 2)$, and $P^2 = P$.
2. Write $v = p + t(1, 0, 0)$ with $p$ in the plane. The sum of the entries of $p$ is $0$, so $t = v_1 + v_2 + v_3$, and $Pv = (-v_2 - v_3, v_2, v_3)$. So $P = \begin{bmatrix} 0 & -1 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.
:::

::: solution exr:inv-diagonal-invariant
1. $De_j = d_j e_j$ is in the span of $e_j$, so the span of any subset is invariant. There are $2^3 = 8$ subsets, from the empty set (the subspace $\{0\}$) to the whole set.
2. An invariant line is spanned by an eigenvector (@prop:inv-eigen-line). The eigenvalues $1, 2, 3$ are distinct, so each eigenspace is a line, and the invariant lines are the three axes.
3. No: $D(1, 1, 0) = (1, 2, 0)$ is not in the plane $x = y$.
4. Let $U$ be invariant. The proof of @lem:inv-restriction-diagonalizable shows that $U = (U \cap E_1) \oplus (U \cap E_2) \oplus (U \cap E_3)$, where $E_j$ is the axis of $e_j$. Each $U \cap E_j$ is $\{0\}$ or the axis, so $U$ is the span of a subset of $\{e_1, e_2, e_3\}$.
:::

::: solution exr:inv-check-invariant
$Ae_1 = 2e_1$, so $\operatorname{span}(e_1)$ is invariant with restriction $[2]$. $Ae_2 = (1, 2, 0)$ is not a multiple of $e_2$, so $\operatorname{span}(e_2)$ is not invariant. $\operatorname{span}(e_1, e_2)$ is invariant, with restriction $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$. $Ae_3 = 3e_3$, so $\operatorname{span}(e_3)$ is invariant with restriction $[3]$. $A(1, 0, 1) = (2, 0, 3)$ is not a multiple of $(1, 0, 1)$, so $\operatorname{span}(e_1 + e_3)$ is not invariant.
:::

::: solution exr:inv-rotation
1. The matrix of $R$ is block diagonal, with the rotation block on the $xy$-plane and $1$ on the $z$-axis. Its characteristic polynomial is $(x - 1)(x^2 - 2x\cos\theta + 1)$. The quadratic factor has the discriminant $4\cos^2\theta - 4 < 0$, so $1$ is the only real eigenvalue. Its eigenspace is $L$, since $R - I$ has rank $2$.
2. By part 1 and @prop:inv-eigen-line, the only invariant line is $L$. The plane $L^\perp$ is invariant by @ex:inv-rotations. Let $U$ be an invariant plane with $U \neq L^\perp$. Two different planes through $0$ in $\mathbb{R}^3$ meet in a line, so $U \cap L^\perp$ is a line, invariant by @prop:inv-sum-intersection. Then it is $L$, but $L$ is not in $L^\perp$. So no such $U$ exists.
3. For $\theta = \pi$, $R = \operatorname{diag}(-1, -1, 1)$. Each line of the $xy$-plane is an eigenspace line for $-1$, so there are many more invariant subspaces: each line of $L^\perp$, $L$, each plane that contains $L$, and $L^\perp$.
:::

::: solution exr:inv-derivative
Each $\mathcal{P}_k$ is invariant by @ex:inv-derivative. Let $U \neq \{0\}$ be invariant, and let $p$ be a polynomial of $U$ of the largest degree $k$. Then $p, Dp, \dots, D^k p$ are in $U$, with degrees $k, k - 1, \dots, 0$. Polynomials of different degrees are independent, so these $k + 1$ polynomials are a basis of $\mathcal{P}_k$, and $\mathcal{P}_k \subseteq U$. Each polynomial of $U$ has degree at most $k$, so $U \subseteq \mathcal{P}_k$. Thus $U = \mathcal{P}_k$.
:::

::: solution exr:inv-shift
1. $La = \lambda a$ means $a_{k+1} = \lambda a_k$ for all $k$, so $a = a_0(1, \lambda, \lambda^2, \dots)$. Each $\lambda$ is an eigenvalue, with the geometric sequences as eigenvectors.
2. If $a$ satisfies the rule, so does $La$, because the rule for $La$ at $k$ is the rule for $a$ at $k + 1$. Sums and multiples keep the rule, so $U$ is a subspace. A sequence of $U$ is fixed by $a_0$ and $a_1$, so $a \mapsto (a_0, a_1)$ is an isomorphism from $U$ to $\mathbb{R}^2$, and $\dim U = 2$.
3. $Lf = (0, 1, 1, 2, \dots) = g$ and $Lg = (1, 1, 2, 3, \dots) = f + g$. So $[L|_U] = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$, with characteristic polynomial $x^2 - x - 1$ and eigenvalues $\tfrac{1}{2}(1 \pm \sqrt{5})$.
:::

::: solution exr:inv-quotient-matrix
1. The first column is $e_1$, so $U$ is invariant, and by @prop:inv-quotient-block the matrix of $A/U$ is $\begin{bmatrix} 4 & 5 \\ 6 & 7 \end{bmatrix}$. By @cor:inv-charpoly-factors, $\chi_A = (x - 1)(x^2 - 11x - 2)$.
2. $A(1, 1, 1) = (2, 2, 2)$, so $U$ is invariant, with eigenvalue $2$. In the basis $(1, 1, 1), e_2, e_3$: $Ae_2 = (1, 0, 1) = (1, 1, 1) - e_2$ and $Ae_3 = (1, 1, 0) = (1, 1, 1) - e_3$. So the matrix of $A/U$ is $-I$, and the eigenvalues of $A$ are $2$, $-1$ and $-1$.
:::

::: solution exr:inv-projection-eigen
1. If $Pv = \lambda v$ with $v \neq 0$, then $\lambda v = Pv = P^2 v = \lambda^2 v$, so $\lambda^2 = \lambda$ and $\lambda$ is $0$ or $1$.
2. By @thm:inv-projection-correspondence, $V = \operatorname{im} P \oplus \ker P$. Each nonzero vector of $\operatorname{im} P$ is an eigenvector for $1$, and each nonzero vector of $\ker P$ is an eigenvector for $0$. A basis of $\operatorname{im} P$ followed by a basis of $\ker P$ gives the matrix $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, with $r = \operatorname{rank} P$ ones.
3. Similar matrices have the same trace, and the trace of the diagonal matrix is $r$.
:::

::: solution exr:inv-compute-oblique
1. The four vectors are independent, and the program returns
$$ P = \frac{1}{2}\begin{bmatrix} 1 & -1 & 1 & 1 \\ -1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 \\ -1 & 1 & 1 & 1 \end{bmatrix} . $$
The columns of $W$ go to $0$, the columns of $U$ go to themselves, $P^2 = P$, and the trace is $2 = \dim U$.
2. No: $p_{14} = \tfrac{1}{2}$ and $p_{41} = -\tfrac{1}{2}$, so $P^{\mathsf T} \neq P$.
3. Now $(1, 0, 1, 0) + (0, 1, 0, 1) = (1, 1, 0, 0) + (0, 0, 1, 1)$, so $U \cap W$ contains $(1, 1, 1, 1)$. The matrix $M$ is singular, and the function returns the error `ErrNotComplement`.
:::

::: solution exr:inv-lean-kernel
If $Tu = 0$, then $T(Su) = S(Tu) = 0$, so $Su$ is in $\ker T$. If $v = Tx$, then $Sv = STx = T(Sx)$ is in $\operatorname{im} T$. For the example, let $T = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, with $\ker T = \operatorname{span}(e_2)$, and $S = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Then $Se_2 = e_1$ is not in $\ker T$. Here $ST = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} \neq TS = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.
:::

::: hint exr:inv-projection-family
Multiply $P_1 + \dots + P_k = I$ by $P_j$ to get $P_j^2 = P_j$. Each $v$ is $P_1 v + \dots + P_k v$, so the images span $V$. If $v_1 + \dots + v_k = 0$ with $v_i = P_i x_i$, apply $P_j$: all terms but $P_j v_j = v_j$ vanish. Then use test 2 of @thm:inv-direct-sum-many.
:::

::: hint exr:inv-real-odd
1. The characteristic polynomial has odd degree and real coefficients, so it takes values of both signs and has a real root. 2. The eigenvector is $(1, \omega^2, \omega)$. Its real and imaginary parts are $(1, -\tfrac{1}{2}, -\tfrac{1}{2})$ and $(0, -\tfrac{\sqrt{3}}{2}, \tfrac{\sqrt{3}}{2})$. They span the plane $x + y + z = 0$.
:::

::: hint exr:inv-quotient-diagonalizable
1. By the proof of @lem:inv-restriction-diagonalizable, $U = (U \cap E_1) \oplus \dots \oplus (U \cap E_r)$. Choose a complement $W_l$ of $U \cap E_l$ inside $E_l$, and let $W = W_1 \oplus \dots \oplus W_r$. 2. The cosets of a basis of eigenvectors of $W$ are a basis of $V/U$ of eigenvectors of $T/U$. 3. Use the $3 \times 3$ matrix with ones directly above the diagonal and zeros elsewhere, with $U = \operatorname{span}(e_1)$.
:::

::: hint exr:inv-triangularize-3
$\chi_A = (x - 2)^3$, and $A - 2I$ has rank $1$. The eigenspace is the plane $x = y$, spanned by $e_3$ and $(1, 1, 0)$. With $Q = [\,e_3 \;\; (1, 1, 0) \;\; e_1\,]$, you get $Q^{-1} A Q = \begin{bmatrix} 2 & 0 & 1 \\ 0 & 2 & -1 \\ 0 & 0 & 2 \end{bmatrix}$.
:::

::: hint exr:inv-commuting-projections
$(PQ)^2 = PQPQ = P^2 Q^2 = PQ$. For the kernel, write $v = (v - Qv) + Qv$. For the example, take $P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and the orthogonal projection $Q$ onto the line through $(1, 1)$.
:::

::: hint exr:inv-common-eigenvector-family
The operators of $\mathcal{F}$ span a subspace of the space of all operators, which has finite dimension. Take a basis $T_1, \dots, T_r$ of this span from $\mathcal{F}$. A common eigenvector of $T_1, \dots, T_r$ is a common eigenvector of each combination. Find it by induction on $r$: an eigenspace of $T_1$ is invariant under $T_2, \dots, T_r$, and they commute on it. For the triangular basis, repeat the proof of @prop:inv-simultaneous-triangular.
:::

::: hint exr:inv-nilpotent-chain
Let $U \neq \{0\}$ be invariant. Among the nonzero vectors of $U$, choose $u$ whose first nonzero entry is at the smallest place $p$. Then $u, Su, \dots, S^{n-p} u$ have their first nonzero entries at $p, p + 1, \dots, n$, so they are independent and span $V_{n-p+1}$. By the choice of $p$, $U \subseteq V_{n-p+1}$. For $\operatorname{diag}(0, 0, 1)$, take the lines of $e_1$ and $e_3$.
:::
