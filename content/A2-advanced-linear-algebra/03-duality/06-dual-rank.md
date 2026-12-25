---
title: Rank without coordinates
---

A1 proved that the row space and the column space of a matrix have the same dimension (@thm:row-rank-column-rank). The proof counted pivots in the reduced row echelon form. The statement is about $A$ and $A^{\mathsf T}$, and @thm:dual-map-matrix says that $A^{\mathsf T}$ is the matrix of the dual map. So the theorem should be a statement about $T$ and $T'$. This section proves it in that form, with no row reduction.

## The rank of the dual map

::: theorem thm:dual-map-rank (A map and its dual have the same rank)
Let $V$ and $W$ be finite-dimensional, and let $T \colon V \to W$ be linear. Then
$$ \operatorname{im} T' = (\ker T)^0 \qquad \text{and} \qquad \operatorname{rank} T' = \operatorname{rank} T . $$ {#eq:dual-rank}
:::

::: proof
By @prop:dual-map-kernel, $\ker T' = (\operatorname{im} T)^0$. By rank-nullity for $T'$ and @thm:dual-annihilator-dimension for $\operatorname{im} T$ inside $W$,
$$ \operatorname{rank} T' = \dim W^{*} - \dim (\operatorname{im} T)^0 = \dim W - (\dim W - \operatorname{rank} T) = \operatorname{rank} T . $$
For the image: if $\psi$ is in $W^{*}$ and $v$ is in $\ker T$, then $T'(\psi)(v) = \psi(Tv) = 0$. So $\operatorname{im} T' \subseteq (\ker T)^0$. By rank-nullity for $T$ and @eq:dual-annihilator-dimension, $\dim (\ker T)^0 = \dim V - \dim \ker T = \operatorname{rank} T$. This equals $\operatorname{rank} T'$, so the two subspaces are equal.
:::

::: lean thm:dual-map-rank
:::

Now apply this to a matrix. Let $A$ be an $m \times n$ matrix over a field $F$, and let $T \colon F^n \to F^m$ be $Tx = Ax$. The rank of $T$ is the dimension of the column space of $A$. By @thm:dual-map-matrix the matrix of $T'$ in the dual standard bases is $A^{\mathsf T}$, so the rank of $T'$ is the dimension of the column space of $A^{\mathsf T}$, which is the row space of $A$.

::: corollary cor:dual-row-rank (Row rank equals column rank)
For each matrix $A$ over a field, the row space and the column space have the same dimension.
:::

::: lean cor:dual-row-rank
:::

The proof uses no echelon form and no pivots. It uses that a subspace and its annihilator have complementary dimensions, and that $T'$ kills exactly the functionals that vanish on the image of $T$. The rest is rank-nullity.

## Rows are functionals

@eq:dual-rank also says which functionals are combinations of the rows. Row $i$ of $A$ is the functional $x \mapsto (Ax)_i$, which is $T'(e_i^{*})$ for the $i$-th coordinate functional $e_i^{*}$ on $F^m$. So the row space of $A$, read as a space of functionals, is the image of $T'$. The theorem says that it is $(\ker A)^0$: a functional is a combination of the rows exactly when it is zero on the null space.

::: example ex:dual-rank-example (A matrix of rank 1)
Let
$$ A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \end{pmatrix} . $$
The null space is the plane $x + 2y + z = 0$ in $\mathbb{R}^3$, of dimension 2. Its annihilator has dimension $3 - 2 = 1$, and it is spanned by the functional $x + 2y + z$. The rows $(1, 2, 1)$ and $(2, 4, 2)$ span the same line. Both ranks are 1.
:::

In $\mathbb{R}^n$, A1, Chapter 10 phrased this fact as "the row space and the null space are orthogonal complements". The version here needs no dot product, so it holds over every field. Over $\mathbb{F}_2$ the orthogonal complement can meet the space itself, as in @pit:dual-annihilator-not-complement, but the annihilator statement stays true.

::: remark rem:dual-rank-infinite (Infinite dimension)
@prop:dual-map-kernel holds in any dimension. With the existence of bases, so does $\operatorname{im} T' = (\ker T)^0$: a functional zero on $\ker T$ factors through $V/\ker T \cong \operatorname{im} T$, and a functional on the subspace $\operatorname{im} T$ extends to $W$ by extending a basis. The rank, a cardinal, needs more care, and we do not use it.
:::

::: check chk:dual-rank
1. A $4 \times 6$ matrix has a null space of dimension 3. What is the dimension of its row space, and of the null space of $A^{\mathsf T}$?
2. Is the functional $x - y$ a combination of the rows of $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}$? Use the null space to decide.
3. Let $T \colon V \to W$ be onto, with $V$ and $W$ finite-dimensional. What is $\ker T'$?
:::
