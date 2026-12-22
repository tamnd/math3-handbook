---
title: Uniqueness, composition and limits
---

This section proves three general facts. A functor has at most one left adjoint up to isomorphism. Adjunctions compose. A right adjoint preserves limits, and a left adjoint preserves colimits. The third fact is the main test for the existence of an adjoint.

## Adjoints are unique

::: theorem thm:adj-unique (Adjoints are unique)
Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor with two left adjoints $F$ and $F'$, with the units $\eta$ and $\eta'$. Then there is exactly one natural isomorphism $\theta \colon F \Rightarrow F'$ with $G(\theta_X) \circ \eta_X = \eta'_X$ for each object $X$. In the same way, two right adjoints of a functor are naturally isomorphic.
:::

::: proof
By @thm:adj-universal-arrows, $(F(X), \eta_X)$ and $(F'(X), \eta'_X)$ are both universal arrows from $X$ to $G$. So there is exactly one $\theta_X \colon F(X) \to F'(X)$ with $G(\theta_X) \circ \eta_X = \eta'_X$, and exactly one $\theta'_X \colon F'(X) \to F(X)$ with $G(\theta'_X) \circ \eta'_X = \eta_X$. Then $G(\theta'_X \circ \theta_X) \circ \eta_X = \eta_X$, and $1_{F(X)}$ has the same property, so $\theta'_X \circ \theta_X = 1_{F(X)}$ by the uniqueness. In the same way $\theta_X \circ \theta'_X = 1_{F'(X)}$, and $\theta_X$ is an isomorphism.

For the naturality, let $u \colon X \to X'$. By the naturality of $\eta$ and $\eta'$,
$$ G(F'(u) \circ \theta_X) \circ \eta_X = G(F'(u)) \circ \eta'_X = \eta'_{X'} \circ u , $$
$$ G(\theta_{X'} \circ F(u)) \circ \eta_X = G(\theta_{X'}) \circ \eta_{X'} \circ u = \eta'_{X'} \circ u . $$
Both $F'(u) \circ \theta_X$ and $\theta_{X'} \circ F(u)$ are morphisms $h \colon F(X) \to F'(X')$ with $G(h) \circ \eta_X = \eta'_{X'} \circ u$, so they are equal. The statement for right adjoints is the dual one, with universal arrows from $F$ to the objects $Y$.
:::

::: lean thm:adj-unique
:::

So we may speak of the left adjoint of a functor. Each description of a left adjoint gives the same object, up to a unique isomorphism that respects the units. For example, a free abelian group on $S$ can be built as $\mathbb{Z}^{(S)}$, as the free group modulo its commutator subgroup, or as the free $\mathbb{Z}$-module on $S$. @thm:adj-unique says that these three constructions agree, without any computation, once each is known to be a left adjoint of the same forgetful functor.

## Adjunctions compose

::: proposition prop:adj-compose (Composition of adjunctions)
Let $F \colon \mathcal{C} \to \mathcal{D}$ and $F' \colon \mathcal{D} \to \mathcal{E}$ be functors with adjunctions $F \dashv G$ and $F' \dashv G'$. Then $F' \circ F \dashv G \circ G'$, by the bijection
$$ \mathcal{E}(F'(F(X)), Z) \xrightarrow{\ \varphi'\ } \mathcal{D}(F(X), G'(Z)) \xrightarrow{\ \varphi\ } \mathcal{C}(X, G(G'(Z))) . $$
:::

::: proof
The composite of two bijections is a bijection. For $u \colon X_1 \to X$, $h \colon F'(F(X)) \to Z$ and $k \colon Z \to Z_1$, @eq:adj-natural for $\varphi'$, with $F(u)$ in the place of $u$, gives $\varphi'(k \circ h \circ F'(F(u))) = G'(k) \circ \varphi'(h) \circ F(u)$. Then @eq:adj-natural for $\varphi$, with $G'(k)$ in the place of $k$, gives
$$ \varphi(\varphi'(k \circ h \circ F'(F(u)))) = G(G'(k)) \circ \varphi(\varphi'(h)) \circ u , $$
which is @eq:adj-natural for the composite.
:::

::: lean prop:adj-compose
:::

Three instances show how @prop:adj-compose and @thm:adj-unique work together.

