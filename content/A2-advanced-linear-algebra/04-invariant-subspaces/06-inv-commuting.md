---
title: Commuting operators
---

Two operators $S$ and $T$ on $V$ commute when $ST = TS$. Polynomials in one operator commute, and in quantum mechanics two quantities can be measured together exactly when their operators commute. This section shows that commuting operators share invariant subspaces, and then share eigenvectors and triangular bases.

::: proposition prop:inv-commuting-eigenspaces (Commuting operators keep each other's subspaces)
Let $ST = TS$. Then $\ker S$, $\operatorname{im} S$ and each eigenspace of $S$ are invariant under $T$.
:::

::: proof
If $Su = 0$, then $S(Tu) = T(Su) = T0 = 0$, so $Tu$ is in $\ker S$. If $v = Sx$, then $Tv = TSx = S(Tx)$ is in $\operatorname{im} S$. The eigenspace of $S$ for $\lambda$ is $\ker(S - \lambda I)$, and $S - \lambda I$ commutes with $T$. So the first part applies to it.
:::

::: lean prop:inv-commuting-eigenspaces
:::

@fig:inv-commuting-eigenspaces shows an example: an eigenspace of $A$ that is a plane, carried into itself by a matrix $B$ with $AB = BA$.

::: figure fig:inv-commuting-eigenspaces {fig=a2-inv-commuting-eigenspaces width=0.6}
$A = \operatorname{diag}(1, 1, 2)$ has the eigenspace $E$, the plane $z = 0$, for the eigenvalue $1$. A matrix $B$ that commutes with $A$ maps each vector $u$ of $E$ to a vector $Bu$ of $E$. Here $B$ turns the plane by $60^\circ$ and stretches the $z$-axis by $\tfrac{3}{2}$.
:::

::: proposition prop:inv-common-eigenvector (A common eigenvector) {lean="none: Mathlib has the joint generalized eigenspaces of commuting operators, but not a common eigenvector of two commuting operators with split characteristic polynomials"}
Let $V \neq \{0\}$ be finite-dimensional over $F$, and let $S$ and $T$ be commuting operators on $V$ whose characteristic polynomials split over $F$. Then $S$ and $T$ have a common eigenvector. Over $\mathbb{C}$ this holds for each pair of commuting operators.
:::

::: proof
The characteristic polynomial of $S$ has a root $\lambda$ in $F$, so the eigenspace $E$ of $S$ for $\lambda$ is not $\{0\}$. By @prop:inv-commuting-eigenspaces it is invariant under $T$. By @cor:inv-charpoly-factors the characteristic polynomial of $T|_E$ divides that of $T$, so it splits, and $T|_E$ has an eigenvector $v$ in $E$. Then $Tv = \mu v$, and $Sv = \lambda v$ because $v$ is in $E$.
:::

::: proposition prop:inv-simultaneous-triangular (Simultaneous triangularization) {lean="none: the statement uses triangularizable operators, which Mathlib does not have"}
Let $S$ and $T$ be commuting operators on a space $V$ with $1 \leq \dim V < \infty$, and let their characteristic polynomials split over $F$. Then one basis of $V$ gives upper triangular matrices to both $S$ and $T$.
:::

::: proof
Follow the proof of @thm:inv-triangularization, with a common eigenvector $v_1$ from @prop:inv-common-eigenvector. The line $U = \operatorname{span}(v_1)$ is invariant under both. The quotient operators commute, because $(S/U)(T/U)(v + U) = STv + U = TSv + U = (T/U)(S/U)(v + U)$. Their characteristic polynomials split, by @cor:inv-charpoly-factors. So by induction one basis $c_2, \dots, c_n$ of $V/U$ makes both triangular. Lift it to $v_2, \dots, v_n$ as in that proof.
:::

For diagonalizable operators we can say more. First, the restriction keeps diagonalizability.

::: lemma lem:inv-restriction-diagonalizable (Restrictions of diagonalizable operators) {lean="none: Mathlib has the restriction of a semisimple operator, but no diagonalizable operators in the sense of a basis of eigenvectors"}
Let $T$ be diagonalizable on a finite-dimensional $V$, and let $U$ be invariant under $T$. Then $T|_U$ is diagonalizable.
:::

::: proof
Let $\mu_1, \dots, \mu_r$ be the distinct eigenvalues of $T$, with eigenspaces $E_1, \dots, E_r$, so $V = E_1 \oplus \dots \oplus E_r$ by @ex:inv-eigenspace-sum. Take $u$ in $U$ and write $u = x_1 + \dots + x_r$ with $x_l$ in $E_l$. Fix $i$, and apply the product of the operators $T - \mu_l I$ over all $l \neq i$. This product maps $x_l$ to $0$ for $l \neq i$, and maps $x_i$ to $c_i x_i$, where $c_i$ is the product of the numbers $\mu_i - \mu_l$ over $l \neq i$. So the image of $u$ is $c_i x_i$. The subspace $U$ is invariant under each $T - \mu_l I$ by @prop:inv-sum-intersection, so also under their product, and $c_i x_i$ is in $U$. Since $c_i \neq 0$, $x_i$ is in $U$. Thus $U = (U \cap E_1) + \dots + (U \cap E_r)$, and this sum is direct by test 2 of @thm:inv-direct-sum-many. A basis of each $U \cap E_l$ consists of eigenvectors, and these bases joined form a basis of $U$ of eigenvectors of $T|_U$.
:::

::: theorem thm:inv-simultaneous-diagonal (Simultaneous diagonalization) {lean="none: Mathlib has no diagonalizable operators in the sense of a basis of eigenvectors, so no common basis of eigenvectors of two of them"}
Let $S$ and $T$ be diagonalizable operators on a finite-dimensional space $V$. One basis of $V$ consists of eigenvectors of both $S$ and $T$ exactly when $ST = TS$.
:::

::: proof
If one basis gives diagonal matrices to both, these matrices commute, so $ST = TS$. Now let $ST = TS$, and let $V = E_1 \oplus \dots \oplus E_r$ be the splitting into the eigenspaces of $S$. Each $E_l$ is invariant under $T$ by @prop:inv-commuting-eigenspaces. By @lem:inv-restriction-diagonalizable, $E_l$ has a basis of eigenvectors of $T$. Each of them is also an eigenvector of $S$, because it lies in $E_l$. By test 5 of @thm:inv-direct-sum-many, these bases joined form a basis of $V$.
:::

::: example ex:inv-commuting-pair (Two commuting matrices)
Let $S = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $T = \begin{bmatrix} a & b \\ b & a \end{bmatrix}$. Both products $ST$ and $TS$ are $\begin{bmatrix} b & a \\ a & b \end{bmatrix}$. The eigenvectors $(1, 1)$ and $(1, -1)$ of $S$, with eigenvalues $1$ and $-1$, are also eigenvectors of $T$, with eigenvalues $a + b$ and $a - b$.
:::

::: pitfall pit:inv-not-every-eigenvector (A common eigenvector, not every eigenvector)
If $ST = TS$, an eigenvector of $S$ need not be an eigenvector of $T$. The identity $I$ commutes with each $T$, and each nonzero vector is an eigenvector of $I$. The propositions give one common eigenvector, or one common basis, not more. The proof of @thm:inv-simultaneous-diagonal must choose the basis inside each eigenspace of $S$ with care.
:::

The results extend to any family of operators that commute in pairs (@exr:inv-common-eigenvector-family). Chapter 9 adds an inner product and makes the common basis orthonormal.

::: check chk:inv-commuting
Which $2 \times 2$ matrices $T$ commute with $S = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$? Use @prop:inv-commuting-eigenspaces.
:::
