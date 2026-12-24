---
title: The matrix
---

The second cancellation theorem needs a number $\pm 1$ in the matrix, with one handle for the row and one for the column. In general the numbers are larger. But the matrix depends on the handles, and slides change it. How far can we go with slides?

## Every basis comes from handles

Let the $\lambda$-handles be $h_1, \dots, h_c$. A slide of $h_i$ over $h_j$ with the sign $m = \pm 1$ replaces the basis element $e_i$ of $C_\lambda$ by $e_i + m e_j$ (@prop:hndl-slide). @fig:hcob-basis shows how the attaching sphere of $h_i$ goes over the other one. A new orientation of the core of $h_i$ replaces $e_i$ by $-e_i$. With these two moves we reach every basis.

::: figure fig:hcob-basis {fig=g9-hcob-basis width=1.0}
A slide changes the basis. (a) The attaching spheres $S_1$ and $S_2$ of two handles in a level. (b) The first one moves over the second handle. The new sphere $S_1'$ is $S_1$, joined by a thin tube to a parallel copy of $S_2$. In homology its class is $[S_1] + [S_2]$.
:::

::: lemma lem:hcob-elementary (Elementary matrices are enough) {lean="none: Mathlib has the reduction to a diagonal matrix by transvections for fields, not for the integers"}
Let $P$ be an integral $c \times c$ matrix with determinant $\pm 1$. Then $P$ is a product of matrices $I \pm E_{ji}$ with $i \neq j$ and, if $\det P = -1$, of one matrix that is diagonal with one entry $-1$ and all others $1$.
:::

::: proof
To multiply $P$ from the right by $I + m E_{ji}$ means to add $m$ times column $j$ to column $i$. We show that such steps turn $P$ into a diagonal matrix with the entries $1, \dots, 1, \det P$. The inverse of $I + m E_{ji}$ is $I - m E_{ji}$, so this proves the claim.

Let $c \geq 2$. Look at the first row. As long as two of its entries are not $0$, subtract the column with the smaller absolute value from the other one, or add it, such that the larger absolute value falls. This ends with one entry $g \neq 0$. It divides $\det P$, so $g = \pm 1$. If $g$ is in the column $j \neq 1$, add $g$ times column $j$ to column $1$. If $g$ is in the column $1$ and $g = -1$, first subtract column $1$ from column $2$, and then add column $2$ to column $1$ twice. In both cases the first entry of the row is now $1$. With column $1$ we clear the other entries of the row.

The first row is $(1, 0, \dots, 0)$. The columns $2, \dots, c$ without the first row form a matrix with the same determinant. By induction steps with these columns bring it to the diagonal form. At the end we subtract multiples of the columns $2, \dots, c$ from column $1$ until the entries below the first $1$ are $0$.
:::

