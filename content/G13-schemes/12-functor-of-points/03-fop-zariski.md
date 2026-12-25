---
title: Zariski sheaves
---

## Points glue

Let $F$ be a contravariant functor from $S$-schemes to sets. For a morphism $g : T' \to T$ and $\xi \in F(T)$ we write $g^\ast\xi \in F(T')$ for the image of $\xi$, and $\xi|_{T'}$ if $g$ is the inclusion of an open subscheme. Which $F$ are of the form $h_X$? One condition is easy to see. Morphisms glue, so the elements of $F(T)$ must glue too (@fig:fop-sheaf).

::: definition def:fop-sheaf (Zariski sheaf)
The functor $F$ is a **Zariski sheaf** if the following holds for each $S$-scheme $T$ and each open cover $T = \bigcup_i T_i$. For every family $\xi_i \in F(T_i)$ with $\xi_i|_{T_i \cap T_j} = \xi_j|_{T_i \cap T_j}$ for all $i, j$ there is exactly one $\xi \in F(T)$ with $\xi|_{T_i} = \xi_i$ for all $i$.

A covariant functor $G$ on $k$-algebras is a *Zariski sheaf* if the following holds for all $a_1, \dots, a_r$ that generate the unit ideal of a $k$-algebra $A$. The map $G(A) \to \prod_i G(A_{a_i})$ is injective. Its image is the set of the families with $\xi_i = \xi_j$ in $G(A_{a_ia_j})$ for all $i, j$.
:::

::: lean def:fop-sheaf
:::

So $F$ is a sheaf on each scheme $T$, and these sheaves are compatible. For the empty scheme and the empty cover the condition says that $F(\varnothing)$ has one element. For the zero ring we take $r = 0$.

::: figure fig:fop-sheaf {fig=g13-fop-sheaf width=0.95}
Elements of $F$ over three open sets of $T$ that agree on the overlaps. The pieces are drawn at different heights to keep them apart. If $F$ is a Zariski sheaf, then they are the restrictions of exactly one element over $T$.
:::

::: proposition prop:fop-sheaf (Points glue) {lean="none: this library has part 1 only for schemes over the integers, and not part 2"}
1. For an $S$-scheme $X$ the functor $h_X$ is a Zariski sheaf. If $S = \operatorname{Spec} k$, then $A \mapsto X(A)$ is a Zariski sheaf on $k$-algebras.
2. Let $u : F \to G$ be a natural transformation of Zariski sheaves on $S$-schemes. If $u$ is bijective on $T$ for all affine schemes $T$, then it is bijective for all $T$.
:::

::: proof
1. The first statement is @prop:lrs-glue-morphisms: the morphisms $T_i \to X$ glue to exactly one morphism $T \to X$, and it respects the morphisms to $S$. For the second take $T = \operatorname{Spec} A$ and $T_i = D(a_i)$. These sets cover $T$ exactly when the $a_i$ generate the unit ideal, and $D(a_i) \cap D(a_j) = D(a_ia_j)$.
2. *Injective.* Let $\xi, \xi' \in F(T)$ have the same image. On each affine open set of $T$ they are equal, and these sets cover $T$. So $\xi = \xi'$. *Surjective.* Let $\eta \in G(T)$. For each affine open set $V \subseteq T$ there is exactly one $\xi_V \in F(V)$ with $u(\xi_V) = \eta|_V$. By uniqueness $\xi_V|_W = \xi_W$ for affine $W \subseteq V$. The affine open sets $W \subseteq V \cap V'$ cover $V \cap V'$, so $\xi_V$ and $\xi_{V'}$ agree there. Hence the $\xi_V$ glue to some $\xi \in F(T)$. The elements $u(\xi)$ and $\eta$ agree on each $V$, so they are equal.
:::

By the argument of part 2 an isomorphism of Zariski sheaves on affine schemes extends to all $S$-schemes. So such a sheaf is determined by its values on affine schemes, with their maps. We may define a functor on all schemes and compute with rings.

::: example ex:fop-not-sheaf (Vectors up to units do not glue)
For a scheme $T$ let $P(T)$ be the set of the pairs $(a, b)$ in $\Gamma(T, \mathcal{O}_T)^2$ such that at each point of $T$ one of $a, b$ is a unit, up to multiplication by units of $\Gamma(T, \mathcal{O}_T)$. This looks like the projective line. Let $B = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ and $\bar{w} = 1 - \sqrt{-5}$. By @exr:schm-class-group the class of $(2, w)$ over $D(2)$ and the class of $(\bar{w}, 3)$ over $D(3)$ agree on $D(6)$, and no element of $P(\operatorname{Spec} B)$ restricts to both. So $P$ is not a Zariski sheaf, and it is not the functor of a scheme.
:::

## Open pieces

The second condition says that $F$ is covered by functors of schemes. For this we need open subfunctors, without knowing a space.

::: definition def:fop-open-subfunctor (Open subfunctor) {lean="none: the definition is left to a later pass, with the results that use it"}
A *subfunctor* $F' \subseteq F$ gives a subset $F'(T) \subseteq F(T)$ for each $T$ such that $g^\ast$ sends $F'(T)$ to $F'(T')$ for each $g : T' \to T$. It is an **open subfunctor** if for each $T$ and each $\xi \in F(T)$ there is an open set $T_\xi \subseteq T$ with this property: for each $S$-morphism $g : T' \to T$
$$ g^\ast\xi \in F'(T') \iff g(T') \subseteq T_\xi . $$ {#eq:fop-open-subfunctor}
Open subfunctors $F_i$ *cover* $F$ if for each $T$ and $\xi \in F(T)$ the open sets that belong to the $F_i$ cover $T$.
:::

So $T_\xi$ is the largest open set on which $\xi$ lies in $F'$, and it also tests all morphisms into $T$. For $F = h_X$ and an open subscheme $U \subseteq X$ the functor $h_U$ is an open subfunctor. Here $\xi$ is a morphism $T \to X$, and $T_\xi = \xi^{-1}(U)$.

::: lemma lem:fop-field-test (Fields test a cover) {lean="none: the proof is long and is left to a later pass"}
Let the $F_i$ be open subfunctors of $F$. They cover $F$ if and only if $F(K) = \bigcup_i F_i(K)$ for each field $K$ with a morphism $\operatorname{Spec} K \to S$.
:::

::: proof
Suppose that the condition on fields holds. Let $\xi \in F(T)$ and $t \in T$. The pullback of $\xi$ along $\operatorname{Spec}\kappa(t) \to T$ (@prop:schm-points) lies in $F_i(\kappa(t))$ for some $i$. By @eq:fop-open-subfunctor the point $t$ lies in the open set of $F_i$. Conversely, if the $F_i$ cover $F$, take $T = \operatorname{Spec} K$. It has one point, so one of the open sets is $T$.
:::

This does not contradict @pit:fop-fields. The $F_i$ are open, and only then the fields decide.

## The theorem

As in F6 we call $F$ [[representable-functor|representable]] if it is isomorphic to $h_X$ for an $S$-scheme $X$. Equivalently there is a universal element $\xi \in F(X)$: for each $T$ and $\eta \in F(T)$ there is exactly one $g : T \to X$ with $g^\ast\xi = \eta$ (@prop:yon-universal). @fig:fop-open-cover shows the proof of the next theorem.

::: theorem thm:fop-representable (Functors with a cover by schemes) {lean="none: this library has it only for schemes over the integers, not over a general base"}
Let $F$ be a Zariski sheaf on $S$-schemes, and let $F_i$ ($i \in I$) be open subfunctors that cover $F$. If each $F_i$ is represented by an $S$-scheme $X_i$, then $F$ is represented by an $S$-scheme $X$. The $X_i$ are open subschemes of $X$ that cover $X$, and $X_i \cap X_j$ represents the subfunctor $F_i \cap F_j$.
:::

::: figure fig:fop-open-cover {fig=g13-fop-open-cover width=0.95}
The two halves of the proof. Left: the pieces $X_i$ are glued along the open sets $U_{ij}$ that represent $F_i \cap F_j$. Right: an element $\eta$ over $T$ cuts $T$ into open sets $T_i$, and each of them has a morphism to $X_i$.
:::

::: proof
*The gluing data.* Let $\xi_i \in F_i(X_i)$ be universal, and let $U_{ij} \subseteq X_i$ be the open set that belongs to $\xi_i$ and the open subfunctor $F_j$. The morphisms $g : T \to X_i$ correspond to the elements $g^\ast\xi_i$ of $F_i(T)$, and by @eq:fop-open-subfunctor those with $g(T) \subseteq U_{ij}$ correspond to $F_i(T) \cap F_j(T)$. So $U_{ij}$ with $\xi_i|_{U_{ij}}$ represents $F_i \cap F_j$, and so does $U_{ji}$ with $\xi_j|_{U_{ji}}$. By uniqueness (@thm:yon-unique) there is exactly one isomorphism
$$ \varphi_{ij} : U_{ij} \to U_{ji} \quad\text{with}\quad \varphi_{ij}^\ast\xi_j = \xi_i|_{U_{ij}} . $$ {#eq:fop-transition}
A morphism $g : T \to U_{ij}$ lands in $U_{il}$ exactly when $g^\ast\xi_i = (\varphi_{ij} \circ g)^\ast\xi_j$ lies in $F_l(T)$, hence exactly when $\varphi_{ij} \circ g$ lands in $U_{jl}$. So $\varphi_{ij}$ sends $U_{ij} \cap U_{il}$ onto $U_{ji} \cap U_{jl}$. On this set $\varphi_{jl} \circ \varphi_{ij}$ and $\varphi_{il}$ both pull $\xi_l$ back to $\xi_i$, and a morphism to $X_l$ is determined by this. So they are equal. Also $\varphi_{ii}$ is the identity of $U_{ii} = X_i$. By @thm:schm-glue the $X_i$ glue to a scheme $X$, with $X_i \cap X_j = U_{ij}$ in $X$, and the morphisms $X_i \to S$ glue too.

*From elements to morphisms.* Let $\eta \in F(T)$, and let $T_i \subseteq T$ be the open set that belongs to $\eta$ and $F_i$. The $T_i$ cover $T$. There is exactly one $g_i : T_i \to X_i$ with $g_i^\ast\xi_i = \eta|_{T_i}$. On $T_i \cap T_j$ the morphism $g_i$ lands in $U_{ij}$, and $\varphi_{ij} \circ g_i$ and $g_j$ both pull $\xi_j$ back to $\eta$. So they are equal, and $g_i$ and $g_j$ agree as morphisms to $X$. They glue to a morphism $\Psi(\eta) : T \to X$. For $T' \to T$ the preimages of the $T_i$ are the open sets of the pullback of $\eta$, so $\Psi$ is natural in $T$.

*The preimage of $X_i$.* Let $g = \Psi(\eta)$ and $t \in T$ with $g(t) \in X_i$, and let $t \in T_j$. Then $g_j(t) \in U_{ji}$, so the pullback of $\xi_j$ to $\operatorname{Spec}\kappa(t)$ lies in $F_i$. It is also the pullback of $\eta$. So $t \in T_i$, and $g^{-1}(X_i) = T_i$.

*$\Psi$ is bijective.* Let $g : T \to X$ be any morphism, let $T_i = g^{-1}(X_i)$, and let $g_i : T_i \to X_i$ be the restriction. We claim that
$$ \Psi(\eta) = g \iff \eta|_{T_i} = g_i^\ast\xi_i \ \text{ for all } i . $$ {#eq:fop-glue-element}
If $\Psi(\eta) = g$, then the open sets of $\eta$ are the $T_i$ by the last step, and the right side is the definition of $\Psi(\eta)$. If the right side holds, then $\eta|_{T_i} \in F_i(T_i)$. So $T_i$ is contained in the open set of $\eta$ and $F_i$, and there $\Psi(\eta)$ is the morphism to $X_i$ that pulls $\xi_i$ back to $\eta$. This is $g_i$.

The elements $g_i^\ast\xi_i$ agree on the overlaps. There $g_j = \varphi_{ij} \circ g_i$, so $g_j^\ast\xi_j = g_i^\ast\varphi_{ij}^\ast\xi_j = g_i^\ast\xi_i$ by @eq:fop-transition. Since $F$ is a Zariski sheaf, there is exactly one $\eta$ as in @eq:fop-glue-element. So $\Psi : F \to h_X$ is an isomorphism.
:::

The sheaf property occurs only in the last lines. Without it we still get a scheme $X$ and a map $\Psi$. For the functor $P$ of @ex:fop-not-sheaf the conditions "$a$ is a unit" and "$b$ is a unit" give two open subfunctors that cover $P$. Each is represented by $\mathbb{A}^1$, with the coordinate $b/a$ or $a/b$. The glued scheme is $\mathbb{P}^1$, but $\Psi : P(\operatorname{Spec} B) \to \mathbb{P}^1(B)$ is not surjective.

::: corollary cor:fop-local-base (Representable over the pieces of the base) {lean="none: the proof is long and is left to a later pass"}
Let $F$ be a Zariski sheaf on $S$-schemes and $S = \bigcup_i S_i$ an open cover. If the restriction of $F$ to the $S_i$-schemes is representable for each $i$, then $F$ is representable.
:::

::: proof
Let $F_i(T) = F(T)$ if $T \to S$ lands in $S_i$, and $F_i(T) = \varnothing$ otherwise. For $\xi \in F(T)$ the open set of $F_i$ is the preimage of $S_i$ in $T$. So the $F_i$ are open subfunctors that cover $F$. An $S_i$-scheme that represents the restriction of $F$ represents $F_i$ as an $S$-scheme. Now use @thm:fop-representable.
:::

::: check chk:fop-zariski
1. Let $F(T)$ be the set of the constant maps from the space $T$ to $\{ 0, 1 \}$. Which cover shows that $F$ is not a Zariski sheaf?
2. Let $F = \mathbb{A}^1$ and let $F'(T)$ be the set of the units in $\Gamma(T, \mathcal{O}_T)$. What is $T_\xi$ for $\xi \in \Gamma(T, \mathcal{O}_T)$?
3. Let $F'' \subseteq \mathbb{A}^1$ be the subfunctor with $F''(T) = \{ 0 \}$. Show that $F'(K) \cup F''(K) = F(K)$ for each field $K$. Why do $F'$ and $F''$ not cover $F$?
:::
