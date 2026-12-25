---
title: Splitting fields
---

Over an algebraic closure each central simple algebra becomes a matrix ring (@prop:csa-dimension-square). A smaller field often does the same. This section finds such fields for $\mathbb{H}$ and for each central division algebra.

## The definition

::: definition def:csa-splitting-field (Splitting field of an algebra)
Let $A$ be central simple over $k$ of degree $n$. A field $K \supseteq k$ splits $A$ when $A \otimes K \cong M_n(K)$ as algebras over $K$. Such a field is a **splitting field of an algebra** $A$.
:::

::: lean def:csa-splitting-field
:::

An algebraic closure $\bar k$ splits each $A$, by @prop:csa-dimension-square. The field $k$ splits $A$ exactly when $A \cong M_n(k)$, that is, when $[A] = 1$ in $\operatorname{Br}(k)$. If $K$ splits $A$ and $L \supseteq K$ is a larger field, then $L$ splits $A$, since $A \otimes_k L \cong (A \otimes_k K) \otimes_K L \cong M_n(K) \otimes_K L \cong M_n(L)$.

## The quaternions over the complex numbers

In this subsection $\mathrm{i}$ denotes the complex number with $\mathrm{i}^2 = -1$, and $i$, $j$ are the quaternions.

::: proposition prop:csa-h-tensor-c (The quaternions over the complex numbers) {lean="none: the isomorphism needs explicit complex matrices and a dimension count, a long computation that is not in Lean yet"}
Let
$$ I = \begin{bmatrix} \mathrm{i} & 0 \\ 0 & -\mathrm{i} \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}, \qquad IJ = \begin{bmatrix} 0 & \mathrm{i} \\ \mathrm{i} & 0 \end{bmatrix} . $$
There is an isomorphism of $\mathbb{C}$-algebras $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$ with $i \otimes 1 \mapsto I$, $j \otimes 1 \mapsto J$ and $1 \otimes z \mapsto z \cdot 1$. So $\mathbb{C}$ splits $\mathbb{H}$.
:::

::: proof
Here $I^2 = J^2 = -1$, and $JI = \begin{bmatrix} 0 & -\mathrm{i} \\ -\mathrm{i} & 0 \end{bmatrix} = -IJ$. So @lem:csa-quaternion-maps gives a homomorphism of $\mathbb{R}$-algebras $f : \mathbb{H} \to M_2(\mathbb{C})$ with $f(i) = I$ and $f(j) = J$. The scalar matrices $g(z) = z \cdot 1$ commute with each $f(x)$, so @lem:csa-commuting gives $h : \mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$, and $h$ is $\mathbb{C}$-linear. The domain is simple by @thm:csa-tensor, so $h$ is injective. Both sides have dimension $8$ over $\mathbb{R}$.
:::

These are the matrices $\begin{bmatrix} z & w \\ -\bar w & \bar z \end{bmatrix}$ of @sec:rng-examples. @fig:csa-splitting shows the basis.

::: figure fig:csa-splitting {fig=a6-csa-splitting width=0.95}
The images of the basis $1, i, j, ij$ of $\mathbb{H}$ under $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \cong M_2(\mathbb{C})$. The four matrices are linearly independent over $\mathbb{C}$, so they are a basis of $M_2(\mathbb{C})$. Each squares to $\pm 1$, as the table of $(-1, -1)_{\mathbb{R}}$ asks.
:::

## Maximal subfields split

The field $\mathbb{C}$ is a maximal subfield of $\mathbb{H}$. This is the general case.

::: proposition prop:csa-subfield-splits (A maximal subfield splits) {lean="none: the proof rests on the double centralizer theorem, which is not in Lean yet"}
Let $A$ be central simple over $k$ of degree $n$, and let $K \subseteq A$ be a subfield with $[K : k] = n$. Then $K$ splits $A$. In particular, each maximal subfield of a central division algebra $D$ splits $D$.
:::

::: proof
Let $K$ act on $A$ from the right, $x \cdot c = xc$. This makes $A$ a vector space over $K$ of dimension $n^2/n = n$, so $\operatorname{End}_K(A) \cong M_n(K)$. For $a \in A$ and $c \in K$, the maps $x \mapsto ax$ and $x \mapsto xc$ are $K$-linear, since $K$ is commutative, and they commute. By @lem:csa-commuting there is a homomorphism $h : A \otimes K \to \operatorname{End}_K(A)$ with $h(a \otimes c)(x) = axc$, and it is $K$-linear. The domain is simple by @thm:csa-tensor, so $h$ is injective. Both sides have dimension $n^3$ over $k$. The last sentence follows from @prop:csa-maximal-subfield.
:::

For example, if $a$ is not a square, then $k(\sqrt a) \cong k + ki$ splits $(a, b)_k$. Each class in $\operatorname{Br}(k)$ is split by a field of finite degree over $k$, a maximal subfield of its division algebra. Over a finite extension of $\mathbb{Q}$ more is true. By the theorem of Albert, Brauer, Hasse and Noether [@brauerhassenoether1932], each central division algebra is cyclic. So it has a maximal subfield that is a Galois extension with cyclic Galois group.

::: check chk:csa-splitting
1. Name a field of degree $2$ over $\mathbb{Q}$ that splits $(-1, -1)_{\mathbb{Q}}$.
2. Does $\mathbb{R}$ split $(2, 3)_{\mathbb{Q}}$?
3. Find the matrix of $1 + i + j + ij$ under the isomorphism of @prop:csa-h-tensor-c.
:::
