---
title: Exercises
---

::: exercise exr:inv-direct-test {level=1}
Decide whether each sum is direct. If it is not, find a nonzero vector that splits in two ways.

1. The lines of $\mathbb{R}^3$ through $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, 1)$.
2. In $\mathbb{R}^4$, the subspace $U$ of the vectors with $x_1 = x_2$ and the subspace $W = \operatorname{span}((1, 0, 0, 0), (0, 0, 1, 1))$.
3. In $\mathcal{P}_2$, the lines through $1$, through $x$ and through $1 + x + x^2$.
4. In the space of real $2 \times 2$ matrices, the symmetric matrices and the matrices with $A^{\mathsf T} = -A$.
:::

::: exercise exr:inv-projection-along {level=1}
1. Find the matrix of the projection of $\mathbb{R}^2$ onto the line through $(1, 2)$ along the line through $(1, -1)$. Check that $P^2 = P$.
2. Find the matrix of the projection of $\mathbb{R}^3$ onto the plane $x + y + z = 0$ along the line through $(1, 0, 0)$.
:::

::: exercise exr:inv-diagonal-invariant {level=1}
Let $D = \operatorname{diag}(1, 2, 3)$ act on $\mathbb{R}^3$.

1. Show that the span of each subset of $\{e_1, e_2, e_3\}$ is invariant under $D$. How many such subspaces are there?
2. Find all invariant lines of $D$.
3. Is the plane $x = y$ invariant under $D$?
4. Use @lem:inv-restriction-diagonalizable to show that $D$ has no other invariant subspaces than those of part 1.
:::

::: exercise exr:inv-check-invariant {level=1}
Let $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Which of these subspaces are invariant under $A$: $\operatorname{span}(e_1)$, $\operatorname{span}(e_2)$, $\operatorname{span}(e_1, e_2)$, $\operatorname{span}(e_3)$, $\operatorname{span}(e_1 + e_3)$? For each invariant one, give the matrix of the restriction.
:::

::: exercise exr:inv-rotation {level=2}
Let $R$ be the rotation of $\mathbb{R}^3$ about the $z$-axis $L$ by an angle $\theta$ with $0 < \theta < \pi$.

1. Show that the only real eigenvalue of $R$ is $1$, with eigenspace $L$.
2. Prove that the only invariant subspaces of $R$ are $\{0\}$, $L$, the plane $L^\perp$ and $\mathbb{R}^3$. For a plane $U \neq L^\perp$, look at $U \cap L^\perp$.
3. What changes when $\theta = \pi$?
:::

::: exercise exr:inv-derivative {level=2}
Let $D$ be the derivative on $\mathcal{P}_n$. Prove that the invariant subspaces of $D$ are $\{0\}$ and $\mathcal{P}_0, \mathcal{P}_1, \dots, \mathcal{P}_n$. Start from a polynomial of largest degree in an invariant subspace $U$.
:::

::: exercise exr:inv-shift {level=2}
Let $L$ be the left shift $L(a_0, a_1, a_2, \dots) = (a_1, a_2, a_3, \dots)$ on the space of real sequences.

1. Show that each real number $\lambda$ is an eigenvalue of $L$, and find its eigenvectors.
2. Show that the sequences with $a_{k+2} = a_{k+1} + a_k$ for all $k$ form an invariant subspace $U$ of dimension $2$.
3. Find the matrix of $L|_U$ in the basis $f = (1, 0, 1, 1, 2, \dots)$, $g = (0, 1, 1, 2, 3, \dots)$, and its eigenvalues.
:::

::: exercise exr:inv-quotient-matrix {level=2}
1. Let $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 6 & 7 \end{bmatrix}$ and $U = \operatorname{span}(e_1)$. Find the matrix of $A/U$ in the basis $e_2 + U$, $e_3 + U$, and factor the characteristic polynomial of $A$.
2. Let $A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$ and $U = \operatorname{span}((1, 1, 1))$. Show that $U$ is invariant, find the matrix of $A/U$ in the basis $e_2 + U$, $e_3 + U$, and find the eigenvalues of $A$.
:::

::: exercise exr:inv-projection-eigen {level=2}
Let $P$ be a projection on a space $V$ of dimension $n$.

1. Show that each eigenvalue of $P$ is $0$ or $1$.
2. Show that $P$ is diagonalizable, with a diagonal matrix $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$.
3. Over $\mathbb{R}$, show that the trace of $P$ is its rank.
:::

