---
title: Column orthogonality
---

## The second orthogonality relation

The rows of the table are orthonormal for the inner product of Chapter 3, which weights each class by its size. Written out with the classes $C_1, \dots, C_r$ and $g_k \in C_k$, @thm:chor-orthogonality says
$$ \sum_{k=1}^{r} |C_k|\,\chi_i(g_k)\overline{\chi_j(g_k)} = |G|\,\delta_{ij} . $$
The columns satisfy a relation of the same kind with no weights at all, the **column orthogonality relation**.

::: theorem thm:ctab-column-orthogonality (Column orthogonality) {lean="none: the proof needs that the irreducible characters form a basis of the class functions, which Mathlib does not have, and is left to a later pass"}
Let $g, h \in G$. Then
$$ \sum_{\chi \in \operatorname{Irr}(G)} \chi(g)\overline{\chi(h)} = \begin{cases} |C_G(g)| & \text{if } h \text{ is conjugate to } g, \\ 0 & \text{otherwise.} \end{cases} $$
:::

::: proof
Let $X$ be the table, let $D$ be the diagonal matrix with the entries $|C_1|, \dots, |C_r|$, and let $X^*$ be the conjugate transpose of $X$. The row relation above says $XDX^* = |G|I$. So $X$ is invertible, and $|G|^{-1}DX^*$ is a right inverse of $X$. A right inverse of a square matrix is also a left inverse, so $DX^*X = |G|I$. The entry $(k, l)$ of this equation reads
$$ |C_k|\sum_{i=1}^{r}\overline{\chi_i(g_k)}\chi_i(g_l) = |G|\,\delta_{kl} . $$
By @prop:act-class-size, $|G|/|C_k| = |C_G(g_k)|$. Take $g = g_l$ and $h = g_k$. Since both sides depend only on the classes of $g$ and $h$, this proves the theorem.
:::

The proof has a shorter form. Let $U$ be the $r \times r$ matrix with the entries
$$ U_{\chi C} = \chi(g_C)\sqrt{|C|/|G|} , $$
with one row for each $\chi \in \operatorname{Irr}(G)$ and one column for each class $C$. The row relation says $UU^* = I$, and the column relation says $U^*U = I$. For a square matrix, each of these implies the other. So the weighted table $U$ is a unitary matrix. @exr:ctab-column-proof gives a second proof, through the basis of class functions.

## Centralizers from the columns

Take $h = g$. Then the theorem says that the squares $|\chi(g)|^2$ down the column of $g$ add up to $|C_G(g)|$. So the table gives the order of each centralizer, and with it the size $|G|/|C_G(g)|$ of each class. The first column gives $|C_G(1)| = |G| = \sum_\chi \chi(1)^2$, the formula of @cor:chor-sum-squares. @fig:ctab-columns does this for $S_4$.

::: figure fig:ctab-columns {fig=a8-ctab-columns width=0.95}
Column orthogonality for $S_4$. The sums of the squares down the five columns are $24, 4, 8, 3, 4$, and they equal $24/|C|$, the orders of the centralizers. The two columns joined by the bracket have the sum of products $0$. At the right, the weighted table $U$ is unitary.
:::

The column of $(1\ 2)$ gives $1 + 1 + 0 + 1 + 1 = 4$. The centralizer of $(1\ 2)$ is $\{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$, and its class has $24/4 = 6$ elements. The column of $(1\ 2)(3\ 4)$ gives $1 + 1 + 4 + 1 + 1 = 8$, and its centralizer is a dihedral group of order $8$. The column of $(1\ 2\ 3)$ gives $3$, and the centralizer is $\langle (1\ 2\ 3) \rangle$.

Different columns are orthogonal. For $(1\ 2)$ and $(1\ 2\ 3\ 4)$ the sum is $1 \cdot 1 + (-1)(-1) + 0 \cdot 0 + 1 \cdot (-1) + (-1) \cdot 1 = 0$. Two consequences are worth stating.

- The columns of different classes are different, since they are orthogonal and not $0$. So the table tells the classes apart.
- The column of $g^{-1}$ is the complex conjugate of the column of $g$, by @prop:chor-basic. So $g$ is conjugate to $g^{-1}$ exactly when its column is real.

The second point shows that each element of $S_4$ is conjugate to its inverse, which we saw directly in Section 4.1. In $A_4$ the column of $(1\ 2\ 3)$ is not real, so $(1\ 2\ 3)$ is not conjugate to $(1\ 3\ 2)$ in $A_4$.

## Finishing a table

Suppose that all rows but one are known. Call the missing character $\psi$. Its degree comes from the first column, since $\psi(1)^2 = |G| - \sum_{\chi \ne \psi}\chi(1)^2$. For $g \ne 1$, the columns of $1$ and $g$ are orthogonal, which gives
$$ \psi(g) = -\frac{1}{\psi(1)}\sum_{\chi \ne \psi}\chi(1)\chi(g) . $$
This is the step that gave $\chi_2$ in Section 4.1. When two or more rows are missing, the columns still give the values $\sum \chi(g)\overline{\chi(h)}$ over the missing rows, and these often leave only a few choices. @exr:ctab-s3-last-row asks for the last row of $S_3$ in this way.

The formula does not prove that the missing row is a character. It only says that if the other rows are irreducible characters and the table has one more row, then that row is $\psi$. The number of rows is the number of classes, so we always know how many rows are missing.

::: check chk:ctab-columns
1. Use the column of $(1\ 2\ 3\ 4)$ to find the order of its centralizer in $S_4$, and name the centralizer.
2. Show that a finite group is abelian exactly when every irreducible character has the degree $1$, using the first column.
3. A group of order $8$ has five classes. What are the degrees of its irreducible characters?
:::
