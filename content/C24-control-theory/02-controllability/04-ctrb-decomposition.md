---
title: The part that we cannot steer
---

In @ex:ctrb-tanks with the inflow in the middle, the difference $x_1 - x_3$ obeys $(x_1 - x_3)' = -(x_1 - x_3)$ whatever the control does. The other two directions can be steered. This section shows that each pair splits in this way, in suitable coordinates, and it gives a test with eigenvectors that finds the part that we cannot steer.

## The decomposition

Let $V = \operatorname{im} \mathcal{C}(A, B)$ be the reachable space and $r = \dim V$. The space $V$ contains $\operatorname{im} B$. It is an [[invariant-subspace|invariant subspace]] of $A$: the columns of $A \cdot A^k B$ are columns of $\mathcal{C}(A, B)$ for $k < n - 1$, and $A^n B$ is a combination of $B, \dots, A^{n-1} B$ by @thm:minp-cayley-hamilton.

::: theorem thm:ctrb-decomposition (Decomposition into a controllable part and the rest) {lean="none: no Lean tie is planned"}
There is an invertible matrix $S$ such that, with blocks of the sizes $r$ and $n - r$,
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix} , \qquad S^{-1} B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix} , $$ {#eq:ctrb-decomposition}
and the pair $(A_{11}, B_1)$ is controllable. Here $r = n$ is allowed, with no second block, and $r = 0$ is allowed, with no first block; this happens exactly when $B = 0$. Let an invertible $S'$ give the form @eq:ctrb-decomposition with a controllable first pair of some size $r'$. Then $r' = r$, the first $r$ columns of $S'$ span $V$, and the new matrix $A_{22}'$ is similar to $A_{22}$. So the [[characteristic-polynomial|characteristic polynomial]] of $A_{22}$, and hence its eigenvalues with their multiplicities, depend only on $(A, B)$.
:::

::: proof
Existence. Choose a basis $v_1, \dots, v_r$ of $V$, extend it to a basis $v_1, \dots, v_n$ of $\mathbb{R}^n$, and let $S$ have these columns. Column $j$ of $S^{-1} A S$ holds the coordinates of $A v_j$. For $j \le r$ the vector $A v_j$ lies in $V$, so its last $n - r$ coordinates vanish. The columns of $B$ lie in $V$, so the last $n - r$ rows of $S^{-1} B$ vanish. Write $\tilde A$ and $\tilde B$ for the two matrices of @eq:ctrb-decomposition. Then $\tilde A^k \tilde B$ has the upper block $A_{11}^k B_1$ and the lower block $0$. By @eq:ctrb-coordinates the matrix $\mathcal{C}(\tilde A, \tilde B)$ has rank $r$, so its upper block $[B_1, A_{11} B_1, \dots, A_{11}^{n-1} B_1]$ has rank $r$. Since $r \le n$, @thm:minp-cayley-hamilton for $A_{11}$ shows that the first $r$ blocks span the same space. So $\operatorname{rank} \mathcal{C}(A_{11}, B_1) = r$, and $(A_{11}, B_1)$ is controllable by @thm:ctrb-kalman. If $r = 0$, then $\operatorname{im} B \subseteq V = \{0\}$; conversely $B = 0$ gives $V = \{0\}$.

Uniqueness. Let $S'$ give the form with a controllable first pair of size $r'$. As above, $\mathcal{C}(\tilde A', \tilde B')$ has the upper block of rank $r'$, so its image is $\mathbb{R}^{r'} \times \{0\}$. By @eq:ctrb-coordinates, $V = S' (\mathbb{R}^{r'} \times \{0\})$, the span of the first $r'$ columns of $S'$. Hence $r' = r$. Put $M = S^{-1} S'$. It maps $\mathbb{R}^r \times \{0\}$ onto itself, so it has the block form below, with $P$ and $R$ invertible, and
$$ M = \begin{bmatrix} P & Q \\ 0 & R \end{bmatrix} , \qquad M^{-1} = \begin{bmatrix} P^{-1} & -P^{-1} Q R^{-1} \\ 0 & R^{-1} \end{bmatrix} , \qquad \tilde A' = M^{-1} \tilde A M . $$
The lower right block of $M^{-1} \tilde A M$ is $R^{-1} A_{22} R$. So $A_{22}' = R^{-1} A_{22} R$, and [[similar-matrices|similar matrices]] have the same characteristic polynomial.
:::

