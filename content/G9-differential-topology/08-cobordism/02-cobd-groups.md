---
title: The groups
---

In this chapter a closed manifold is compact without boundary. It may have finitely many components, all of the same dimension, and it may be empty. The empty set is a manifold of each dimension, and it has one orientation.

## The definition

::: definition def:cobd-cobordism (Cobordism) {lean="none: Mathlib has only SingularManifold for the objects of a bordism theory, and no cobordism relation"}
Let $M$ and $M'$ be closed $n$-manifolds. A **cobordism** from $M$ to $M'$ is a compact $(n+1)$-manifold $W$ with a diffeomorphism $\partial W \cong M \sqcup M'$. If there is one, $M$ and $M'$ are *cobordant*.

Let $M$ and $M'$ be oriented. An *oriented cobordism* from $M$ to $M'$ is a compact oriented $(n+1)$-manifold $W$ with a diffeomorphism $\partial W \cong (-M) \sqcup M'$ that preserves the orientation, where $\partial W$ has the [[boundary-orientation|boundary orientation]]. We write $\partial W = M' - M$. If there is one, $M$ and $M'$ are *oriented cobordant*.
:::

A manifold *bounds* if it is cobordant to the empty manifold, so if it is the boundary of a compact manifold. With orientations we ask for a compact oriented $W$ with $\partial W = M$.

The first example is the cylinder $W = [0, 1] \times M$. The outward vector is $\partial_t$ at $t = 1$ and $-\partial_t$ at $t = 0$, and it comes first. So $\partial W = \{1\} \times M - \{0\} \times M$, as in Chapter 4, and $W$ is an oriented cobordism from $M$ to $M$. The same manifold $W$ is also a cobordism from $M \sqcup M$ to $\emptyset$. *Each manifold bounds together with a second copy of itself.* With orientations it is $M \sqcup (-M)$ that bounds. Which end is called the beginning is a matter of names, but the sign goes with it.

::: pitfall pit:cobd-coarse (Cobordant is not nearly equal)
Cobordant manifolds need not have the same homology, the same homotopy type or the same number of components. Also, the relation asks for a compact $W$. Each closed $M$ is the boundary of the noncompact manifold $[0, 1) \times M$, so without this word all manifolds would be cobordant.
:::

## Sum and product

::: theorem thm:cobd-group (Groups and rings of cobordism) {lean="none: Mathlib has no cobordism relation"}
1. To be cobordant is an equivalence relation on closed $n$-manifolds, and to be oriented cobordant is one on closed oriented $n$-manifolds. Diffeomorphic manifolds are cobordant, and with orientations the same holds if the diffeomorphism preserves them. The classes form a set in each case. The set of classes $[M]$ without orientation is $\mathfrak{N}_n$, and with orientation it is $\Omega_n$.
2. With $[M] + [N] = [M \sqcup N]$ both sets are abelian groups. The zero is $[\emptyset]$, the class of all manifolds that bound. In $\Omega_n$ we have $-[M] = [-M]$. In $\mathfrak{N}_n$ we have $2[M] = 0$ for each $M$.
3. With $[M] \cdot [N] = [M \times N]$ the direct sums $\mathfrak{N}_* = \bigoplus_n \mathfrak{N}_n$ and $\Omega_* = \bigoplus_n \Omega_n$ are associative graded rings, and the point is the unit. $\mathfrak{N}_*$ is commutative. In $\Omega_*$ we have $xy = (-1)^{mn} yx$ for $x \in \Omega_m$ and $y \in \Omega_n$.
:::

We call $\mathfrak{N}_n$ and $\Omega_n$ the $n$-th **cobordism group** without and with orientation, and $\mathfrak{N}_*$ and $\Omega_*$ the **cobordism ring** without and with orientation.

::: proof
*Part 1.* We write the oriented case; for the other one leave out the signs. Let $\varphi \colon M \to M'$ be a diffeomorphism that preserves the orientation. Then $[0, 1] \times M$, with the identity at $0$ and $\varphi$ at $1$, is a cobordism from $M$ to $M'$. For $\varphi = \mathrm{id}$ this is reflexivity. If $\partial W = M' - M$, then $\partial(-W) = M - M'$, so the relation is symmetric. Let $\partial W = M' - M$ and $\partial W' = M'' - M'$. Glue $W$ and $W'$ along $M'$ (@prop:tubn-gluing). In $\partial W$ this part has the orientation of $M'$, and in $\partial W'$ the opposite one. So the gluing map reverses the boundary orientations, and part 4 of that proposition gives an orientation of $W \cup W'$ that extends both. The boundary is $M'' - M$.

