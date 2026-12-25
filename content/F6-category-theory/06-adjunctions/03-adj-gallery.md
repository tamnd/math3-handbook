---
title: A gallery of adjunctions
---

Once we know what to look for, adjunctions appear in every part of the earlier volumes. This section collects examples from groups, rings, spaces, vector spaces and sets. For each one we give the bijection of hom-sets, and often the unit and the counit.

## Abelianization

Let $G'$ be the commutator subgroup of a group $G$, and let $\pi_G \colon G \to G/G'$ be the quotient map. The [[abelianization|abelianization]] $G^{\mathrm{ab}} = G/G'$ is abelian, and by A3, @prop:hom-abelianization, each homomorphism from $G$ to an abelian group factors through $\pi_G$ in exactly one way. A homomorphism $f \colon G \to H$ sends commutators to commutators, so it induces $f^{\mathrm{ab}} \colon G^{\mathrm{ab}} \to H^{\mathrm{ab}}$, and this makes abelianization a functor (@prop:fnt-abelianization-natural).

::: proposition prop:adj-abelianization (Abelianization is a left adjoint)
Let $I \colon \mathsf{Ab} \to \mathsf{Grp}$ be the inclusion. Then $(-)^{\mathrm{ab}} \dashv I$, with the bijection
$$ \mathsf{Ab}(G^{\mathrm{ab}}, A) \to \mathsf{Grp}(G, I(A)), \qquad h \mapsto h \circ \pi_G . $$
The unit is $\pi_G \colon G \to G^{\mathrm{ab}}$, and the counit $\varepsilon_A \colon A^{\mathrm{ab}} \to A$ is the isomorphism $A/\{0\} \cong A$.
:::

::: proof
By part 3 of A3, @prop:hom-abelianization, the quotient map $\pi_G$ is a universal arrow from $G$ to $I$. So @thm:adj-universal-arrows gives a left adjoint, with the unit $\pi$. The functor that the theorem builds sends $f$ to the one homomorphism $h$ with $h \circ \pi_G = \pi_H \circ f$, and this is $f^{\mathrm{ab}}$. For an abelian group $A$ the commutator subgroup is trivial. By @thm:adj-unit-counit, the counit $\varepsilon_A$ is the transpose of $1_A$: the homomorphism $A^{\mathrm{ab}} \to A$ with $\varepsilon_A \circ \pi_A = 1_A$. Since $\pi_A$ is the isomorphism $A \to A/\{0\}$, $\varepsilon_A$ is its inverse.
:::

::: lean prop:adj-abelianization
:::

For example, $S_3^{\mathrm{ab}} = S_3/A_3 \cong \mathbb{Z}/2$, the sign. So the homomorphisms from $S_3$ to an abelian group $A$ are the homomorphisms $\mathbb{Z}/2 \to A$, one for each element $a$ of $A$ with $2a = 0$. The free group on $S$ has the abelianization $\mathbb{Z}^{(S)}$, as @sec:adj-preserves shows by composing adjunctions.

## The group ring and the units

For a ring $R$, the units form a group $R^{\times}$, the [[group-of-units|group of units]], and a ring homomorphism sends units to units. So $R \mapsto R^{\times}$ is a functor $\mathsf{Ring} \to \mathsf{Grp}$. It has a left adjoint.

Let $G$ be a group. The group ring $\mathbb{Z}[G]$ is the free abelian group $\mathbb{Z}^{(G)}$, with the basis $e_g$ for $g \in G$, and with the product
$$ \Big(\sum_g a_g e_g\Big) \Big(\sum_h b_h e_h\Big) = \sum_{g, h} a_g b_h \, e_{gh} . $$
The product is bilinear, it is associative since $G$ is, and $e_1$, for the identity $1$ of $G$, is its identity. So $\mathbb{Z}[G]$ is a ring, commutative exactly when $G$ is abelian. Each $e_g$ is a unit, with the inverse $e_{g^{-1}}$. @exr:adj-group-ring shows that a ring homomorphism $\mathbb{Z}[G] \to R$ is the same as a group homomorphism $G \to R^{\times}$, so that $\mathbb{Z}[G] \dashv (-)^{\times}$. For example, write the group $\mathbb{Z}/n$ additively, so that $e_0$ is the identity of $\mathbb{Z}[\mathbb{Z}/n]$. A homomorphism from $\mathbb{Z}[\mathbb{Z}/n]$ to a commutative ring $R$ is an element $u \in R$ with $u^n = 1$, the image of the basis element $e_1$ of the generator $1$ of $\mathbb{Z}/n$. A homomorphism from $\mathbb{Z}[x]/(x^n - 1)$ to $R$ is the same thing, by A4, @prop:pring-universal. So the two rings represent the same functor on $\mathsf{CRing}$, and $\mathbb{Z}[\mathbb{Z}/n] \cong \mathbb{Z}[x]/(x^n - 1)$ by @cor:yon-iso, applied in the opposite category.