::: exercise exr:inv-compute-oblique {level=2 compute=true}
Let $U = \operatorname{span}((1, 0, 1, 0), (0, 1, 0, 1))$ and $W = \operatorname{span}((1, 1, 0, 0), (0, 0, 1, -1))$ in $\mathbb{R}^4$.

1. Use @alg:inv-oblique-projection, or the function `Oblique` of `examples/A2/proj`, to find the projection $P$ onto $U$ along $W$. Check that $P^2 = P$, that $P$ is $0$ on $W$, and that the trace of $P$ is $2$.
2. Is $P$ an orthogonal projection?
3. Replace the second vector of $W$ by $(0, 0, 1, 1)$. What does the algorithm report, and why?
:::

::: exercise exr:inv-lean-kernel {level=2 lean=true}
Let $S$ and $T$ be operators on $V$ with $ST = TS$. Prove that $\ker T$ and $\operatorname{im} T$ are invariant under $S$. Give an example of operators $S$ and $T$ on $\mathbb{R}^2$ that do not commute and for which $\ker T$ is not invariant under $S$.
:::

::: lean exr:inv-lean-kernel
:::

::: exercise exr:inv-projection-family {level=3}
Let $P_1, \dots, P_k$ be operators on $V$ with $P_i P_j = 0$ for $i \neq j$ and $P_1 + \dots + P_k = I$. Prove that each $P_j$ is a projection, that $V = \operatorname{im} P_1 \oplus \dots \oplus \operatorname{im} P_k$, and that $P_j$ is the projection onto $\operatorname{im} P_j$ along the sum of the other images. This is the converse of @prop:inv-projection-family, and for $k = 2$ it is @thm:inv-projection-correspondence.
:::

::: exercise exr:inv-real-odd {level=3}
1. Prove that each operator on a real space of odd dimension has an eigenvector.
2. Let $A = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Find a complex eigenvector for the eigenvalue $\omega = e^{2\pi i/3}$, and use the proof of @prop:inv-real-invariant to find an invariant plane of $A$. Which plane is it?
:::

::: exercise exr:inv-quotient-diagonalizable {level=3}
Let $T$ be diagonalizable on a finite-dimensional space $V$, and let $U$ be invariant under $T$.

1. Prove that $U$ has a complement $W$ that is also invariant under $T$.
2. Prove that $T/U$ is diagonalizable.
3. Show by an example that both parts fail for an operator that is triangularizable but not diagonalizable.
:::

::: exercise exr:inv-triangularize-3 {level=3}
Let $A = \begin{bmatrix} 1 & 1 & 0 \\ -1 & 3 & 0 \\ 1 & -1 & 2 \end{bmatrix}$. Show that $2$ is the only eigenvalue, find its eigenspace, and show that $A$ is not diagonalizable. Then find an invertible $Q$ with $Q^{-1} A Q$ upper triangular.
:::

::: exercise exr:inv-commuting-projections {level=3}
Let $P$ and $Q$ be projections on $V$ with $PQ = QP$. Prove that $PQ$ is a projection with image $\operatorname{im} P \cap \operatorname{im} Q$ and kernel $\ker P + \ker Q$. Show by an example in $\mathbb{R}^2$ that $PQ$ need not be a projection when $PQ \neq QP$.
:::

::: exercise exr:inv-common-eigenvector-family {level=4 source=axler2024}
Let $\mathcal{F}$ be a set of operators on a complex space $V \neq \{0\}$ of finite dimension, possibly infinite as a set, with $ST = TS$ for all $S, T$ in $\mathcal{F}$. Prove that all operators of $\mathcal{F}$ have a common eigenvector. Deduce that one basis of $V$ makes all of them upper triangular.
:::

::: exercise exr:inv-nilpotent-chain {level=4 source=roman2008}
Let $S$ be the shift of @ex:inv-shift on $F^n$, and let $V_j$ be the subspace of the vectors whose first $n - j$ entries are $0$, so that $\dim V_j = j$. Prove that $V_0, V_1, \dots, V_n$ are the only invariant subspaces of $S$. So the invariant subspaces form a chain, and any two of them are contained one in the other. Show that the operator $\operatorname{diag}(0, 0, 1)$ on $F^3$ has two invariant subspaces of which neither contains the other.
:::
