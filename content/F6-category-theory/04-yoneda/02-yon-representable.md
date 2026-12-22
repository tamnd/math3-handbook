---
title: Presheaves and representable functors
---

The functor $\operatorname{Hom}(-, X)$ is one functor $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ among many. This section names the general kind, and singles out the functors that are isomorphic to a hom-functor. Many familiar constructions are of this second kind.

## Presheaves

::: definition def:yon-presheaf (Presheaf)
Let $\mathcal{C}$ be a category. A **presheaf** on $\mathcal{C}$ is a functor $F \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$. A morphism of presheaves is a natural transformation. For a small category $\mathcal{C}$, the presheaves on $\mathcal{C}$ form the functor category $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ (@def:fnt-functor-category).
:::

::: lean def:yon-presheaf
:::

So a presheaf gives a set $F(X)$ for each object $X$, and for each $f \colon Y \to X$ a map $F(f) \colon F(X) \to F(Y)$ in the reversed direction, with $F(1_X) = 1_{F(X)}$ and $F(g \circ f) = F(f) \circ F(g)$. An element of $F(X)$ is an element of $F$ at $X$. A natural transformation $\alpha \colon F \Rightarrow G$ has a map $\alpha_X \colon F(X) \to G(X)$ for each $X$, and its square for $f \colon Y \to X$ reads $\alpha_Y \circ F(f) = G(f) \circ \alpha_X$. We write $\operatorname{Nat}(F, G)$ for the class of the natural transformations from $F$ to $G$. It is a set when $\mathcal{C}$ is small.

::: example ex:yon-presheaves (Presheaves)
1. *Hom-functors.* For each object $X$ of a locally small category, $\operatorname{Hom}(-, X)$ is a presheaf, with $\operatorname{Hom}(f, X) \colon h \mapsto h \circ f$ (@def:fnt-hom-functors).
2. *Subsets and open sets.* The contravariant power set functor $\mathcal{P} \colon \mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$ sends $f$ to $T \mapsto f^{-1}(T)$ (@ex:fnt-contravariant). In the same way, $X \mapsto \mathcal{T}_X$, the set of the open sets of a space $X$, is a presheaf $\mathcal{T}$ on $\mathsf{Top}$, since the inverse image of an open set under a continuous map is open. The dual space $V \mapsto V^{*}$, as a set, is a presheaf on $\mathsf{Vect}_K$.
3. *Right actions.* A presheaf on $\mathsf{B}G$ is a set $X = F(\ast)$ with maps $F(g)$ such that $F(g h) = F(h) \circ F(g)$. With $x \cdot g = F(g)(x)$, this reads $x \cdot (g h) = (x \cdot g) \cdot h$ and $x \cdot 1 = x$, a right action of $G$ on $X$. The presheaf $\operatorname{Hom}(-, \ast)$ is $G$ acting on itself by right multiplication, $h \cdot g = h g$.
4. *Graphs.* A presheaf on the parallel pair of @ex:cat-finite, with $u, v \colon 0 \to 1$, is two sets $F(0)$ and $F(1)$ and two maps $F(u), F(v) \colon F(1) \to F(0)$. Call $F(0)$ the vertices and $F(1)$ the edges. The edge $e$ goes from the vertex $F(u)(e)$ to the vertex $F(v)(e)$. So a presheaf is a directed graph, in which loops and several edges between two vertices are allowed. A morphism of presheaves is a map of vertices and a map of edges that keep the ends of each edge.
5. *Restriction.* Let $X$ be a space, and order its open sets by inclusion. The presheaf $U \mapsto C(U, \mathbb{R})$ sends $V \subseteq U$ to the restriction of functions $C(U, \mathbb{R}) \to C(V, \mathbb{R})$. The name presheaf comes from this case, which Chapter 12 studies.
:::

## Representable functors

::: definition def:yon-representable (Representable functor)
Let $\mathcal{C}$ be a locally small category. A presheaf $F$ on $\mathcal{C}$ is **representable** when there are an object $A$ and a natural isomorphism $\alpha \colon \operatorname{Hom}(-, A) \Rightarrow F$. The pair $(A, \alpha)$ is a representation of $F$, and $A$ represents $F$. In the same way, a functor $G \colon \mathcal{C} \to \mathsf{Set}$ is representable when it is naturally isomorphic to $\operatorname{Hom}(A, -)$ for some object $A$.
:::

