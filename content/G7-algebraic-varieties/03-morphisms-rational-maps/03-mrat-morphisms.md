---
title: Morphisms
---

A polynomial map between affine varieties pulls polynomial functions back to polynomial functions. For quasi-projective varieties we take this property as the definition. Functions on open sets replace the coordinate ring, because a projective variety may have too few functions on the whole.

::: definition def:mrat-morphism (Morphism of varieties)
Let $X$ and $Y$ be quasi-projective varieties. A **morphism of varieties** $\varphi : X \to Y$ is a continuous map with this property: for every open set $V \subseteq Y$ and every $f \in \mathcal{O}_Y(V)$, the function $\varphi^*f = f \circ \varphi$ on $\varphi^{-1}(V)$ is regular. A morphism with an inverse map that is a morphism is an *isomorphism*.
:::

::: lean def:mrat-morphism
:::

The identity and compositions of morphisms are morphisms. The inclusion of a subvariety is a morphism. A map to a subvariety $Y \subseteq \mathbb{P}^m$ is a morphism to $Y$ exactly when it is a morphism to $\mathbb{P}^m$. The reason is that a regular function on an open subset of $Y$ is near each point the restriction of a quotient of forms. Being a morphism is a local property: if $X$ has an open cover such that the restriction of $\varphi$ to each set of the cover is a morphism, then $\varphi$ is a morphism.

## Maps to affine varieties

If the target is a closed subset of $\mathbb{A}^m$, it is enough to test the coordinates.

::: proposition prop:mrat-to-affine (Maps to an affine variety) {lean="none: the Lean files define morphisms of quasi-projective varieties, but Mathlib has no regular functions on them that would give the bijection with homomorphisms of rings"}
Let $X$ be a quasi-projective variety, let $Y \subseteq \mathbb{A}^m$ be closed, and let $\varphi : X \to Y$ be a map with the coordinates $\varphi_1, \dots, \varphi_m : X \to k$.

1. $\varphi$ is a morphism if and only if all $\varphi_i$ are regular functions on $X$.
2. $\varphi \mapsto \varphi^*$ is a bijection from the morphisms $X \to Y$ to the homomorphisms of $k$-algebras $k[Y] \to \mathcal{O}_X(X)$.
:::

The proof is @exr:mrat-to-affine. For affine $X$ we have $\mathcal{O}_X(X) = k[X]$. So by part 1 the morphisms between affine varieties are the polynomial maps of @def:avar-polynomial-map, and part 2 is @thm:avar-pullback.

The property "closed in some $\mathbb{A}^n$" depends on the embedding. From now on we call a quasi-projective variety *affine* if it is isomorphic to a closed subset of some $\mathbb{A}^n$. For such $X$ we write $k[X] = \mathcal{O}_X(X)$.

::: proposition prop:mrat-affine-basis (Affine open sets) {lean="none: Mathlib has no affine open subsets of quasi-projective varieties, so the basis of the topology has no statement there"}
1. Let $X$ be affine and $f \in k[X]$. Then the open set $D(f)$ is affine.
2. In every quasi-projective variety the affine open sets form a basis of the topology.
:::

::: proof
1. Let $X \subseteq \mathbb{A}^n$ be closed. By @prop:avar-principal, $p \mapsto (p, 1/f(p))$ is a bijection from $D(f)$ to the closed set $X_f \subseteq \mathbb{A}^{n + 1}$ of @eq:avar-xf. Its coordinates are regular on $D(f)$, so it is a morphism by @prop:mrat-to-affine. The inverse forgets the last coordinate, so it is a morphism.
2. Let $X$ be open in the projective variety $Z$. The sets $X \cap U_i$ cover $X$, and $X \cap U_i$ is open in the affine variety $Z \cap U_i$. So its open subsets are unions of principal open sets of $Z \cap U_i$, and these are affine by part 1.
:::

## Maps given by forms

::: proposition prop:mrat-forms (Morphisms to projective space) {lean="none: Mathlib has no morphisms of quasi-projective varieties given by forms, so the local description of a morphism to P^m has no statement there"}
Let $X \subseteq \mathbb{P}^n$ be a quasi-projective variety.

1. Let $F_0, \dots, F_m$ be forms of the same degree without a common zero in $X$. Then $p \mapsto [F_0(p) : \dots : F_m(p)]$ is a morphism $X \to \mathbb{P}^m$.
2. Let $\varphi : X \to \mathbb{P}^m$ be a morphism. Then each point of $X$ has an open neighbourhood in $X$ on which $\varphi$ is given by forms as in part 1.
:::

::: proof
1. A factor $\lambda$ in the coordinates of $p$ gives the factor $\lambda^d$ in all $F_i(p)$, so the map is well defined. The open sets $X_i = X \setminus V(F_i)$ cover $X$. The map sends $X_i$ to the piece $U_i \cong \mathbb{A}^m$ of $\mathbb{P}^m$, with the coordinates $F_j/F_i$. These are regular on $X_i$, so the map is a morphism on each $X_i$.
2. Let $\varphi(p) \in U_i$. The coordinates of $\varphi$ in $U_i$ are regular functions on $\varphi^{-1}(U_i)$. So near $p$ they are quotients $G_j/H_j$ of forms with $\deg G_j = \deg H_j$, for $j \ne i$. Let $H$ be the product of all $H_j$. Then near $p$ the forms $F_i = H$ and $F_j = HG_j/H_j$ have the same degree and give $\varphi$.
:::

