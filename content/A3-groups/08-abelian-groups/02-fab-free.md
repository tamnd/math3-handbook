---
title: Free abelian groups
---

The vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$ generate $\mathbb{Z}^2$, and they do more: each element of $\mathbb{Z}^2$ is a combination $x e_1 + y e_2$ in exactly one way. The vectors $u = (2, 1)$ and $v = (3, 2)$ do the same. To write $(x, y) = a u + b v$ we solve $2a + 3b = x$ and $a + 2b = y$, and get
$$ a = 2x - 3y, \qquad b = 2y - x , $$
which are integers for all integers $x$ and $y$. The vectors $(2, 1)$ and $(1, 3)$ do not generate $\mathbb{Z}^2$. The same computation gives $a = (3x - y)/5$ and $b = (2y - x)/5$, which are not integers for $(x, y) = (1, 0)$. @fig:fab-lattice-bases shows the three pairs. The parallelogram of a pair that generates $\mathbb{Z}^2$ has area 1 and holds no other point of the grid. The parallelogram of $(2, 1)$ and $(1, 3)$ has area 5 and holds four more points.

::: figure fig:fab-lattice-bases {fig=a3-fab-lattice-bases width=1.0}
Three pairs of vectors in $\mathbb{Z}^2$ and the parallelograms that they span. (a) The standard basis. (b) The vectors $(2, 1)$ and $(3, 2)$ form another basis of $\mathbb{Z}^2$; their parallelogram has area 1. (c) The vectors $(2, 1)$ and $(1, 3)$ span a sublattice of index 5; the four points inside their parallelogram are not integer combinations of them.
:::

## Bases

::: definition def:fab-free-abelian (Free abelian group)
A *basis* of an abelian group $F$ is a list $f_1, \dots, f_n$ of elements of $F$ such that every element of $F$ is a combination $a_1 f_1 + \dots + a_n f_n$ with integers $a_i$ in exactly one way. A **free abelian group** is an abelian group with a finite basis. We also count the trivial group as free, with the empty basis.
:::

::: lean def:fab-free-abelian
:::

A list $f_1, \dots, f_n$ is a basis of $F$ exactly when the map $\mathbb{Z}^n \to F$, $(a_1, \dots, a_n) \mapsto a_1 f_1 + \dots + a_n f_n$, is an isomorphism. The map is onto when the $f_i$ generate $F$, and it is injective when the only combination equal to $0$ has all $a_i = 0$. So a free abelian group with a basis of $n$ elements is isomorphic to $\mathbb{Z}^n$. This is the analogue of a [[basis]] of a vector space (@def:basis), with integers in place of the scalars of a field.

The analogy has limits. A free abelian group is torsion-free, since $n f = 0$ with $n \neq 0$ forces every coefficient of $f$ to be $0$. So $\mathbb{Z}/2$ is not free: its generator $1$ satisfies $2 \cdot 1 = 0$. In a vector space every independent list extends to a basis, but $2 \in \mathbb{Z}$ is independent and is not part of a basis of $\mathbb{Z}$, since the only bases of $\mathbb{Z}$ are $1$ and $-1$.

## Changes of basis

Write the vectors $f_1, \dots, f_n$ of $\mathbb{Z}^n$ as the rows of an $n \times n$ matrix $B$. The combination $a_1 f_1 + \dots + a_n f_n$ is the row vector $aB$, where $a = (a_1, \dots, a_n)$.

::: proposition prop:fab-unimodular (Bases of $\mathbb{Z}^n$)
The rows of an $n \times n$ matrix $B$ of integers form a basis of $\mathbb{Z}^n$ exactly when $\det B = \pm 1$.
:::

::: proof
Suppose that the rows form a basis. Each $e_i$ is an integer combination of the rows, so there is a matrix $C$ of integers with $CB = I$. By the product rule (@thm:det-product), $\det C \cdot \det B = 1$. Both factors are integers, so $\det B = \pm 1$.

Conversely, suppose that $\det B = \pm 1$. By @prop:adjugate, $B^{-1} = (\det B)^{-1} \operatorname{adj} B = \pm \operatorname{adj} B$. The adjugate is made of cofactors of $B$, which are integers. So $C = B^{-1}$ is a matrix of integers. Each $x \in \mathbb{Z}^n$ is $x = (xC) B$, an integer combination of the rows with the coefficients $xC$. The combination is unique, since $aB = a'B$ gives $a = a'$ after multiplication by $C$.
:::

::: lean prop:fab-unimodular
:::

A square matrix of integers with determinant $\pm 1$ is called *unimodular*. These matrices form a group under multiplication, $\mathrm{GL}_n(\mathbb{Z})$, since the inverse of one is again a matrix of integers with determinant $\pm 1$. For $u = (2, 1)$ and $v = (3, 2)$ the determinant is $2 \cdot 2 - 1 \cdot 3 = 1$, and the formula for $a$ and $b$ at the start of the section is the inverse matrix. For $(2, 1)$ and $(1, 3)$ the determinant is $5$.

## The rank

The group $\mathbb{Z}^2$ has bases of two elements, and all its bases seem to have two elements. For vector spaces this is the invariance of dimension. Over $\mathbb{Z}$ we reduce to a count.