::: lean def:yon-representable
:::

The hom-functors are representable, with $\alpha$ the identity. The first interesting example is the power set.

::: proposition prop:yon-power-set (The power set is representable)
The contravariant power set functor $\mathcal{P} \colon \mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$ is represented by $\{0, 1\}$. The maps $\alpha_X \colon \operatorname{Hom}(X, \{0, 1\}) \to \mathcal{P}(X)$, $\chi \mapsto \chi^{-1}(1)$, form a natural isomorphism.
:::

::: proof
Each $\alpha_X$ is a bijection. Its inverse sends a subset $S$ to its indicator function, which is $1$ on $S$ and $0$ off $S$. For naturality, let $f \colon Y \to X$ and $\chi \colon X \to \{0, 1\}$. Then
$$ \alpha_Y(\chi \circ f) = (\chi \circ f)^{-1}(1) = f^{-1}(\chi^{-1}(1)) = \mathcal{P}(f)(\alpha_X(\chi)) . $$
So the square of $f$ commutes, and $\alpha$ is a natural isomorphism (@def:fnt-natural-iso).
:::

::: lean prop:yon-power-set
:::

@fig:yon-representable draws the bijection for a set with three elements. The same proof works for spaces, with one change: the two-point set needs a topology for which $\chi$ is continuous exactly when $\chi^{-1}(1)$ is open. The Sierpiński space $S = \{0, 1\}$, with the open sets $\varnothing$, $\{1\}$ and $S$ (G1, @ex:tsp-five), is this space.

::: figure fig:yon-representable {fig=f6-yon-representable width=0.85}
The bijection of @prop:yon-power-set for $X = \{1, 2, 3\}$. Left: the eight subsets of $X$, ordered by inclusion. Right: the eight maps $\chi \colon X \to \{0, 1\}$, each written as the word $\chi(1)\chi(2)\chi(3)$, at the place of the subset $\chi^{-1}(1)$. The program checks that $\chi \mapsto \chi^{-1}(1)$ is a bijection, and that it is natural: for all maps $f$ between sets with at most three elements, $(\chi \circ f)^{-1}(1) = f^{-1}(\chi^{-1}(1))$.
:::

::: proposition prop:yon-sierpinski (Open sets are maps to the Sierpiński space)
The presheaf $\mathcal{T}$ of open sets on $\mathsf{Top}$ is represented by the Sierpiński space $S$. The maps $\operatorname{Hom}(X, S) \to \mathcal{T}_X$, $\chi \mapsto \chi^{-1}(1)$, form a natural isomorphism.
:::

::: proof
Let $\chi \colon X \to S$ be any map. The inverse images of the open sets $\varnothing$ and $S$ are $\varnothing$ and $X$, which are open. So $\chi$ is continuous exactly when $\chi^{-1}(1)$ is open. Hence $\chi \mapsto \chi^{-1}(1)$ is a bijection from the continuous maps $X \to S$ to the open sets of $X$, with the indicator function of $U$ as the inverse. The naturality is the computation in the proof of @prop:yon-power-set.
:::

::: lean prop:yon-sierpinski
:::

@fig:yon-sierpinski shows a space with three points and one of its open sets as a map to $S$.

::: figure fig:yon-sierpinski {fig=f6-yon-sierpinski width=0.8}
Left: the space $X = \{a, b, c\}$ with the open sets $\varnothing$, $\{a\}$, $\{a, b\}$ and $X$, drawn as nested boxes. Right: the Sierpiński space $S$, with its one open point $1$. The open set $U = \{a, b\}$ is the map $\chi_U$ with $\chi_U(a) = \chi_U(b) = 1$ and $\chi_U(c) = 0$, in the accent colour. The program lists the $29$ topologies on a set with three elements, and checks for each one that the continuous maps to $S$ and the open sets match by $\chi \mapsto \chi^{-1}(1)$.
:::