The form @eq:ctrb-decomposition is the controllable part of the **Kalman decomposition**. In the coordinates $z = S^{-1} x = (z_1, z_2)$ the system reads
$$ z_1' = A_{11} z_1 + A_{12} z_2 + B_1 u , \qquad z_2' = A_{22} z_2 . $$
The control acts on $z_1$, and $z_2$ evolves free of it, as @fig:ctrb-decomposition shows. The blocks $A_{11}$, $A_{12}$ and $B_1$ are not unique. A change with $Q \ne 0$ or $P \ne I$ changes them, and only $V$ and the similarity class of $A_{22}$ stay fixed.

::: figure fig:ctrb-decomposition {fig=c24-ctrb-decomposition width=0.7}
The decomposition @eq:ctrb-decomposition as a diagram. The input $u$ enters the box of $z_1$. The box of $z_2$ feeds $z_1$ through $A_{12}$, but no arrow enters it.
:::

## The test of Hautus

::: theorem thm:ctrb-hautus (Hautus test) {lean="none: no Lean tie is planned"}
For $\lambda \in \mathbb{C}$ the rank of the complex $n \times (n + m)$ matrix $[\lambda I - A, B]$ is less than $n$ if and only if $\lambda$ is an eigenvalue of $A_{22}$ in @eq:ctrb-decomposition. In particular, $(A, B)$ is controllable if and only if
$$ \operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] = n \qquad \text{for each eigenvalue } \lambda \in \mathbb{C} \text{ of } A . $$ {#eq:ctrb-hautus}
The rank is less than $n$ exactly when there is a complex row vector $q \ne 0$ with $qA = \lambda q$ and $qB = 0$.
:::

::: proof
The last sentence holds because the rows of $[\lambda I - A, B]$ are dependent over $\mathbb{C}$ exactly when some $q \ne 0$ has $q (\lambda I - A) = 0$ and $qB = 0$.

Let $\lambda$ be an eigenvalue of $A_{22}$, so $r < n$. The matrix $A_{22}^{\mathsf T}$ has the same eigenvalue, so there is a complex row vector $z \ne 0$ with $z A_{22} = \lambda z$. Put $q = (0, z) S^{-1}$. Then $q \ne 0$, $qB = (0, z) S^{-1} B = z \cdot 0 = 0$, and $q A S = (0, z) S^{-1} A S = (0, z A_{22}) = \lambda (0, z)$, so $qA = \lambda q$.

Conversely, let $q \ne 0$ with $qA = \lambda q$ and $qB = 0$, and write $qS = (q_1, q_2)$. From $qB = 0$ we get $q_1 B_1 = 0$, and from $qAS = \lambda qS$ we get $q_1 A_{11} = \lambda q_1$. Then $q_1 A_{11}^k B_1 = \lambda^k q_1 B_1 = 0$ for all $k$, so $q_1 \mathcal{C}(A_{11}, B_1) = 0$. This real matrix has rank $r$ over $\mathbb{R}$. The rank over $\mathbb{C}$ is the same, since both are the largest size of a minor that is not zero. So its $r$ rows are independent over $\mathbb{C}$, and $q_1 = 0$. Then $q_2 \ne 0$, and the second block of $qAS = \lambda qS$ reads $q_2 A_{22} = \lambda q_2$. So $\lambda$ is an eigenvalue of $A_{22}$.

For @eq:ctrb-hautus: if $\lambda$ is not an eigenvalue of $A$, then $\lambda I - A$ is invertible and the rank is $n$. The pair is controllable exactly when $r = n$, that is, when $A_{22}$ is absent and no $\lambda$ makes the rank drop.
:::

The condition @eq:ctrb-hautus is the **Hautus test**. It names the modes that the control misses: the eigenvalues of $A_{22}$. A row vector $q$ with $qA = \lambda q$ is a left eigenvector of $A$, and the test says that the pair fails exactly when some left eigenvector is orthogonal to all columns of $B$.

::: example ex:ctrb-tanks-hautus (The tanks with the inflow in the middle)
For $A$ of @ex:ctrb-tanks and $b = e_2$, the row $q = (1, 0, -1)$ satisfies $qA = (-1, 0, 1) = -q$ and $qb = 0$. So the Hautus test fails at $\lambda = -1$. For a decomposition take the basis $e_2$, $e_1 + e_3$ of $V$ and add $e_1 - e_3$. Then $A e_2 = -2 e_2 + (e_1 + e_3)$, $A(e_1 + e_3) = 2 e_2 - (e_1 + e_3)$ and $A(e_1 - e_3) = -(e_1 - e_3)$. With $S = [e_2, e_1 + e_3, e_1 - e_3]$,
$$ A_{11} = \begin{bmatrix} -2 & 2 \\ 1 & -1 \end{bmatrix} , \qquad A_{12} = 0 , \qquad A_{22} = -1 , \qquad B_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
The eigenvalues of $A_{11}$ are $0$ and $-3$, and the mode $-1$ that the inflow misses is the decay of $x_1 - x_3$.
:::

The test needs complex values of $\lambda$. Take $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $B = 0$. For each real $\lambda$ the matrix $\lambda I - A$ has the determinant $\lambda^2 + 1 \ne 0$, so the rank of $[\lambda I - A, B]$ is $2$. But the pair is not controllable, and the rank drops at $\lambda = \pm i$.

## Feedback and genericity

::: proposition prop:ctrb-generic (Controllability under feedback and for almost all pairs) {lean="none: no Lean tie is planned"}
1. For each real $m \times n$ matrix $K$ the pairs $(A, B)$ and $(A + BK, B)$ have the same reachable space. So one is controllable exactly when the other is.
2. For $n, m \ge 1$ the set of controllable pairs is open and dense in the space $\mathbb{R}^{n \times n} \times \mathbb{R}^{n \times m}$ of all pairs.
:::

::: proof
Part 1. The space $V$ of $(A, B)$ contains $\operatorname{im} B$ and is invariant under $A$, so it is invariant under $A + BK$. By induction each column of $(A + BK)^k B$ lies in $V$, and the reachable space of $(A + BK, B)$ is in $V$. Since $A = (A + BK) + B(-K)$, the same argument gives the other inclusion.

Part 2. Each entry of $\mathcal{C}(A, B)$ is a polynomial in the entries of $A$ and $B$. Let $p(A, B)$ be the sum of the squares of all $n \times n$ minors of $\mathcal{C}(A, B)$. The pair is controllable exactly when $p(A, B) > 0$. Since $p$ is continuous, this set is open. For density, let $N$ have ones directly above the diagonal and zeros elsewhere, and let $B_0$ have the first column $e_n$ and zeros elsewhere. Since $N e_j = e_{j-1}$, the matrix $\mathcal{C}(N, B_0)$ contains the columns $e_n, e_{n-1}, \dots, e_1$, so $p(N, B_0) > 0$. For a given pair put $f(t) = p((1 - t) A + t N, (1 - t) B + t B_0)$. This is a polynomial in $t$ with $f(1) > 0$, so it has only finitely many zeros. Hence $f(t) > 0$ for all small $t > 0$, and these controllable pairs come as close to $(A, B)$ as we like.
:::

Feedback keeps the reachable space but not the Gramian. For $n = m = 1$, $A = 0$ and $B = 1$ we get $W_T = T$. With $K = -1$ the pair $(-1, 1)$ has $W_T = \int_0^T e^{-2s} \, ds = (1 - e^{-2T})/2$, which stays below $1/2$. Part 2 needs $m \ge 1$: with no input, no pair with $n \ge 1$ is controllable.

::: check chk:ctrb-decomposition
1. For $A = \operatorname{diag}(1, 2)$ and $b = e_1$, give the decomposition @eq:ctrb-decomposition and the mode that the control misses.
2. Apply the Hautus test to $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $b = e_1$. Which $\lambda$ fails, and with which $q$?
3. Find a $K$ such that $A + BK$ has the double eigenvalue $-1$ for the double integrator. Is the new pair controllable?
:::