1. The free group functor $F \colon \mathsf{Set} \to \mathsf{Grp}$ is left adjoint to the forgetful functor $U$, and abelianization is left adjoint to the inclusion $I \colon \mathsf{Ab} \to \mathsf{Grp}$ (@prop:adj-abelianization). So $S \mapsto F(S)^{\mathrm{ab}}$ is left adjoint to $U \circ I$, the forgetful functor of abelian groups. The free abelian group $\mathbb{Z}^{(S)}$ is left adjoint to the same functor (@ex:adj-free-three). By @thm:adj-unique, $F(S)^{\mathrm{ab}} \cong \mathbb{Z}^{(S)}$, by the isomorphism that sends the class of each letter $s$ to $e_s$.
2. The group ring is left adjoint to the units (@sec:adj-gallery), so $S \mapsto \mathbb{Z}[F(S)]$ is left adjoint to $R \mapsto R^{\times}$, viewed as a set. A ring homomorphism $\mathbb{Z}[F(S)] \to R$ is a map from $S$ to the units of $R$. For $S = \{x\}$, $F(S) \cong \mathbb{Z}$, and the ring $\mathbb{Z}[\mathbb{Z}]$ is the ring of Laurent polynomials $\mathbb{Z}[x, x^{-1}]$, whose homomorphisms to a commutative ring $R$ are the units of $R$.
3. For sets $Y$ and $Y'$, the functor $(- \times Y) \times Y'$ is left adjoint to $((-)^{Y'})^Y$, by @prop:adj-exponential used twice. It is isomorphic to $- \times (Y \times Y')$, which is left adjoint to $(-)^{Y \times Y'}$. By @thm:adj-unique for right adjoints, $(Z^{Y'})^Y \cong Z^{Y \times Y'}$, naturally in $Z$.

## Right adjoints preserve limits

::: theorem thm:adj-preserves-limits (Right adjoints preserve limits)
Let $F \dashv G$ be an adjunction, with $G \colon \mathcal{D} \to \mathcal{C}$. Then $G$ preserves every limit that exists in $\mathcal{D}$, and $F$ preserves every colimit that exists in $\mathcal{C}$.
:::

::: proof
Let $D \colon J \to \mathcal{D}$ be a diagram with a limit $(L, p)$. Then $(G(L), G p)$ is a cone over $G \circ D$, since $G$ is a functor. Let $(T, t)$ be a cone over $G \circ D$, with $t_i \colon T \to G(D(i))$. For $u \colon i \to j$ in $J$, @eq:adj-natural-inverse gives
$$ D(u) \circ \varphi^{-1}(t_i) = \varphi^{-1}(G(D(u)) \circ t_i) = \varphi^{-1}(t_j) , $$
so the transposes $\varphi^{-1}(t_i) \colon F(T) \to D(i)$ form a cone over $D$. For $v \colon T \to G(L)$, @eq:adj-natural-inverse gives $\varphi^{-1}(G(p_i) \circ v) = p_i \circ \varphi^{-1}(v)$. Since $\varphi^{-1}$ is one to one, $G(p_i) \circ v = t_i$ holds exactly when $p_i \circ \varphi^{-1}(v) = \varphi^{-1}(t_i)$. By @def:lim-limit there is exactly one $m \colon F(T) \to L$ with $p_i \circ m = \varphi^{-1}(t_i)$ for all $i$. So $v = \varphi(m)$ is the one morphism with $G(p_i) \circ v = t_i$ for all $i$, and $(G(L), G p)$ is a limit of $G \circ D$. The statement for $F$ is the dual one.
:::

::: lean thm:adj-preserves-limits
:::

@fig:adj-preserves writes the proof as a chain of bijections, natural in $X$. The first and the third come from the adjunction, and the second from the limit, as in @prop:lim-representation.

::: figure fig:adj-preserves {fig=f6-adj-preserves width=0.9}
The proof that a right adjoint preserves limits, as a chain of bijections. Let $F \dashv G$, and let $D$ be a diagram in the codomain of $F$ with a limit. The morphisms $X \to G(\lim D)$ correspond to the morphisms $F(X) \to \lim D$ by the adjunction, and these correspond to the cones from $F(X)$ over $D$ by the limit. By the adjunction at each leg, these correspond to the cones from $X$ over $G \circ D$. So $G(\lim D)$, with the legs $G(p_i)$, is a limit of $G \circ D$. The program takes the adjunction $- \times Y \dashv (-)^Y$ on finite sets with $Y = \{0, 1\}$, and the parallel pair $f(b) = b \bmod 3$ and $g(b) = 2b \bmod 3$ from $B = \{0, \dots, 5\}$ to $C = \{0, 1, 2\}$. For each set $X$ with at most $2$ elements it builds the four sets of the chain and checks that they have the same size. For each $h \colon X \to E^Y$, with $E$ the equalizer, it also checks that the leg $x \mapsto (y \mapsto h(x)(y))$ into $B^Y$ is a cone from $X$ over $G \circ D$.
:::

This explains a pattern of Chapter 5. The forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ has a left adjoint, so it preserves limits, as @prop:lim-grp-creates showed by hand. The same holds for the forgetful functors of rings, modules and abelian groups. The functor $(-)^Y$ of @fig:adj-preserves preserves the equalizer $E = \{0, 3\}$ of $f$ and $g$: a map $Y \to B$ has both composites equal exactly when its values lie in $E$. In the other direction, abelianization is a left adjoint, so the abelianization of a free product $G \ast H$ is the coproduct $G^{\mathrm{ab}} \oplus H^{\mathrm{ab}}$ of abelian groups.

The limit itself is an adjoint. Let $\Delta \colon \mathcal{C} \to \mathcal{C}^J$ send an object to the constant diagram. A cone with the apex $T$ over $D$ is a natural transformation $\Delta(T) \Rightarrow D$, so the definition of a limit says that $\mathcal{C}^J(\Delta(T), D) \cong \mathcal{C}(T, \lim D)$. When every diagram of the shape $J$ has a limit, $\Delta \dashv \lim$, and in the same way $\operatorname{colim} \dashv \Delta$. For a discrete $J$ with two objects this is the adjunction $\Delta \dashv \times$ of @sec:adj-gallery.

## Functors without adjoints

The empty diagram has the terminal object as its limit and the initial object as its colimit. So a right adjoint sends a terminal object to a terminal object, and a left adjoint sends an initial object to an initial object. This gives quick proofs that some functors have no adjoint.

1. The forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ has no right adjoint. The trivial group is initial in $\mathsf{Grp}$, but $U$ sends it to a set with one point, which is not initial in $\mathsf{Set}$.
2. The free group functor $F \colon \mathsf{Set} \to \mathsf{Grp}$ has no left adjoint. The one-point set is terminal in $\mathsf{Set}$, but $F$ sends it to $\mathbb{Z}$, which is not terminal in $\mathsf{Grp}$.
3. The forgetful functor from fields to sets has no left adjoint. A left adjoint would send the empty set to an initial field, and by @prop:lim-fields there is no initial field. This is the argument of @sec:adj-free in the new language.

Products give a finer test. From here on, $D \colon \mathsf{Set} \to \mathsf{Top}$ is the discrete functor of @prop:adj-discrete-indiscrete, not a diagram. It is a left adjoint, so it preserves colimits. It preserves the terminal object and finite products, since a finite product of discrete spaces is discrete. But it does not preserve infinite products. The product $\{0, 1\}^{\mathbb{N}}$ in $\mathsf{Top}$ of the discrete spaces $\{0, 1\}$ has the product topology, in which each basic open set fixes only finitely many coordinates, so no point is open. If $D$ preserved this product, the map from $D(\{0, 1\}^{\mathbb{N}})$ to this product, which is the identity on the points, would be a homeomorphism. So $D$ is not a right adjoint.

The converse of @thm:adj-preserves-limits is nearly true. Freyd's adjoint functor theorem says that a functor from a complete locally small category that preserves limits has a left adjoint, if it satisfies a size condition, the solution set condition [@freyd1964]. Chapter 7 proves it.

::: check chk:adj-preserves
1. The polynomial ring $\mathbb{Z}[S]$ is left adjoint to the forgetful functor $\mathsf{CRing} \to \mathsf{Set}$, and $\mathbb{Z}[S] \otimes \mathbb{Z}[T]$ is a coproduct in $\mathsf{CRing}$. Use @thm:adj-preserves-limits to show that $\mathbb{Z}[S] \otimes \mathbb{Z}[T] \cong \mathbb{Z}[S \sqcup T]$.
2. Does the inclusion $I \colon \mathsf{Ab} \to \mathsf{Grp}$ have a right adjoint? Test it on the coproduct $\mathbb{Z} \oplus \mathbb{Z}$.
3. The forgetful functor $U \colon \mathsf{Top} \to \mathsf{Set}$ has both adjoints. Which limits and colimits does it preserve?
:::
