---
title: Splitting fields
---

Over an algebraic closure each central simple algebra becomes a matrix ring (@prop:csa-dimension-square). A smaller field often does the same. This section finds such fields for $\mathbb{H}$ and for each central division algebra.

## The definition

::: definition def:csa-splitting-field (Splitting field of an algebra)
Let $A$ be central simple over $k$ of degree $n$. A field $K \supseteq k$ splits $A$ when $A \otimes K \cong M_n(K)$ as algebras over $K$. Such a field is a **splitting field of an algebra** $A$.
:::

An algebraic closure $\bar k$ splits each $A$, by @prop:csa-dimension-square. The field $k$ splits $A$ exactly when $A \cong M_n(k)$, that is, when $[A] = 1$ in $\operatorname{Br}(k)$. If $K$ splits $A$ and $L \supseteq K$ is a larger field, then $L$ splits $A$, since $M_n(K) \otimes_K L \cong M_n(L)$.

## The quaternions over the complex numbers

In this subsection $\mathrm{i}$ denotes the complex number with $\mathrm{i}^2 = -1$, and $i$, $j$ are the quaternions.

::: proposition prop:csa-h-tensor-c (The quaternions over the complex numbers)
Let
$$ I = \begin{bmatrix} \mathrm{i} & 0 \\ 0 & -\mathrm{i} \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}, \qquad IJ = \begin{bmatrix} 0 & \mathrm{i} \\ \mathrm{i} & 0 \end{bmatrix} . $$
There is an isomorphism of $\mathbb{C}$-algebras $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$ with $i \otimes 1 \mapsto I$, $j \otimes 1 \mapsto J$ and $1 \otimes z \mapsto z \cdot 1$. So $\mathbb{C}$ splits $\mathbb{H}$.
:::

::: proof
Here $I^2 = J^2 = -1$, and $JI = \begin{bmatrix} 0 & -\mathrm{i} \\ -\mathrm{i} & 0 \end{bmatrix} = -IJ$. So @lem:csa-quaternion-maps gives a homomorphism of $\mathbb{R}$-algebras $f : \mathbb{H} \to M_2(\mathbb{C})$ with $f(i) = I$ and $f(j) = J$. The scalar matrices $g(z) = z \cdot 1$ commute with each $f(x)$, so @lem:csa-commuting gives $h : \mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$, and $h$ is $\mathbb{C}$-linear. The domain is simple by @thm:csa-tensor, so $h$ is injective. Both sides have dimension $8$ over $\mathbb{R}$.
:::

These are the matrices $\begin{bmatrix} z & w \\ -\bar w & \bar z \end{bmatrix}$ of @sec:rng-examples, with $i$ at $z = \mathrm{i}$, $w = 0$ and $j$ at $z = 0$, $w = 1$. @exr:tnsm-quaternions builds the same kind of isomorphism by hand, with another matrix for $j$. @fig:csa-splitting shows the basis.

::: figure fig:csa-splitting {fig=a6-csa-splitting width=0.95}
The images of the basis $1, i, j, ij$ of $\mathbb{H}$ under $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \cong M_2(\mathbb{C})$. The four matrices are linearly independent over $\mathbb{C}$, so they are a basis of $M_2(\mathbb{C})$. Each squares to $\pm 1$, as the table of $(-1, -1)_{\mathbb{R}}$ asks.
:::

Under this isomorphism, $(x_0 + x_1 i) \otimes z$ goes to $z \operatorname{diag}(x_0 + x_1\mathrm{i},\ x_0 - x_1\mathrm{i})$. So the subalgebra $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ goes to the diagonal matrices, which matches @prop:tnsm-cc. By @lem:csa-centralizer-tensor its centralizer is $C_{\mathbb{H}}(\mathbb{C}) \otimes_{\mathbb{R}} \mathbb{C} = \mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$, as @sec:csa-centralizer found by hand.

## Maximal subfields split

The field $\mathbb{C}$ is a maximal subfield of $\mathbb{H}$. This is the general case.

::: proposition prop:csa-subfield-splits (A maximal subfield splits)
Let $A$ be central simple over $k$ of degree $n$, and let $K \subseteq A$ be a subfield with $[K : k] = n$. Then $K$ splits $A$. In particular, each maximal subfield of a central division algebra $D$ splits $D$.
:::

::: proof
Let $K$ act on $A$ from the right, $x \cdot c = xc$. This makes $A$ a vector space over $K$ of dimension $n^2/n = n$, so $\operatorname{End}_K(A) \cong M_n(K)$. For $a \in A$ and $c \in K$, the maps $x \mapsto ax$ and $x \mapsto xc$ are $K$-linear, since $K$ is commutative, and they commute. By @lem:csa-commuting there is a homomorphism $h : A \otimes K \to \operatorname{End}_K(A)$ with $h(a \otimes c)(x) = axc$, and it is $K$-linear. The domain is simple by @thm:csa-tensor, so $h$ is injective. Both sides have dimension $n^3$ over $k$. The last sentence follows from @prop:csa-maximal-subfield.
:::

In $(a, b)_k$ with $a$ not a square, $K = k + ki$ is a subfield with $i^2 = a$, so $K \cong k(\sqrt a)$, and $K$ splits $(a, b)_k$. For $\mathbb{H}$ this gives @prop:csa-h-tensor-c again, with $K = \mathbb{R} + \mathbb{R}i$. By @prop:csa-maximal-subfield, a central division algebra of degree $n$ is split by a field of degree $n$. Each class in $\operatorname{Br}(k)$ is thus split by some field of finite degree over $k$.

## Algebras over the rational numbers

For $k = \mathbb{Q}$ there are many quaternion algebras, and the question of splitting becomes arithmetic. The following theorem of Albert, Brauer, Hasse and Noether [@brauerhassenoether1932] is stated without proof. It uses the fields $\mathbb{Q}_p$ of $p$-adic numbers, which this volume does not build.

::: theorem thm:csa-abhn (The theorem of Albert, Brauer, Hasse and Noether)
Let $A$ be central simple over $\mathbb{Q}$ of degree $n$.

1. $A \cong M_n(\mathbb{Q})$ exactly when $\mathbb{R}$ splits $A$ and $\mathbb{Q}_p$ splits $A$ for each prime $p$.
2. If $A$ is a division algebra, then $A$ contains a maximal subfield $K$ with $K/\mathbb{Q}$ Galois with a cyclic group.
:::

Part 2 says that each central division algebra over $\mathbb{Q}$ is a cyclic algebra, a crossed product of @sec:csa-link-a5. The same holds over each finite extension of $\mathbb{Q}$. For the rational quaternions $(-1, -1)_{\mathbb{Q}}$, the field $\mathbb{R}$ does not split it, since $\mathbb{H}$ is a division ring. Neither does $\mathbb{Q}_2$. Each $\mathbb{Q}_p$ with $p$ odd splits it. The count of fields that do not split it, here two, is always even for a quaternion algebra over $\mathbb{Q}$.

::: check chk:csa-splitting
1. Name a field of degree $2$ over $\mathbb{Q}$ that splits $(-1, -1)_{\mathbb{Q}}$.
2. Does $\mathbb{R}$ split $(2, 3)_{\mathbb{Q}}$?
3. Find the matrix of $1 + i + j + ij$ under the isomorphism of @prop:csa-h-tensor-c.
:::