::: theorem thm:fab-rank-invariant (The rank is well defined)
If $\mathbb{Z}^m \cong \mathbb{Z}^n$, then $m = n$. So any two bases of a free abelian group have the same number of elements.
:::

::: proof
Let $\varphi \colon \mathbb{Z}^m \to \mathbb{Z}^n$ be an isomorphism. It maps $2\mathbb{Z}^m$, the set of the doubles $2x$, onto $2\mathbb{Z}^n$, since $\varphi(2x) = 2\varphi(x)$ and $\varphi$ is onto. So $\varphi$ induces an isomorphism
$$ \mathbb{Z}^m / 2\mathbb{Z}^m \to \mathbb{Z}^n / 2\mathbb{Z}^n . $$
A vector of $\mathbb{Z}^m$ lies in $2\mathbb{Z}^m$ exactly when all its coordinates are even. So two vectors lie in the same coset when their coordinates agree modulo 2, and the quotient has $2^m$ elements. In the same way the second quotient has $2^n$ elements. Hence $2^m = 2^n$ and $m = n$.
:::

::: lean thm:fab-rank-invariant
:::

::: definition def:fab-rank (Rank)
The **rank** of a free abelian group $F$ is the number of elements of a basis of $F$. By @thm:fab-rank-invariant it does not depend on the basis.
:::

::: lean def:fab-rank
:::

## Subgroups of free groups

In a vector space of dimension $n$ every subspace has dimension at most $n$. The same is true for subgroups of $\mathbb{Z}^n$, with a new proof, since we cannot divide.

::: theorem thm:fab-subgroup-free (Subgroups of $\mathbb{Z}^n$)
Every subgroup $H$ of $\mathbb{Z}^n$ is free of rank at most $n$.
:::

::: proof
We use induction on $n$. For $n = 0$ the group $\mathbb{Z}^0$ is trivial, and so is $H$.

Let $n \geq 1$, and let $\pi \colon \mathbb{Z}^n \to \mathbb{Z}$ send a vector to its last coordinate. The image $\pi(H)$ is a subgroup of $\mathbb{Z}$, so $\pi(H) = d\mathbb{Z}$ for an integer $d \geq 0$, by @thm:cos-subgroups-of-z. The kernel $H' = \{ h \in H : \pi(h) = 0 \}$ is a subgroup of the copy $\mathbb{Z}^{n-1} \times \{0\}$ of $\mathbb{Z}^{n-1}$. By induction, $H'$ has a basis $h_1, \dots, h_k$ with $k \leq n - 1$.

If $d = 0$, then $H = H'$ and we are done. Otherwise choose $h \in H$ with $\pi(h) = d$. We show that $h_1, \dots, h_k, h$ is a basis of $H$. Let $x \in H$. Then $\pi(x) = cd$ for an integer $c$, so $x - ch$ lies in $H$ and has last coordinate $0$. So $x - ch \in H'$, and $x - ch = a_1 h_1 + \dots + a_k h_k$. This writes $x$ as a combination. For uniqueness, suppose that $a_1 h_1 + \dots + a_k h_k + ch = 0$. Apply $\pi$: $cd = 0$, so $c = 0$. Then $a_1 = \dots = a_k = 0$, since the $h_i$ form a basis of $H'$. So $H$ is free of rank $k + 1 \leq n$.
:::

::: lean thm:fab-subgroup-free
:::

The proof is a version of the reduction to echelon form. In the basis that it builds, each vector has its last nonzero entry further right than the vector before it. Two cautions apply. A subgroup of rank $n$ need not be all of $\mathbb{Z}^n$; the subgroup $2\mathbb{Z}$ of $\mathbb{Z}$ has rank 1. And a basis of $H$ need not extend to a basis of $\mathbb{Z}^n$. @sec:fab-structure finds a basis of $\mathbb{Z}^n$ and a basis of $H$ that fit together.

::: corollary cor:fab-subgroup-fg (Subgroups are finitely generated)
Every subgroup of a finitely generated abelian group is finitely generated.
:::

::: proof
Let $G$ be generated by $n$ elements, let $\varphi \colon \mathbb{Z}^n \to G$ be the map of @prop:fab-quotient-of-zn, and let $H \leq G$. The preimage $\varphi^{-1}(H)$ is a subgroup of $\mathbb{Z}^n$, so it has a finite basis by @thm:fab-subgroup-free. The images of the basis vectors generate $\varphi(\varphi^{-1}(H)) = H$, since $\varphi$ is onto.
:::

::: lean cor:fab-subgroup-fg
:::

::: check chk:fab-free
1. Do the rows of $\begin{pmatrix} 3 & 5 \\ 4 & 7 \end{pmatrix}$ form a basis of $\mathbb{Z}^2$? Write $(1, 0)$ as a combination of them.
2. Show that $\mathbb{Z}/3$ has no basis.
3. Let $H = \{(x, y) \in \mathbb{Z}^2 : x + y \text{ is even}\}$. Follow the proof of @thm:fab-subgroup-free to find a basis of $H$.
:::