::: theorem thm:hcob-basis (Every basis comes from handles) {lean="none: Mathlib has no handle decompositions"}
Let $W$ be a compact $n$-manifold with $\partial W = V \sqcup V'$, where $V$ is connected and not empty. Take an ordered handle decomposition relative to $V$ in which all indices lie between $2$ and $n - 2$. Let $\lambda$ be one of these indices, $c$ the number of $\lambda$-handles, and $P$ an integral $c \times c$ matrix with $\det P = \pm 1$. Then $W$ has an ordered decomposition relative to $V$ with the same numbers of handles and with the matrices
$$ D_\lambda' = D_\lambda P , \qquad D_{\lambda+1}' = P^{-1} D_{\lambda+1} , $$ {#eq:hcob-basis}
and all other matrices are the same.
:::

::: proof
*The levels are connected.* Let a handle of an index $\mu$ with $2 \leq \mu \leq n - 2$ be attached to a connected level $N$ along the sphere $S$. The codimension of $S$ in $N$ is $n - \mu \geq 2$. So $N \setminus S$ is connected, by part 1 of @prop:trnv-complement. By @eq:hcob-complements it is diffeomorphic to $N' \setminus B$. The belt sphere $B$ has the codimension $\mu \geq 2$, so $N' \setminus B$ is dense in $N'$, and $N'$ is connected. Since $V$ is connected, all levels are.

*The moves.* By part 3 of @prop:hndl-slide there is for each pair $i \neq j$ and for each sign $m$ a slide of $h_i$ over $h_j$. By part 2 it changes the matrices as in @eq:hcob-basis, with $I + mE_{ji}$ in the place of $P$. A new orientation of the core of $h_i$ changes the sign of column $i$ of $D_\lambda$ and of row $i$ of $D_{\lambda+1}$. This is @eq:hcob-basis for the diagonal matrix with $-1$ at the place $i$.

*The product.* Write $P = P_1 P_2 \cdots P_m$ as in @lem:hcob-elementary, and make the moves in this order. The matrix $D_\lambda$ becomes $D_\lambda P_1 P_2 \cdots P_m = D_\lambda P$, and $D_{\lambda+1}$ becomes $P_m^{-1} \cdots P_1^{-1} D_{\lambda+1} = P^{-1} D_{\lambda+1}$.
:::

::: example ex:hcob-two-slides (Two slides)
Let two $\lambda$-handles $g_1$, $g_2$ and two $(\lambda+1)$-handles $h_1$, $h_2$ have the matrix $D_{\lambda+1}$ on the left:
$$ \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$ {#eq:hcob-two-slides}
First $h_1$ slides over $h_2$ with the sign $-1$: column $1$ becomes column $1$ minus column $2$. Then $h_2$ slides over $h_1$ with the sign $-1$. Now $h_1$ runs over $g_1$ once and over $g_2$ in total $0$ times, counted with signs.
:::

::: example ex:hcob-matrix-two (The matrix (2))
Let $W$ have one $\lambda$-handle and one $(\lambda+1)$-handle with $D_{\lambda+1} = (2)$. The integral $1 \times 1$ matrices with determinant $\pm 1$ are $(1)$ and $(-1)$. So we get only $(2)$ and $(-2)$. It does not help to add standard pairs first. For the cokernel of $D_{\lambda+1}$ is $H_\lambda(W, V) = \mathbb{Z}/2$, and no decomposition of $W$ can change it. A cylinder has the relative homology $0$, so $W$ is no cylinder.
:::

## The end of the proof

Now all parts are ready. The result @thm:hcob-h-cobordism has the hypotheses that $W$, $V$ and $V'$ are simply connected, that $H_*(W, V) = 0$, and that $n \geq 6$.

::: proof (Proof of the h-cobordism theorem)
*Plan.* The handles go in the order of the index, from below. The last two indices $n - 3$ and $n - 2$ are outside of the range of @thm:hcob-second-cancellation. For these we turn $W$ upside down. See @fig:hcob-plan.

*Step 1. The middle.* By @prop:hcob-index-0-1 there is an ordered decomposition relative to $V$ with all indices between $2$ and $n - 2$. Let $D_\mu$ be its matrices. By part 3 of @thm:hndl-boundary-operator the complex $C$ is exact, since $H_*(W, V) = 0$.

*Step 2. From below.* Let $\lambda$ be the lowest index with $c_\lambda > 0$, and let $\lambda \leq n - 4$. Since $C_{\lambda-1} = 0$ and $H_\lambda(C) = 0$, the map $D_{\lambda+1} \colon C_{\lambda+1} \to C_\lambda$ is onto. Choose for each basis element $e_\alpha$ of $C_\lambda$ an element $b_\alpha$ with $D_{\lambda+1} b_\alpha = e_\alpha$. The kernel of $D_{\lambda+1}$ is a subgroup of a free abelian group of finite rank, so it has a finite basis. Together with the $b_\alpha$ it is a basis of $C_{\lambda+1}$: each $x$ is the sum of $\sum_\alpha x_\alpha b_\alpha$ and an element of the kernel, where $D_{\lambda+1} x = \sum_\alpha x_\alpha e_\alpha$, and this decomposition is unique. Let $P$ be the matrix with these basis elements as columns. Then
$$ D_{\lambda+1} P = \begin{pmatrix} I & 0 \end{pmatrix} . $$ {#eq:hcob-identity-block}
By @thm:hcob-basis for the index $\lambda + 1 \leq n - 3$ we may assume that $D_{\lambda+1}$ has this form. So the first $(\lambda+1)$-handle and the first $\lambda$-handle have the intersection number $1$. Since $2 \leq \lambda$ and $\lambda + 1 \leq n - 3$, @thm:hcob-second-cancellation removes both. In the new decomposition the matrix $D_{\lambda+1}$ can look different, but the new complex is exact again. So we repeat the step, and after $c_\lambda$ rounds there is no $\lambda$-handle. Then we go on with the next index.

*Step 3. From above.* At the end only the indices $n - 3$ and $n - 2$ are left. The complex is exact, so $D_{n-2}$ is an isomorphism. Turn the decomposition upside down. Relative to $V'$ it has handles of the indices $2$ and $3$ only. Since $W$ is simply connected, it is orientable (@prop:pdual-orientation-cover, applied to the interior of $W$). By @eq:hndl-dual-matrix the matrix $D_3^*$ is the transpose of $D_{n-2}$ up to a sign, so it is an isomorphism too. Now $V'$ is simply connected, and $2 \leq n - 4$. So Step 2 works for $V'$ in the place of $V$ with $\lambda = 2$. It removes all handles of index $2$. Then $D_3^*$ is an isomorphism onto $0$, and there are no handles of index $3$ left.

*Step 4. The cylinder.* A decomposition without handles is a diffeomorphism $\Psi \colon W \to V' \times [0, 1]$ with $\Psi(x) = (x, 0)$ on $V'$. It maps $V$ to $V' \times 1$ by a diffeomorphism $x \mapsto (\psi(x), 1)$. So $W \to V \times [0, 1]$, $\Psi^{-1}(y, t) \mapsto (\psi^{-1}(y), 1 - t)$, is a diffeomorphism that maps $x \in V$ to $(x, 0)$.
:::

For $n = 6$ the indices are $2$, $3$ and $4$. Step 2 removes the 2-handles together with as many 3-handles. The other 3-handles and the 4-handles are, seen from $V'$, handles of index $3$ and $2$. Here $\lambda + 1 = n - 3$, the last case that is allowed. For $n = 5$ there are only the indices $2$ and $3$, and $2 + 1 \leq n - 3$ is false.

::: check chk:hcob-matrix
1. Which move of handles belongs to the matrix $\begin{pmatrix} 1 & 0 \\ -3 & 1 \end{pmatrix}$ in the place of $P$?
2. Why is the matrix $P$ in Step 2 of the proof invertible over $\mathbb{Z}$?
3. In Step 2 the new matrix after a cancellation can have entries that are not $0$ or $1$. Why is this no problem?
4. Where does the proof use that $V'$ is simply connected?
:::