::: example ex:mrat-circle (The circle is a projective line)
Let $\operatorname{char} k \ne 2$, and let $C \subseteq \mathbb{P}^2$ be the conic $x^2 + y^2 = z^2$. The forms $s^2 - t^2$, $2st$, $s^2 + t^2$ have no common zero, so they give a morphism $\psi : \mathbb{P}^1 \to C$. In the other direction
$$ \varphi : C \to \mathbb{P}^1 , \qquad \varphi([x : y : z]) = [x + z : y] = [y : z - x] . $$
The two expressions agree on $C$ where both make sense, because $(x + z)(z - x) = y^2$. If $x + z = y = z - x = 0$, then $x = y = z = 0$. So one of them is always defined, and $\varphi$ is a morphism. The compositions are the identity. First $\varphi(\psi([s : t])) = [2s^2 : 2st] = [s : t]$ if $s \ne 0$. In the other direction $y^2 = (x + z)(z - x)$ gives $\psi([x + z : y]) = [2x(x + z) : 2y(x + z) : 2z(x + z)] = [x : y : z]$ if $x + z \ne 0$. The remaining points $[0 : 1]$ and $[-1 : 0 : 1]$ go to each other. So $C$ is isomorphic to $\mathbb{P}^1$.
:::

@prop:pvar-conic-line gives a bijection from $\mathbb{P}^1$ to the conic $xz = y^2$. It is an isomorphism in every characteristic (@exr:mrat-conic).

::: pitfall pit:mrat-bijective (A bijective morphism need not be an isomorphism)
The map $t \mapsto (t^2, t^3)$ from $\mathbb{A}^1$ to the cuspidal cubic is a bijective morphism. It is a homeomorphism, because in both curves the closed sets other than the whole curve are the finite sets (@prop:avar-plane-closed). But its inverse is not a morphism (@ex:avar-cusp). To prove an isomorphism, write down the inverse and check that it is regular at every point.
:::

## The plane without the origin

The complement of one point in $\mathbb{A}^1$ is affine. In the plane this is false.

::: proposition prop:mrat-punctured (The punctured plane) {lean="none: the regular functions on the punctured plane need Hartogs-type extension over the ring k[x, y], which Mathlib does not have for varieties"}
Let $U = \mathbb{A}^2 \setminus \{ (0, 0) \}$. Every regular function on $U$ is the restriction of a polynomial in $k[x, y]$. The variety $U$ is not affine.
:::

::: proof
The set $U$ is the union of $D(x)$ and $D(y)$ (@fig:mrat-punctured). Let $f \in \mathcal{O}_U(U)$. By @thm:mrat-affine-regular we have $f = g/x^m$ on $D(x)$ and $f = h/y^n$ on $D(y)$, with polynomials $g$ and $h$. On $D(xy)$ both hold, so $y^ng = x^mh$ there. This set is dense in $\mathbb{A}^2$, so $y^ng = x^mh$ in $k[x, y]$. By unique factorization $x^m$ divides $g$. Hence $f$ is equal to the polynomial $g/x^m$ on $D(x)$, and then on $U$ by @lem:mrat-continuous.

Let $j : U \to \mathbb{A}^2$ be the inclusion. We have shown that $j^* : k[x, y] \to \mathcal{O}_U(U)$ is an isomorphism. If $U$ were affine, then $j$ would be a morphism of affine varieties whose pullback is an isomorphism. Then $j$ would be an isomorphism (@thm:avar-pullback). But $j$ is not surjective.
:::

::: figure fig:mrat-punctured {fig=g7-mrat-punctured width=0.95}
The plane without its vertical axis, the plane without its horizontal axis, and their union $U$. The first two sets are affine. On $D(x)$ a denominator $x^m$ is allowed, on $D(y)$ a denominator $y^n$, and on the union neither.
:::

So a function that is regular around a point of the plane is regular at the point, too. In complex analysis the same is true for holomorphic functions of two variables.

::: check chk:mrat-morphisms
1. Is $[x : y] \mapsto [x^2 : xy]$ a morphism on $\mathbb{P}^1$ as it is written? Is the map that it gives for $x \ne 0$ the restriction of a morphism on $\mathbb{P}^1$?
2. Show that $[x : y : z] \mapsto [y : x]$ is a morphism from $\mathbb{P}^2 \setminus \{ [0 : 0 : 1] \}$ to $\mathbb{P}^1$.
3. Which morphism $\mathbb{A}^1 \setminus \{ 0 \} \to \mathbb{A}^2$ has the hyperbola $xy = 1$ as its image? Why is it an isomorphism onto the image?
:::
