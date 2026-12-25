---
title: The dimension of a variety
---

## Chains of irreducible sets

In a vector space of dimension $n$ a longest chain of subspaces is a point, a line, a plane, and so on, with $n$ strict steps. For varieties we take irreducible closed sets in the place of subspaces (@fig:vdim-chain).

::: definition def:vdim-dimension (Dimension of a variety)
Let $X$ be a nonempty variety, affine, projective or quasi-projective. The **dimension of a variety** $X$ is the largest number $r$ for which there is a chain
$$ Z_0 \subsetneq Z_1 \subsetneq \dots \subsetneq Z_r $$ {#eq:vdim-chain}
of irreducible closed subsets of $X$. We write $\dim X = r$, and we put $\dim \emptyset = -1$. If all irreducible components of $X$ have the same dimension $r$, then $X$ has **pure dimension** $r$.
:::

::: lean def:vdim-dimension
:::

A variety of pure dimension $1$ is a *curve*, and one of pure dimension $2$ is a *surface*. For a closed subset $Y$ of an irreducible variety $X$ the number $\dim X - \dim Y$ is the *codimension* of $Y$ in $X$.

::: figure fig:vdim-chain {fig=g7-vdim-chain width=0.75}
A chain of length $3$ in $\mathbb{A}^3$: a point on a curve, the curve on a surface, the surface in space. All four sets are irreducible.
:::

We do not know yet that the lengths of the chains are bounded, or that a chain that cannot be refined is a longest one. Two facts come first.

- An irreducible closed set in $X$ lies in one component of $X$. So $\dim X$ is the largest of the dimensions of the components.
- An irreducible variety of dimension $0$ is one point, since points are closed. So $\dim X = 0$ means that $X$ is finite and not empty.

On $\mathbb{A}^1$ the closed sets are the line and the finite sets. So $\dim \mathbb{A}^1 = 1$. For the plane we could use @prop:avar-plane-closed. For more variables we need algebra.

## The transcendence degree

If $X$ is affine, then the irreducible closed subsets of $X$ correspond to the prime ideals of $k[X]$, and the order is reversed (@thm:avar-dictionary). So $\dim X$ is the [[krull-dimension|Krull dimension]] of the ring $k[X]$.

::: theorem thm:vdim-trdeg (Dimension and function field) {lean="none: Mathlib has the Krull dimension and the transcendence degree, but no function field of a quasi-projective variety that would connect them, and no catenary property of these chains"}
Let $X$ be an irreducible quasi-projective variety.

1. The dimension of $X$ is the transcendence degree of its function field: $\dim X = \operatorname{trdeg}_k k(X)$.
2. Every chain @eq:vdim-chain of irreducible closed subsets of $X$ to which no set can be added has length $\dim X$.
3. A nonempty open subset of $X$ has the same dimension as $X$. Birational irreducible varieties have the same dimension.
:::

::: proof
*Affine varieties.* Let $X$ be affine. Then $k[X]$ is a finitely generated domain over $k$ with the field of fractions $k(X)$. All its maximal chains of prime ideals have the length $\operatorname{trdeg}_k k(X)$ (A7, @thm:nlst-dimension). This proves 1 and 2.

*From $X$ to an affine open set.* Let $U \subseteq X$ be open. If $Z \subseteq X$ is closed and irreducible and meets $U$, then $Z \cap U$ is irreducible and dense in $Z$. So $Z$ is the closure of $Z \cap U$ in $X$. Conversely, the closure $\overline{W}$ of an irreducible closed subset $W$ of $U$ is irreducible, and $\overline{W} \cap U = W$. Hence $Z \mapsto Z \cap U$ is a bijection
$$ \{ Z \subseteq X \text{ irreducible, closed}, \ Z \cap U \ne \emptyset \} \longrightarrow \{ W \subseteq U \text{ irreducible, closed} \} , $$ {#eq:vdim-open-chains}
and it keeps inclusions in both directions.

*The general case.* Consider a chain @eq:vdim-chain in $X$, and choose an affine open set $U$ that contains a point of $Z_0$ (@prop:mrat-affine-basis). All $Z_i$ meet $U$, so the $Z_i \cap U$ form a chain of the same length in $U$. If nothing can be added to the first chain, then nothing can be added to the second one. By the affine case the length is at most $\operatorname{trdeg}_k k(U)$, with equality if nothing can be added. Now $k(U) = k(X)$ (@prop:mrat-function-field). This proves 1 and 2. Part 3 follows from 1, since open subsets and birational varieties have the same function field (@cor:mrat-birational).
:::

The transcendence degree is the largest number of algebraically independent functions. So the dimension is the number of coordinates that can move freely.

::: example ex:vdim-first-dimensions (First dimensions)
1. We have $k(\mathbb{A}^n) = k(\mathbb{P}^n) = k(x_1, \dots, x_n)$, so $\mathbb{A}^n$ and $\mathbb{P}^n$ have dimension $n$. A linear subspace $\mathbb{P}(W)$ with $\dim W = d + 1$ is isomorphic to $\mathbb{P}^d$ and has dimension $d$.
2. The twisted cubic is isomorphic to $\mathbb{P}^1$ (@prop:mrat-veronese), so it is a curve.
3. The group $\mathrm{GL}_n(k)$ is a nonempty open subset of $\mathbb{A}^{n^2}$, so its dimension is $n^2$.
4. The variety $V(xz, yz)$ has components of dimension $2$ and $1$. So its dimension is $2$, and it has no pure dimension. Its open subset $z \ne 0$ has dimension $1$.
:::

Part 4 is a warning. If $X$ is reducible, an open subset $U \subseteq X$ has the same dimension as $X$ only if it meets a component of the largest dimension. In every case $\dim U \le \dim X$ by @eq:vdim-open-chains. For the projective closure there is no such problem. The components of $\overline{X}$ are the closures of the components of an affine variety $X$ (@exr:pvar-closure-irreducible), so $\dim \overline{X} = \dim X$.

If $X$ is irreducible and $Y \subsetneq X$ is closed, then $\dim Y < \dim X$ (@exr:vdim-proper-subset). We use this often: a closed subset of the same dimension is everything.

## Products and cones

::: proposition prop:vdim-product (Dimension of a product) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, so the dimension of a product has no statement there"}
Let $X$ and $Y$ be nonempty quasi-projective varieties. Then $\dim(X \times Y) = \dim X + \dim Y$. If $X$ and $Y$ are irreducible, then $X \times Y$ is irreducible.
:::

::: proof
Let $X$ and $Y$ be irreducible, and let $W, W' \subseteq X \times Y$ be open and not empty. Then $W$ meets $U \times V$ and $W'$ meets $U' \times V'$ for some affine open sets $U, U' \subseteq X$ and $V, V' \subseteq Y$. The set $P = (U \cap U') \times (V \cap V')$ is not empty, and it is open in the two sets $U \times V$ and $U' \times V'$. These are irreducible by @thm:avar-product. So $W \cap P$ and $W' \cap P$ are nonempty open subsets of the irreducible set $P$, and they meet. Hence $X \times Y$ is irreducible. The formula for the dimension is @exr:vdim-product.
:::

::: lemma lem:vdim-cone (Dimension of the cone) {lean="none: Mathlib does not compare the Krull dimension of the Zariski topology on P^n with that of the affine cone in k^(n + 1)"}
Let $X \subseteq \mathbb{P}^n$ be a projective variety, and let $C(X) \subseteq \mathbb{A}^{n + 1}$ be its affine cone, the union of $\{ 0 \}$ and the lines that belong to the points of $X$. Then $\dim C(X) = \dim X + 1$.
:::

::: proof
For $X = \emptyset$ the cone is $\{ 0 \}$, and both sides are $0$. Let $X \ne \emptyset$. The components of $C(X)$ are the cones over the components of $X$, since a projective variety is irreducible exactly when its cone is irreducible (@exr:pvar-irreducible-cone). So we may assume that $X$ is irreducible. Choose the coordinates such that $X$ has a point with $x_0 \ne 0$, and let $X_0$ be the set of these points, as a subset of $\mathbb{A}^n$. The map
$$ X_0 \times (\mathbb{A}^1 \setminus \{ 0 \}) \to C(X) , \qquad (a, \lambda) \mapsto (\lambda, \lambda a_1, \dots, \lambda a_n) $$
is an isomorphism onto the nonempty open subset $x_0 \ne 0$ of $C(X)$. So $\dim C(X) = \dim X_0 + 1 = \dim X + 1$ by @thm:vdim-trdeg and @prop:vdim-product.
:::

::: check chk:vdim-definition
1. Write a chain of irreducible closed sets of length $2$ in the cone $V(xz - y^2) \subseteq \mathbb{A}^3$. Can it be refined?
2. What are the dimensions of $V(xy, xz) \subseteq \mathbb{A}^3$ and of its open subset $x \ne 0$?
3. Let $f_1, \dots, f_m \in k[x_1, \dots, x_n]$. Show that the closure of the image of $(f_1, \dots, f_m) : \mathbb{A}^n \to \mathbb{A}^m$ has the dimension $\operatorname{trdeg}_k k(f_1, \dots, f_m)$.
:::