By @thm:msrd-whitney each closed $n$-manifold is diffeomorphic to a submanifold of $\mathbb{R}^{2n+1}$. So each class contains a submanifold of $\mathbb{R}^{2n+1}$, with an orientation in the oriented case. These form a set, and the classes form a set too.

*Part 2.* If $\partial W = M' - M$ and $\partial V = N' - N$, then $\partial(W \sqcup V) = M' \sqcup N' - M \sqcup N$. So the sum is well defined. It is associative and commutative with the zero $[\emptyset]$, since the disjoint union is, up to a diffeomorphism. $[M] = 0$ means exactly that $M$ bounds. The cylinder has the boundary $M \sqcup (-M)$, and without orientations $M \sqcup M$. This gives the last two claims.

*Part 3.* Let $\partial W = M' - M$ and let $N$ be closed. The outward vectors of $W \times N$ are those of $W$, and they come first, so $\partial(W \times N) = \partial W \times N = M' \times N - M \times N$. Let $\partial V = N' - N$. A boundary point of $M \times V$ has a positive basis of the form (basis of $TM$, outward vector, basis of $T\partial V$). To bring the outward vector to the front we need $m = \dim M$ exchanges. So $\partial(M \times V) = (-1)^m M \times \partial V$, and $(-1)^m (M \times V)$ is an oriented cobordism from $M \times N$ to $M \times N'$. So the product is well defined. It is distributive and associative because these laws hold for sets, and the point with the sign $+1$ is the unit. The exchange $M \times N \to N \times M$ is a diffeomorphism that multiplies the orientation by $(-1)^{mn}$.
:::

