---
title: Contravariant functors
---

Some constructions reverse arrows. A linear map $T \colon V \to W$ gives the dual map $T' \colon W^{*} \to V^{*}$, which goes from the dual of the target to the dual of the source. A map of sets $f \colon X \to Y$ pulls a subset of $Y$ back to a subset of $X$. Such a rule is a functor out of the opposite category.

## The definition

::: definition def:fnt-contravariant (Contravariant functor)
A **contravariant functor** from $\mathcal{C}$ to $\mathcal{D}$ is a functor $F \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{D}$.
:::

::: lean def:fnt-contravariant
:::

Written out, a contravariant functor assigns to each object $X$ an object $F(X)$, and to each $f \colon X \to Y$ of $\mathcal{C}$ a morphism $F(f) \colon F(Y) \to F(X)$, such that
$$ F(1_X) = 1_{F(X)} , \qquad F(g \circ f) = F(f) \circ F(g) . $$
The order of the composite is reversed, since $g \circ f$ in $\mathcal{C}$ is $f \circ g$ in $\mathcal{C}^{\mathrm{op}}$. A functor in the sense of @def:fnt-functor is called covariant when we want to stress the difference.

## Examples

::: example ex:fnt-contravariant (Contravariant functors)
1. *Dual space.* Send a vector space $V$ over $K$ to its dual space $V^{*}$, and a linear map $T \colon V \to W$ to its dual map $T' \colon W^{*} \to V^{*}$, $T'(\varphi) = \varphi \circ T$ (A2, @def:dual-map). Then $(S \circ T)'(\varphi) = \varphi \circ S \circ T = T'(S'(\varphi))$, so $(S \circ T)' = T' \circ S'$, and $1_V' = 1_{V^{*}}$. This is a functor $\mathsf{Vect}_K^{\mathrm{op}} \to \mathsf{Vect}_K$.
2. *Inverse image.* Send a set $X$ to $\mathcal{P}(X)$, and a map $f \colon X \to Y$ to the map $\mathcal{P}(Y) \to \mathcal{P}(X)$, $T \mapsto f^{-1}(T)$. Since $(g \circ f)^{-1}(T) = f^{-1}(g^{-1}(T))$, this is a functor $\mathsf{Set}^{\mathrm{op}} \to \mathsf{Set}$, the contravariant power set functor.
3. *Open sets.* Send a space $X$ to the set of its open sets, ordered by inclusion. A continuous map $f \colon X \to Y$ gives $U \mapsto f^{-1}(U)$ from the open sets of $Y$ to the open sets of $X$, and this map is monotone. This is a functor $\mathsf{Top}^{\mathrm{op}} \to \mathsf{Pos}$.
4. *Functions on a space.* Send a space $X$ to the ring $C(X, \mathbb{R})$ of continuous functions $X \to \mathbb{R}$, with the pointwise sum and product. A continuous map $f \colon X \to Y$ gives the map $C(Y, \mathbb{R}) \to C(X, \mathbb{R})$, $\varphi \mapsto \varphi \circ f$. It is a ring homomorphism, since $(\varphi \psi) \circ f = (\varphi \circ f)(\psi \circ f)$. This is a functor $\mathsf{Top}^{\mathrm{op}} \to \mathsf{CRing}$.
:::

In bases, the dual map has the transposed matrix. So part 1 says that $(BA)^{\mathsf T} = A^{\mathsf T} B^{\mathsf T}$, which A1 proved by computing entries. @fig:fnt-dual draws the reversal. @fig:fnt-power-set compares the two power set functors on one map: the direct image goes forward and the inverse image goes back.

::: figure fig:fnt-dual {fig=f6-fnt-dual width=0.85}
The dual space as a functor that reverses arrows. Top: linear maps $A \colon U \to V$ and $B \colon V \to W$. Bottom: their duals $A' \colon V^{*} \to U^{*}$ and $B' \colon W^{*} \to V^{*}$, and $(BA)' = A' B'$. The program checks the defining property $(A' \varphi)(u) = \varphi(Au)$ and the law $(BA)^{\mathsf T} = A^{\mathsf T} B^{\mathsf T}$ for a $3 \times 2$ and a $2 \times 3$ matrix over $\mathbb{Q}$.
:::

::: figure fig:fnt-power-set {fig=f6-fnt-power-set width=0.9}
The two power set functors on the map $f \colon \{1, 2, 3\} \to \{a, b\}$ with $f(1) = f(2) = a$ and $f(3) = b$. The direct image sends $\{1, 2\}$ to $\{a\}$, and the inverse image sends $\{b\}$ to $\{3\}$. The program checks both functor laws for all maps between sets with at most three elements.
:::

The direct image and the inverse image differ in what they keep. The inverse image keeps unions, intersections and complements, and the direct image keeps only unions. So $T \mapsto f^{-1}(T)$ is a homomorphism of Boolean algebras, while $S \mapsto f(S)$ is not one.

## Hom-functors

Every object of a locally small category gives two functors to $\mathsf{Set}$, one of each kind.

::: definition def:fnt-hom-functors (Hom-functors)
Let $\mathcal{C}$ be locally small, and let $X$ be an object of $\mathcal{C}$.

1. The **hom-functor** $\operatorname{Hom}(X, -) \colon \mathcal{C} \to \mathsf{Set}$ sends $Y$ to $\operatorname{Hom}(X, Y)$, and $g \colon Y \to Y'$ to the map $h \mapsto g \circ h$.
2. The hom-functor $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ sends $Y$ to $\operatorname{Hom}(Y, X)$, and $f \colon Y' \to Y$ to the map $h \mapsto h \circ f$, from $\operatorname{Hom}(Y, X)$ to $\operatorname{Hom}(Y', X)$.
:::

::: lean def:fnt-hom-functors
:::

The laws are associativity and the identity laws of $\mathcal{C}$: $(g' \circ g) \circ h = g' \circ (g \circ h)$ and $1 \circ h = h$. The dash marks the place of the variable.

Hom-functors give back familiar functors. In $\mathsf{Set}$, $\operatorname{Hom}(\{\ast\}, Y)$ is in bijection with $Y$, and $\operatorname{Hom}(Y, \{0, 1\})$ is in bijection with $\mathcal{P}(Y)$, by the indicator function of a subset. Under the second bijection, $h \mapsto h \circ f$ is the inverse image. In $\mathsf{Vect}_K$, $\operatorname{Hom}(V, K)$ is the dual space and $h \mapsto h \circ T$ is the dual map. In $\mathsf{Grp}$, $\operatorname{Hom}(\mathbb{Z}, G)$ is in bijection with $G$, since a homomorphism from $\mathbb{Z}$ is fixed by the image of $1$. So the dual space, the inverse image and the underlying set are hom-functors in disguise. Chapter 4 studies functors that are isomorphic to a hom-functor.

::: check chk:fnt-contravariant
1. Let $T \colon \mathbb{R}^2 \to \mathbb{R}^2$ be the rotation by a right angle. What is the matrix of $T'$ in the dual basis?
2. Let $f \colon \mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$. Compute $f^{-1}$ of the set of the multiples of $3$, and the direct image of the same set.
3. In $\mathsf{Set}$, describe $\operatorname{Hom}(\{0, 1\}, Y)$ and the map $h \mapsto g \circ h$ for $g \colon Y \to Y'$.
:::
