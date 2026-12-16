---
title: Stacked bases
---

A subspace $W$ of $F^n$ has a basis that extends to a basis of $F^n$. A submodule of $R^n$ need not: the basis $2$ of $2\mathbb{Z}$ does not extend to a basis of $\mathbb{Z}$. The Smith normal form gives the best that is true. The bases of $R^n$ and of the submodule can be chosen so that each vector of the second is a multiple of a vector of the first.

::: definition def:snf-stacked (Stacked bases)
Let $N$ be a submodule of $R^n$. A basis $e_1, \dots, e_n$ of $R^n$ and nonzero elements $d_1, \dots, d_r$ of $R$, with $r \leq n$, form **stacked bases** for $N \subseteq R^n$ when $d_1 \mid d_2 \mid \dots \mid d_r$ and $d_1 e_1, \dots, d_r e_r$ is a basis of $N$.
:::

::: proposition prop:snf-stacked (Stacked bases exist)
Let $R$ be a principal ideal domain. Every submodule $N$ of $R^n$ has stacked bases.
:::

::: proof
By @thm:snf-submodule-free, $N$ has a basis $c_1, \dots, c_r$ with $r \leq n$. Let $A$ be the $n \times r$ matrix with the columns $c_j$. By @thm:snf-smith there are invertible $P$ and $Q$ with $PAQ = D$ in Smith normal form.

Let $e_1, \dots, e_n$ be the columns of $P^{-1}$. They form a basis of $R^n$, since $v \mapsto P^{-1}v$ is an automorphism of $R^n$ that sends the standard basis to them. The columns of $AQ$ span $N$, since $Q$ is invertible. They are also independent: if $AQv = 0$, then $Qv = 0$, since the columns of $A$ are independent, and so $v = 0$. So the columns of $AQ = P^{-1}D$ form a basis of $N$. Column $j$ of $D$ is $d_j$ times the $j$-th standard basis vector, so column $j$ of $P^{-1}D$ is $d_j e_j$. A basis contains no zero vector, so $d_1, \dots, d_r$ are all nonzero, and they divide one another in turn since $D$ is in Smith normal form.
:::

In the stacked bases the inclusion $N \to R^n$ has the matrix $D$: it sends the $j$-th basis vector of $N$ to $d_j e_j$. A choice of bases on both sides makes the inclusion diagonal. This is the form in which A2 states the theorem for subspaces, with all $d_j = 1$.

::: example ex:snf-stacked (Stacked bases in the plane)
Let $N \subseteq \mathbb{Z}^2$ be spanned by $(4, 2)$ and $(2, 4)$. The matrix $A = \begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix}$ has the Smith normal form $\operatorname{diag}(2, 6)$: the entries have gcd $2$, and $\det A = 12$. A run of @alg:snf-smith swaps the columns, subtracts $2$ times row $1$ from row $2$, and clears row $1$. Before the last change of sign it has
$$ P = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 \\ 0 & -6 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} . $$
So $e_1 = (1, 2)$ and $e_2 = (0, 1)$ is a basis of $\mathbb{Z}^2$, and $2e_1 = (2, 4)$ and $-6e_2$ is a basis of $N$. So is $2e_1, 6e_2$, with $6e_2 = (0, 6)$. Indeed $(4, 2) = 2 \cdot (2, 4) - (0, 6)$. @fig:snf-stacked shows the old bases and the stacked ones. Both parallelograms of $N$ have area $12$, the index of $N$ in $\mathbb{Z}^2$, and $\mathbb{Z}^2 / N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6$.
:::

::: figure fig:snf-stacked {fig=a4-snf-stacked width=0.85}
Stacked bases for the sublattice $N$ spanned by $(4, 2)$ and $(2, 4)$. The large dots are the points of $N$. Left: the standard basis of $\mathbb{Z}^2$ and the given basis of $N$, with its parallelogram. Right: the basis $e_1 = (1, 2)$, $e_2 = (0, 1)$ of $\mathbb{Z}^2$ and the basis $2e_1$, $6e_2$ of $N$. Each vector of the second basis is a multiple of a vector of the first.
:::

The bases are not unique. In the example, $e_1$ and $e_2 + e_1 = (1, 3)$ also work, with $2e_1$ and $6(e_2 + e_1)$ as the basis of $N$, since $6e_1 = 3 \cdot 2e_1$ lies in $N$. The elements $d_j$ are unique up to units, as @sec:snf-uniqueness shows, since they are determined by the module $R^n / N$.

::: corollary cor:snf-quotient-of-stacked (The quotient by a stacked submodule)
If $e_1, \dots, e_n$ and $d_1, \dots, d_r$ are stacked bases for $N \subseteq R^n$, then
$$ R^n / N \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} . $$
:::

::: proof
The map $\varphi: R^n \to R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r}$ with
$$ \varphi(a_1 e_1 + \dots + a_n e_n) = (a_1 + (d_1), \dots, a_r + (d_r), a_{r+1}, \dots, a_n) $$
is well defined, since the $e_i$ form a basis, and it is an onto homomorphism. Its kernel consists of the $\sum a_i e_i$ with $d_i \mid a_i$ for $i \leq r$ and $a_i = 0$ for $i > r$. These are the combinations of $d_1 e_1, \dots, d_r e_r$, which is $N$. The first isomorphism theorem (@thm:modh-isomorphism-theorems) gives the result.
:::

Over $\mathbb{Z}$ with $r = n$, the quotient has $|d_1 d_2 \cdots d_n|$ elements, and this is $|\det A|$ for any matrix $A$ whose columns form a basis of $N$, by @prop:snf-minors. This is @prop:fab-index-det of A3.

::: check chk:snf-stacked
1. Let $N \subseteq \mathbb{Z}^2$ be spanned by $(2, 0)$ and $(0, 3)$. Show that $e_1 = (2, 3)$, $e_2 = (1, 1)$ with $d_1 = 1$, $d_2 = 6$ are stacked bases for $N$.
2. Find stacked bases for $N = 2\mathbb{Z}^2$. Which bases of $\mathbb{Z}^2$ can serve as $e_1, e_2$?
3. For a submodule $N \subseteq \mathbb{Z}^n$ of rank $n$, show that $|\mathbb{Z}^n / N| = |d_1 \cdots d_n|$.
:::