The connected sum gives nothing new. $M \mathbin{\#} N$ comes from $M \sqcup N$ by surgery on two points (@def:tubn-connected-sum, @def:hndl-surgery), with embeddings of discs that fit the orientations. The surgery puts a tube $[-1, 1] \times S^{n-1}$ between the two pieces. This tube is a collar, so the result is diffeomorphic to the direct gluing. By @prop:hndl-trace the trace of this surgery is an oriented cobordism. So for connected oriented manifolds of dimension $n \geq 2$
$$ [M \mathbin{\#} N] = [M] + [N] \quad \text{in } \Omega_n , $$ {#eq:cobd-sum}
and without orientations the same holds in $\mathfrak{N}_n$, for each choice of the discs.

## Dimensions 0, 1 and 2

::: proposition prop:cobd-low (The groups in low dimensions) {lean="none: Mathlib has no cobordism relation and no classification of surfaces"}
1. $\Omega_0 \cong \mathbb{Z}$ by the sum of the signs of the points, and $\mathfrak{N}_0 \cong \mathbb{Z}/2$ by the number of points.
2. $\Omega_1 = 0$ and $\mathfrak{N}_1 = 0$.
3. $\Omega_2 = 0$, and $\mathfrak{N}_2 \cong \mathbb{Z}/2$ with the generator $[\mathbb{R}P^2]$.
:::

::: proof
*Part 1.* A closed oriented 0-manifold is a finite set of points with signs. The sum of the signs of the boundary of a compact oriented 1-manifold is $0$ (@eq:oint-sum-zero). So the sum of the signs is a homomorphism $s \colon \Omega_0 \to \mathbb{Z}$, and it is onto. If $s = 0$, group the points in pairs of opposite signs. Each pair is the boundary of an interval, so the class is $0$. Without signs, a finite set bounds exactly if its number of points is even, by @prop:pou-one-manifolds.

*Part 2.* By @prop:pou-one-manifolds a closed 1-manifold is a finite union of circles. Each circle bounds a disc, and with the right orientation of the disc this is true for both orientations of the circle.

*Part 3.* The sphere $S^2$ bounds the ball, and the torus $T^2 = S^1 \times S^1$ bounds $D^2 \times S^1$, with each orientation. By @thm:hndl-surfaces a connected closed oriented surface is $S^2$ or $\#^g \, T^2$, and @eq:cobd-sum gives $[\#^g \, T^2] = g [T^2] = 0$. So $\Omega_2 = 0$. A connected closed surface without an orientation is $\#^h \, \mathbb{R}P^2$, and its class is $h [\mathbb{R}P^2]$ in $\mathfrak{N}_2$. Since $2[\mathbb{R}P^2] = 0$, the group $\mathfrak{N}_2$ has at most the two elements $0$ and $[\mathbb{R}P^2]$. The two are different, because $\chi(\mathbb{R}P^2) = 1$ is odd and the Euler characteristic of a boundary is even (@eq:hndl-euler-boundary).
:::

The proof also shows how to read off the class of a closed surface in $\mathfrak{N}_2$: it is $\chi$ modulo $2$.

::: example ex:cobd-klein (The Klein bottle bounds)
By @ex:tubn-rp2-sum the Klein bottle is $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$. So its class is $2[\mathbb{R}P^2] = 0$. We can also see a 3-manifold with this boundary. Take $[0, 1] \times D^2$, and glue the two ends by a reflection of the disc. The boundary of this *solid Klein bottle* is $[0, 1] \times S^1$ with the ends glued by a reflection of the circle, and this is the Klein bottle. It bounds without orientation only, since it has no orientation itself.
:::

::: example ex:cobd-rp3 (Projective space of dimension 3 bounds)
Let $E = \{ (x, v) \in S^2 \times \mathbb{R}^3 : x \cdot v = 0 \}$ be the tangent bundle of the sphere, and let $D(E)$ be the part with $|v| \leq 1$. This is a compact 4-manifold, since $1$ is a regular value of $|v|^2$ on $E$. Its boundary is the set of the pairs of orthogonal unit vectors. The map $(x, v) \mapsto (x, v, x \times v)$ is a diffeomorphism from this set to $SO(3)$, where the three vectors are the columns. By @thm:lgp-su2-so3 $SO(3) \cong \mathbb{R}P^3$. So $\mathbb{R}P^3$ is the total space of a circle bundle over $S^2$, and it bounds the bundle of discs. $E$ is orientable as a manifold: a positive basis of $T_xS^2$ gives one of $T_xS^2 \oplus E_x$, and two choices give the same orientation. So $[\mathbb{R}P^3] = 0$ in $\Omega_3$ too.
:::

The projective plane is different. We shall see in Section 8.6 that no $\mathbb{R}P^{2k}$ with $k \geq 0$ bounds.

## Cobordisms as arrows

We can use a cobordism as an arrow from $M$ to $M'$, and glue arrows one after another. Two oriented cobordisms from $M$ to $M'$ give the same arrow if a diffeomorphism between them is the identity on the boundary. By part 3 of @prop:tubn-gluing the glued manifold does not depend on the collars, so the composition is well defined. It is associative, and the cylinder is the identity. Objects and arrows with such a composition form a *category*. Here the objects are the closed oriented $n$-manifolds, and the disjoint union puts objects and arrows side by side.

Atiyah [@atiyah1988] described a *topological field theory* by axioms of this kind. In our words it is a rule $Z$ that gives each object a complex vector space of finite dimension and each arrow a linear map. It respects compositions and identities, it turns disjoint unions into tensor products, and $Z(\emptyset) = \mathbb{C}$. Such a $Z$ gives each closed $(n+1)$-manifold a number, since a closed manifold is an arrow from $\emptyset$ to $\emptyset$.

For $n = 1$ all objects are unions of circles. Let $A = Z(S^1)$. The pair of pants, read from two circles to one, gives a linear map $m \colon A \otimes A \to A$. The disc, read as an arrow from $\emptyset$ to $S^1$, gives an element $1 \in A$. Glue the disc to one of the two entrances of the pants, and the result is a cylinder. So $1$ is a unit for the product $m$. Glue two pairs of pants in the two possible ways. Both results are a sphere without four discs, and the classification of surfaces gives a diffeomorphism between them that respects the four circles. So $m$ is associative, and in the same way it is commutative. The disc in the other direction gives a linear map $\varepsilon \colon A \to \mathbb{C}$. The cylinder, read from two circles to $\emptyset$, gives the form $(a, b) \mapsto \varepsilon(ab)$, and this form is nondegenerate. So a theory in dimension 2 gives a commutative algebra $A$ of finite dimension with such a map $\varepsilon$, and laws of algebra are pictures of surfaces.

We do not use this language again. The groups $\mathfrak{N}_n$ and $\Omega_n$ ask a simpler question: not how many arrows there are, but whether there is one.

::: check chk:cobd-groups
1. Let $M$ be a closed oriented manifold with a diffeomorphism $M \to M$ that reverses the orientation. Show that $2[M] = 0$ in $\Omega_n$.
2. In $\Omega_*$, what does the rule for $xy$ and $yx$ say about $x^2$ if $x$ has odd degree?
3. Compute the class in $\mathfrak{N}_2$ of $T^2 \mathbin{\#} \mathbb{R}P^2$ and of the disjoint union of three Klein bottles and five projective planes.
:::