## Discrete, forgetful and indiscrete

The forgetful functor $U \colon \mathsf{Top} \to \mathsf{Set}$ has a left adjoint and a right adjoint. For a set $S$, let $D(S)$ be $S$ with the [[discrete-topology|discrete topology]], in which every subset is open, and let $I(S)$ be $S$ with the [[indiscrete-topology|indiscrete topology]], in which only $\varnothing$ and $S$ are open. A map of sets $S \to T$ is continuous both as $D(S) \to D(T)$ and as $I(S) \to I(T)$, so $D$ and $I$ are functors $\mathsf{Set} \to \mathsf{Top}$.

::: proposition prop:adj-discrete-indiscrete (Discrete and indiscrete spaces)
There are adjunctions $D \dashv U \dashv I$. For a set $S$ and a space $X$,
$$ \mathsf{Top}(D(S), X) = \mathsf{Set}(S, U(X)) , \qquad \mathsf{Set}(U(X), S) = \mathsf{Top}(X, I(S)) , $$
where both bijections send a map to itself.
:::

::: proof
Every map $f \colon D(S) \to X$ is continuous, since $f^{-1}(V)$ is open in $D(S)$ for every $V$. Every map $g \colon X \to I(S)$ is continuous, since $g^{-1}(\varnothing) = \varnothing$ and $g^{-1}(S) = X$ are open. So in both equations the two sides hold the same maps. The bijections are identities, so the naturality says that composing with a continuous map $u$ and then forgetting the topology is the same as forgetting first and then composing with $U(u)$. This holds since $U$ does not change the maps.
:::

::: lean prop:adj-discrete-indiscrete
:::

The unit of $D \dashv U$ is the identity map $S \to U(D(S))$, and the counit $D(U(X)) \to X$ is the identity map of the points, which is continuous from the discrete topology to the topology of $X$. For $U \dashv I$ the unit is the identity map $X \to I(U(X))$, continuous into the indiscrete topology. @fig:adj-gallery draws the three functors, with the symbol $\bot$ between two functors when the upper one is left adjoint to the lower one.

::: figure fig:adj-gallery {fig=f6-adj-gallery width=0.6}
The three functors $D \dashv U \dashv I$ between sets and spaces. The discrete functor $D$ and the indiscrete functor $I$ go from $\mathsf{Set}$ to $\mathsf{Top}$, and the forgetful functor $U$ goes back. $D$ is left adjoint to $U$, and $U$ is left adjoint to $I$. The program lists all topologies on sets with at most $3$ points: there are $1$, $1$, $4$ and $29$ of them. For each space $X$ and each set $S$ with at most $3$ elements, it counts the continuous maps $D(S) \to X$ and $X \to I(S)$, and checks that they are all the maps of sets $S \to U(X)$ and $U(X) \to S$.
:::

The discrete functor $D$ has no left adjoint on all of $\mathsf{Top}$, by @sec:adj-preserves. On the locally path-connected spaces it has one. A continuous map from such a space $X$ to a discrete space is constant on each [[path-component|path component]], so it is a map from the set $\pi_0(X)$ of the path components. Conversely, the path components of such a space are open, so each map that is constant on them is continuous (@exr:adj-pi0).

## The diagonal, the product and the coproduct

Let $\mathcal{C}$ be a category, and let $\Delta \colon \mathcal{C} \to \mathcal{C} \times \mathcal{C}$ be the diagonal functor, with $\Delta(Z) = (Z, Z)$ and $\Delta(f) = (f, f)$. A morphism $\Delta(Z) \to (X, Y)$ in $\mathcal{C} \times \mathcal{C}$ is a pair of morphisms $Z \to X$ and $Z \to Y$. By @def:lim-product, such pairs correspond to the morphisms $Z \to X \times Y$, by $(f, g) \mapsto \langle f, g \rangle$. So
$$ (\mathcal{C} \times \mathcal{C})(\Delta(Z), (X, Y)) \cong \mathcal{C}(Z, X \times Y) . $$
When $\mathcal{C}$ has binary products, a choice of a product for each pair is a functor $\times \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, by @thm:adj-universal-arrows in its dual form, and $\Delta \dashv \times$. In the same way, when $\mathcal{C}$ has binary coproducts, $\sqcup \dashv \Delta$:
$$ \mathcal{C}(X \sqcup Y, Z) \cong (\mathcal{C} \times \mathcal{C})((X, Y), \Delta(Z)) , \qquad [f, g] \mapsto (f, g) . $$
The counit of $\Delta \dashv \times$ at $(X, Y)$ is the pair of projections $(p_X, p_Y) \colon \Delta(X \times Y) \to (X, Y)$, and its unit at $Z$ is the diagonal map $\langle 1_Z, 1_Z \rangle \colon Z \to Z \times Z$. @fig:adj-diagonal draws both adjunctions.

