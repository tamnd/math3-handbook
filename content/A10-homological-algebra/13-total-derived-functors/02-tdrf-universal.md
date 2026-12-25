---
title: The universal property
---

## The best functor on the derived category

Let $\mathcal{A}$ be an abelian category, and let $\mathcal{K}$ be $\mathsf{K}(\mathcal{A})$, $\mathsf{K}^+(\mathcal{A})$ or $\mathsf{K}^-(\mathcal{A})$. Let $Q\colon \mathcal{K} \to \mathcal{D}$ be the quotient by the acyclic complexes, so $\mathcal{D}$ is $\mathsf{D}(\mathcal{A})$, $\mathsf{D}^+(\mathcal{A})$ or $\mathsf{D}^-(\mathcal{A})$. Let $F\colon \mathcal{K} \to \mathcal{T}$ be a triangulated functor. If $F$ does not send acyclic complexes to $0$, no functor $G$ satisfies $GQ = F$. We ask for the functor that is nearest to $F$ on one side (@fig:tdrf-universal).

::: definition def:tdrf-right (Total derived functors)
A **total derived functor** of $F$ on the right is a functor $\mathbf{R}F\colon \mathcal{D} \to \mathcal{T}$ with a natural transformation $\eta\colon F \to \mathbf{R}F \circ Q$ of the following kind. For each functor $G\colon \mathcal{D} \to \mathcal{T}$ and each natural $\theta\colon F \to G \circ Q$ there is exactly one natural $\bar\theta\colon \mathbf{R}F \to G$ with
$$ \theta_A = \bar\theta_A \circ \eta_A \quad \text{for all } A . $$ {#eq:tdrf-universal}
A total derived functor on the left is a functor $\mathbf{L}F$ with $\varepsilon\colon \mathbf{L}F \circ Q \to F$, such that each $G \circ Q \to F$ factors through $\varepsilon$ in exactly one way.
:::

::: lean def:tdrf-right
:::

::: figure fig:tdrf-universal {fig=a10-tdrf-universal width=0.9}
The universal property. The triangle does not commute, but $\eta$ goes from $F$ to the detour through $\mathcal{D}$. Every other detour $G$ with a transformation $\theta$ gets it from $\mathbf{R}F$.
:::

So $\mathbf{R}F$ is unique up to a unique isomorphism. In the language of F6 it is the left Kan extension of $F$ along $Q$ (@def:kan-left), and $\mathbf{L}F$ is the right Kan extension. For an additive functor $F\colon \mathcal{A} \to \mathcal{B}$ we write $\mathbf{R}F\colon \mathsf{D}^+(\mathcal{A}) \to \mathsf{D}(\mathcal{B})$ for the derived functor of $\mathsf{K}^+(\mathcal{A}) \to \mathsf{K}(\mathcal{B}) \to \mathsf{D}(\mathcal{B})$. In the same way $\mathbf{L}F$ starts at $\mathsf{D}^-(\mathcal{A})$.

## Existence

::: definition def:tdrf-adapted (Adapted class) {lean="none: Mathlib has no adapted classes for a triangulated functor"}
Let $\mathcal{L}$ be a class of objects of $\mathcal{K}$ that is closed under isomorphisms, shifts and third objects of triangles. It is an **adapted class for a functor** $F$ on the right if

1. for each object $A$ of $\mathcal{K}$ there is a quasi-isomorphism $A \to L$ with $L \in \mathcal{L}$;
2. $F(L) = 0$ for each acyclic $L \in \mathcal{L}$.

On the left the quasi-isomorphisms are $L \to A$.
:::

::: theorem thm:tdrf-existence (Existence of derived functors) {lean="none: this library has the statement only for injective objects, not for an adapted class"}
Let $\mathcal{L}$ be an adapted class for $F$ on the right.

1. $\mathbf{R}F$ exists, it is a triangulated functor, and $\eta_L$ is an isomorphism for $L \in \mathcal{L}$.
2. If $s\colon A \to L$ is a quasi-isomorphism with $L \in \mathcal{L}$, then $\mathbf{R}F(A) \cong F(L)$, and $\eta_A$ becomes $F(s)$.

The same holds on the left for quasi-isomorphisms $L \to A$.
:::

::: proof
We use two remarks. (a) If $Q(g) = 0$ for $g\colon A \to B$, there is a quasi-isomorphism $r\colon B \to N$ with $N \in \mathcal{L}$ and $rg = 0$ in $\mathcal{K}$. By @thm:tria-fractions $gt = 0$ for a quasi-isomorphism $t$. So $g$ factors through the third object $C$ of $t$, as $A \to C \xrightarrow{h} B$. Since $C$ is acyclic, the morphism from $B$ to the third object of $h$ is a quasi-isomorphism, and its composite with $g$ is $0$. Now go on to an object of $\mathcal{L}$. (b) $F(s)$ is an isomorphism for each quasi-isomorphism $s$ between objects of $\mathcal{L}$, because the third object of $s$ is acyclic and in $\mathcal{L}$.

*The quotient of $\mathcal{L}$.* Let $\mathcal{L}_0$ be the class of acyclic objects in $\mathcal{L}$. By @thm:tria-verdier-quotient the restriction of $F$ to $\mathcal{L}$ is $\bar{F}Q_{\mathcal{L}}$ with a triangulated functor $\bar{F}\colon \mathcal{L}/\mathcal{L}_0 \to \mathcal{T}$. The inclusion gives a triangulated functor $J\colon \mathcal{L}/\mathcal{L}_0 \to \mathcal{D}$.

*$J$ is an equivalence.* Every object of $\mathcal{D}$ is isomorphic to some $L$ by condition 1. A morphism $L \to M$ in $\mathcal{D}$ is a roof $L \xrightarrow{g} Y \xleftarrow{t} M$ with a quasi-isomorphism $t$ (@prop:dcat-roofs). Take a quasi-isomorphism $r\colon Y \to N$ with $N \in \mathcal{L}$. Then $L \xrightarrow{rg} N \xleftarrow{rt} M$ is the same morphism, and it comes from $\mathcal{L}/\mathcal{L}_0$. So $J$ is full. A morphism of $\mathcal{L}/\mathcal{L}_0$ is $g$ times the inverse of a quasi-isomorphism. If it is $0$ in $\mathcal{D}$, then $Q(g) = 0$, and $rg = 0$ as in (a). As $r$ is invertible in $\mathcal{L}/\mathcal{L}_0$, also $g = 0$ there, and $J$ is faithful.

*The functor.* For each $A$ choose a quasi-isomorphism $s_A\colon A \to L_A$ with $L_A \in \mathcal{L}$, and $s_L = 1$ for $L \in \mathcal{L}$. There is exactly one functor $P\colon \mathcal{D} \to \mathcal{L}/\mathcal{L}_0$ with $P(A) = L_A$ for which the $Q(s_A)$ are a natural isomorphism $1 \to JP$. It is an adjoint of $J$, so it is triangulated by @thm:tria-adjoint. Put
$$ \mathbf{R}F = \bar{F}P, \qquad \eta_A = F(s_A)\colon F(A) \to F(L_A) . $$ {#eq:tdrf-formula}

*$\eta$ is natural.* Let $f\colon A \to B$ be a morphism of $\mathcal{K}$. Write $P(f)$ as a roof $L_A \xrightarrow{g} M \xleftarrow{t} L_B$ in $\mathcal{L}$. Then $gs_A$ and $ts_Bf$ are equal in $\mathcal{D}$. By (a) they are equal in $\mathcal{K}$ after we enlarge $M$. So $F(g)F(s_A) = F(t)F(s_B)F(f)$, and $F(t)$ is invertible by (b). This says $\mathbf{R}F(f)\eta_A = \eta_BF(f)$.

*The universal property.* Let $\theta\colon F \to GQ$ be natural. On $\mathcal{L}$ we must take $\bar\theta_L = \theta_L$, since $\eta_L = 1$. The isomorphism $Q(s_A)$ then fixes $\bar\theta_A$, because $P(s_A) = 1$:
$$ \bar\theta_A = G(s_A)^{-1} \circ \theta_{L_A} . $$ {#eq:tdrf-theta}
So there is at most one $\bar\theta$. On $\mathcal{L}$ the transformation $\theta$ is natural for the morphisms of $\mathcal{L}$ and for the inverses of quasi-isomorphisms, so it is a natural transformation $\bar{F} \to GJ$. So @eq:tdrf-theta is the natural composite $\bar{F}P \to GJP \cong G$. Finally $\bar\theta_A\eta_A = G(s_A)^{-1}\theta_{L_A}F(s_A) = \theta_A$.

Part 2 holds because we may choose $s_A = s$. The left side is the same statement for $\mathcal{A}^{\mathrm{op}}$.
:::

@fig:tdrf-recipe is the rule of computation.

::: figure fig:tdrf-recipe {fig=a10-tdrf-recipe width=0.95}
The recipe. Replace $A$ by an object $L$ of the adapted class, then apply $F$. If another object $L'$ is chosen, two quasi-isomorphisms $L \to N \leftarrow L'$ join it with $L$ inside the class, and $F$ makes them isomorphisms.
:::

The examples that we need are the following.

::: proposition prop:tdrf-classes (Four adapted classes) {lean="none: the statement uses adapted classes for a triangulated functor, which Mathlib does not have"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be an additive functor.

1. If $\mathcal{A}$ has enough injectives, the bounded below complexes of injectives are an adapted class for $F$ on $\mathsf{K}^+(\mathcal{A})$.
2. If also $F$ is left exact, the bounded below complexes of $F$-acyclic objects are one.
3. The K-injective complexes of modules are an adapted class for every triangulated functor on $\mathsf{K}(R)$.
4. On the left, the K-projective complexes of modules are an adapted class. If $\mathcal{A}$ has enough projectives, so are the bounded above complexes of projectives, and those of $F$-acyclic objects if $F$ is right exact.

In parts 1 and 2 the object $\mathbf{R}F(A)$ of an object $A$ of $\mathcal{A}$ has the cohomology $H^i(\mathbf{R}F(A)) = R^iF(A)$. For a complex these are the hyperderived functors of @def:grss-hyperderived.
:::

::: proof
The classes (up to isomorphism in $\mathcal{K}$) are closed under shifts and cones. The resolutions exist by @thm:resl-complex-injective and @thm:dcat-unbounded. An acyclic complex $L$ in part 1 or part 3 has $\operatorname{Hom}_{\mathcal{K}}(L, L) = 0$, so $L \cong 0$ and $F(L) \cong 0$. In part 2 use @lem:drvf-acyclic-complex. Part 4 is dual. The last statement is the formula $\mathbf{R}F(A) = F(I)$.
:::

A functor $\mathbf{R}F$ keeps more than the groups $R^iF(A)$. A short exact sequence gives a triangle, $\mathbf{R}F$ sends it to a triangle, and its cohomology sequence is that of @thm:drvf-long-exact. If $F$ is exact, all complexes are an adapted class, and $\mathbf{R}F = F$ (@exr:tdrf-exact).

::: example ex:tdrf-hom-two (An object that is not acyclic)
Let $F = \operatorname{Hom}(\mathbb{Z}/2, -)$ on abelian groups. Then $F(\mathbb{Z}) = 0$. The injective resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ gives $F(\mathbb{Q}) = 0$ and $F(\mathbb{Q}/\mathbb{Z}) = \mathbb{Z}/2$ in degree $1$. So $\mathbf{R}F(\mathbb{Z}) = \mathbb{Z}/2[-1]$, and $\eta_{\mathbb{Z}} = 0$ is far from an isomorphism.
:::

::: check chk:tdrf-universal
1. Let $F\colon \mathcal{K} \to \mathcal{T}$ send all acyclic complexes to $0$. Find $\mathbf{R}F$ and $\eta$ from the definition.
2. Compute $\mathbf{R}F(\mathbb{Z}/4)$ for $F = \operatorname{Hom}(\mathbb{Z}/2, -)$ from an injective resolution.
3. Why does condition 2 of @def:tdrf-adapted fail for the class of all complexes of abelian groups and $F = \operatorname{Hom}(\mathbb{Z}/2, -)$?
:::