Representable functors are as common among covariant functors as among presheaves. In the next example, items 1 to 3 are covariant functors, and item 4 is a presheaf.

::: example ex:yon-representable (Representable functors)
1. *Groups.* The forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ is represented by $\mathbb{Z}$. The map $\operatorname{Hom}(\mathbb{Z}, G) \to U(G)$, $\varphi \mapsto \varphi(1)$, is a bijection, since a homomorphism $\varphi$ is determined by $\varphi(1)$, and each $g \in G$ gives $n \mapsto g^n$. It is natural, since $\psi(\varphi(1)) = (\psi \circ \varphi)(1)$ for each homomorphism $\psi \colon G \to G'$.
2. *Rings.* The forgetful functor $\mathsf{CRing} \to \mathsf{Set}$ is represented by $\mathbb{Z}[x]$, by $\varphi \mapsto \varphi(x)$. For a commutative ring $R$ there is exactly one homomorphism $\mathbb{Z} \to R$, and A4, @prop:pring-universal, extends it in exactly one way to a homomorphism with $x \mapsto r$, for each $r \in R$.
3. *Spaces.* The forgetful functor $\mathsf{Top} \to \mathsf{Set}$ is represented by the space $\{\ast\}$ with one point, by $f \mapsto f(\ast)$. Every map from a space with one point is continuous.
4. *Linear forms.* The dual space, as a presheaf of sets on $\mathsf{Vect}_K$, is $\operatorname{Hom}(-, K)$, since a linear form on $V$ is a linear map $V \to K$. So $K$ represents it, with $\alpha$ the identity.
:::

The next example needs a quotient of a polynomial ring in two variables. Let $\mathbb{Z}[x, x^{-1}]$ be the ring $\mathbb{Z}[x, y]/(xy - 1)$, in which the class of $y$ is an inverse of the class of $x$.

::: proposition prop:yon-ring-units (The units are representable)
The functor $\mathsf{CRing} \to \mathsf{Set}$ that sends a ring $R$ to its set $R^{\times}$ of units (A4, @def:rng-unit), and a homomorphism to its restriction, is represented by $\mathbb{Z}[x, x^{-1}]$. The bijection sends $\varphi$ to $\varphi(x)$.
:::

::: proof
A homomorphism keeps $1$, so it maps a unit $a$ with inverse $b$ to a unit $\varphi(a)$ with inverse $\varphi(b)$. So the functor is well defined. By A4, @prop:rquo-universal, a homomorphism $\mathbb{Z}[x, y]/(xy - 1) \to R$ is the same as a homomorphism $\Phi \colon \mathbb{Z}[x, y] \to R$ whose kernel contains $xy - 1$. By A4, @prop:pring-universal, applied to $\mathbb{Z}[x]$ and then to $\mathbb{Z}[x][y]$, such a $\Phi$ is the same as a pair $(a, b) = (\Phi(x), \Phi(y))$ in $R$ with $ab = 1$. A unit has exactly one inverse, so these pairs match the units $a$ of $R$. The bijection is natural, since a homomorphism $R \to R'$ acts on $a$ in the same way on both sides.
:::

::: lean prop:yon-ring-units
:::

In each example the representation is determined by one element. For $\mathcal{P}$ it is the subset $\{1\}$ of $\{0, 1\}$, the image of the identity map. For $U$ on groups it is $1 \in \mathbb{Z}$, and for the units it is $x$. The Yoneda lemma of the next section shows that this always happens.

::: check chk:yon-representable
1. Show that the presheaf $X \mapsto \mathcal{P}(X) \times \mathcal{P}(X)$ on $\mathsf{Set}$ is represented by a set with four elements.
2. In the graph of a presheaf on the parallel pair, what are the vertices and the edges of $\operatorname{Hom}(-, 0)$ and of $\operatorname{Hom}(-, 1)$?
3. Which subset of $\{0, 1\}$ corresponds to the identity map of $\{0, 1\}$ under @prop:yon-power-set? Which open set of $S$ corresponds to the identity map of $S$ under @prop:yon-sierpinski?
:::