::: figure fig:adj-diagonal {fig=f6-adj-diagonal width=0.85}
The coproduct, the diagonal and the product: $\sqcup \dashv \Delta \dashv \times$. Left: a pair of maps $X \to Z$ and $Y \to Z$, a morphism $(X, Y) \to \Delta(Z)$ of $\mathsf{Set} \times \mathsf{Set}$, is one map $X \sqcup Y \to Z$. Right: a pair of maps $Z \to X$ and $Z \to Y$, a morphism $\Delta(Z) \to (X, Y)$, is one map $Z \to X \times Y$. The program takes all sets $X$, $Y$, $Z$ with at most $3$ elements. It checks that the maps $X \sqcup Y \to Z$, with $X \sqcup Y = (X \times \{1\}) \cup (Y \times \{2\})$, correspond one to one to the pairs of maps $X \to Z$ and $Y \to Z$ by restriction. It also checks that the maps $Z \to X \times Y$ correspond to the pairs $Z \to X$ and $Z \to Y$ by the two projections.
:::

In $\mathsf{Set}$ the left adjoint is the disjoint union and the right adjoint is the cartesian product. In $\mathsf{Ab}$ both are the direct sum $X \oplus Y$, with different units and counits. In the category of a poset, both adjoints of the diagonal exist exactly when the poset has all binary meets and joins.

## Exponentials

In $\mathsf{Set}$, a map of two variables is a map of one variable whose values are maps. For sets $X$, $Y$ and $Z$, let $Z^Y$ be the set of all maps $Y \to Z$. A map $f \colon X \times Y \to Z$ gives its curried form $\hat f \colon X \to Z^Y$, with $\hat f(x)(y) = f(x, y)$.

::: proposition prop:adj-exponential (The exponential law as an adjunction)
1. For each set $Y$, the functor $- \times Y \colon \mathsf{Set} \to \mathsf{Set}$ is left adjoint to $(-)^Y$, with the bijection $f \mapsto \hat f$ from $\mathsf{Set}(X \times Y, Z)$ to $\mathsf{Set}(X, Z^Y)$.
2. Let $Y$ be a locally compact Hausdorff space, and let $C(Y, Z)$ be the space of the continuous maps $Y \to Z$ with the compact-open topology. Then $- \times Y \colon \mathsf{Top} \to \mathsf{Top}$ is left adjoint to $C(Y, -)$, by the same bijection $f \mapsto \hat f$.
:::

::: proof
1. The inverse of $f \mapsto \hat f$ sends $g \colon X \to Z^Y$ to $(x, y) \mapsto g(x)(y)$. For $u \colon X' \to X$ and $k \colon Z \to Z'$, both sides of @eq:adj-natural send $(x', y)$ to $k(f(u(x'), y))$, so the bijection is natural.
2. By part 1 of G1, @thm:fsp-exponential-law, if $f$ is continuous then each $\hat f(x)$ is continuous and $\hat f \colon X \to C(Y, Z)$ is continuous. By part 2 of that theorem, for $Y$ locally compact Hausdorff, a continuous $g \colon X \to C(Y, Z)$ is $\hat f$ for the continuous map $f(x, y) = g(x)(y)$. So $f \mapsto \hat f$ is a bijection between the continuous maps. The naturality is the computation of part 1, since $C(Y, k)$ is composition with $k$ and $u \times 1_Y$ is continuous.
:::

::: lean prop:adj-exponential
:::

The counit at $Z$ is the evaluation map $\mathrm{ev} \colon Z^Y \times Y \to Z$, $(g, y) \mapsto g(y)$, the transpose of $1_{Z^Y}$. The unit at $X$ is $X \to (X \times Y)^Y$, $x \mapsto (y \mapsto (x, y))$. By @eq:adj-transpose, each $f \colon X \times Y \to Z$ is $\mathrm{ev} \circ (\hat f \times 1_Y)$, and @fig:adj-exponential shows this for three small sets. The proposition gives the count $|Z|^{|X| |Y|} = (|Z|^{|Y|})^{|X|}$ for finite sets.

::: figure fig:adj-exponential {fig=f6-adj-exponential width=0.85}
A map $X \times Y \to Z$ and its curried form, on finite sets. Left: a map $f \colon X \times Y \to Z$ factors as $\mathrm{ev} \circ (\hat f \times 1_Y)$, where $\mathrm{ev} \colon Z^Y \times Y \to Z$ evaluates and $\hat f \colon X \to Z^Y$ is the curried form. The arrow $\hat f \times 1_Y$ is dashed. Right: $X = \{0, 1, 2\}$, $Y = \{0, 1\}$ and $Z = \{0, 1\}$, with $f(x, y) = 1$ when $x + y$ is odd. The grid shows the values of $f$, a filled dot for $1$, and each column is the map $\hat f(x) \colon Y \to Z$. The program checks that currying is a bijection from the $2^6 = 64$ maps $X \times Y \to Z$ to the $(2^2)^3 = 64$ maps $X \to Z^Y$, and that $\mathrm{ev} \circ (\hat f \times 1_Y) = f$ for each $f$. It also checks the naturality in $X$: for $u \colon X' \to X$, the curried form of $f \circ (u \times 1_Y)$ is $\hat f \circ u$.
:::

The second part of @prop:adj-exponential is the exponential law of G1 in the language of adjunctions. For some spaces $Y$, such as $\mathbb{Q}$, the functor $- \times Y$ has no right adjoint on $\mathsf{Top}$. The product with $\mathbb{Q}$ does not preserve some quotient maps, and @sec:adj-preserves shows that a left adjoint preserves colimits, such as quotients.

The same pattern holds for vector spaces. Let $V$ be a vector space over a field $K$, and let $\operatorname{Hom}(V, W)$ be the space of linear maps $V \to W$. A linear map $U \otimes V \to W$ is a bilinear map $U \times V \to W$, by the definition of the [[tensor-product|tensor product]] (A2, @thm:tp-universal). A bilinear map $\beta$ is a linear map $u \mapsto \beta(u, -)$ from $U$ to $\operatorname{Hom}(V, W)$. So
$$ \mathsf{Vect}_K(U \otimes V, W) \cong \mathsf{Vect}_K(U, \operatorname{Hom}(V, W)) , $$
naturally in $U$ and $W$, and $- \otimes V \dashv \operatorname{Hom}(V, -)$.

## Images and inverse images

A poset is a category, with one morphism $x \to y$ when $x \le y$, and a monotone map is a functor. Between posets, every square of morphisms commutes, so the naturality of an adjunction holds by itself. An adjunction $F \dashv G$ of monotone maps says
$$ F(x) \le y \iff x \le G(y) . $$

Let $f \colon X \to Y$ be a map of sets, and order the subsets of $X$ and of $Y$ by inclusion. The [[set-image|image]] $f_\ast(A) = f(A)$ and the [[preimage|inverse image]] $f^\ast(B) = f^{-1}(B)$ are monotone, and
$$ f(A) \subseteq B \iff A \subseteq f^{-1}(B) , $$
since both say that $f(a) \in B$ for each $a \in A$. So $f_\ast \dashv f^\ast$. The inverse image has a right adjoint too. Let $\forall_f(A) = \{y \in Y : f^{-1}(\{y\}) \subseteq A\}$. Then $f^{-1}(B) \subseteq A$ holds exactly when each $y \in B$ has its fibre in $A$, that is, when $B \subseteq \forall_f(A)$. So $f_\ast \dashv f^\ast \dashv \forall_f$.

For the projection $f \colon X \times Y \to Y$, a subset $A$ of $X \times Y$ is a relation. Then $f_\ast(A)$ is the set of the $y$ with $(x, y) \in A$ for some $x$, and $\forall_f(A)$ is the set of the $y$ with $(x, y) \in A$ for all $x$. The two quantifiers of logic are the two adjoints of the inverse image, an observation of Lawvere (@exr:adj-lawvere). @sec:adj-galois studies adjunctions between posets in general.

::: check chk:adj-gallery
1. Compute the abelianization of the quaternion group $Q_8$, and count the homomorphisms from $Q_8$ to $\mathbb{Z}/4$.
2. Let $f \colon \{1, 2, 3\} \to \{a, b\}$ send $1, 2$ to $a$ and $3$ to $b$. Compute $f_\ast(\{1\})$, $f^\ast(\{a\})$, $\forall_f(\{1, 3\})$ and $\forall_f(\{1, 2\})$.
3. Let $Y = \{0, 1\}$. Describe the unit $X \to (X \times Y)^Y$ at $X = \{\ast\}$, and count the maps $X \times Y \to Z$ for $|X| = 2$ and $|Z| = 3$.
:::
