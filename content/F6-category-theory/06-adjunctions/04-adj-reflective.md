---
title: Reflective subcategories
---

In @prop:adj-abelianization the right adjoint is the inclusion of the abelian groups into the groups. The abelian groups form a [[full-subcategory|full subcategory]] of $\mathsf{Grp}$, and the left adjoint makes each group abelian in the best way. This section studies adjunctions of this kind.

::: definition def:adj-reflective (Reflective subcategory)
Let $\mathcal{A}$ be a full subcategory of a category $\mathcal{C}$, with the inclusion functor $I \colon \mathcal{A} \to \mathcal{C}$. Then $\mathcal{A}$ is a **reflective subcategory** of $\mathcal{C}$ when $I$ has a left adjoint $R \colon \mathcal{C} \to \mathcal{A}$. We call $R(X)$ the reflection of $X$ in $\mathcal{A}$.
:::

::: lean def:adj-reflective
:::

By @thm:adj-universal-arrows, $\mathcal{A}$ is reflective exactly when each object $X$ of $\mathcal{C}$ has a morphism $\eta_X \colon X \to R(X)$ into an object of $\mathcal{A}$ with one property. Each morphism from $X$ to an object of $\mathcal{A}$ factors through $\eta_X$ in exactly one way. The next theorem shows that the reflection does not change the objects of $\mathcal{A}$. It holds for every adjunction whose right adjoint is fully faithful.

::: theorem thm:adj-reflective (Fully faithful adjoints)
Let $F \dashv G$ be an adjunction, with $F \colon \mathcal{C} \to \mathcal{D}$, the unit $\eta$ and the counit $\varepsilon$.

1. $G$ is fully faithful exactly when each $\varepsilon_Y$ is an isomorphism.
2. $F$ is fully faithful exactly when each $\eta_X$ is an isomorphism.
:::

::: proof
1. Let $Y$ and $Y'$ be objects of $\mathcal{D}$, and let $b \colon Y \to Y'$. The counit is $\varepsilon_Y = \varphi^{-1}(1_{G(Y)})$. Put $u = 1$, $h = \varepsilon_Y$ and $k = b$ in @eq:adj-natural:
$$ \varphi(b \circ \varepsilon_Y) = G(b) \circ \varphi(\varepsilon_Y) = G(b) . $$
So the map $b \mapsto G(b)$ from $\mathcal{D}(Y, Y')$ to $\mathcal{C}(G(Y), G(Y'))$ is the map $\varepsilon_Y^\ast \colon b \mapsto b \circ \varepsilon_Y$, followed by the bijection $\varphi$. Thus $G$ is fully faithful exactly when $\varepsilon_Y^\ast \colon \mathcal{D}(Y, Y') \to \mathcal{D}(F(G(Y)), Y')$ is a bijection for all $Y$ and $Y'$. If $\varepsilon_Y$ is an isomorphism, then composition with $\varepsilon_Y^{-1}$ is the inverse of $\varepsilon_Y^\ast$. Conversely, let each $\varepsilon_Y^\ast$ be a bijection. With $Y' = F(G(Y))$ there is an $s \colon Y \to F(G(Y))$ with $s \circ \varepsilon_Y = 1_{F(G(Y))}$. Then $(\varepsilon_Y \circ s) \circ \varepsilon_Y = \varepsilon_Y = 1_Y \circ \varepsilon_Y$, and since $\varepsilon_Y^\ast$ is one to one for $Y' = Y$, $\varepsilon_Y \circ s = 1_Y$. So $\varepsilon_Y$ is an isomorphism with the inverse $s$.
2. Let $a \colon X \to X'$ in $\mathcal{C}$. The unit is $\eta_{X'} = \varphi(1_{F(X')})$. Put $k = 1$, $f = \eta_{X'}$ and $u = a$ in @eq:adj-natural-inverse: $\varphi^{-1}(\eta_{X'} \circ a) = F(a)$. So $a \mapsto F(a)$ is the map $a \mapsto \eta_{X'} \circ a$, followed by the bijection $\varphi^{-1}$. As in part 1, these maps are bijections for all $X$ and $X'$ exactly when each $\eta_{X'}$ is an isomorphism.
:::

::: lean thm:adj-reflective
:::

For a reflective subcategory, @thm:adj-reflective says that the counit $\varepsilon_A \colon R(I(A)) \to A$ is an isomorphism for each object $A$ of $\mathcal{A}$. By the second triangle identity, $I(\varepsilon_A) \circ \eta_{A} = 1_A$, so $\eta_A$ is an isomorphism too. An object already in $\mathcal{A}$ is its own reflection.

## Four reflections in algebra and topology

The abelian groups form a reflective subcategory of $\mathsf{Grp}$, with the reflection $G \mapsto G^{\mathrm{ab}}$ and the unit $\pi_G$. In @prop:adj-abelianization the counit is an isomorphism, as @thm:adj-reflective predicts.

The torsion-free abelian groups form a reflective subcategory of $\mathsf{Ab}$. Let $T(A)$ be the [[torsion-subgroup|torsion subgroup]] of an abelian group $A$, the set of the elements of finite order. The quotient $A/T(A)$ is torsion-free: if $n(a + T(A)) = 0$ with $n \ge 1$, then $na$ has a finite order $m$, so $mn a = 0$ and $a \in T(A)$. A homomorphism $f \colon A \to B$ into a torsion-free group sends an element of finite order to an element of finite order, which is $0$. So $f$ is zero on $T(A)$, and it factors through the quotient map $A \to A/T(A)$ in exactly one way. For example, the reflection of $\mathbb{Z} \oplus \mathbb{Z}/6$ is $\mathbb{Z}$.

The Hausdorff spaces form a reflective subcategory $\mathsf{Haus}$ of $\mathsf{Top}$. The reflection identifies the points that no continuous map into a [[hausdorff-space|Hausdorff space]] can separate.

::: proposition prop:adj-hausdorff (The Hausdorff reflection)
Let $X$ be a topological space, and let $E$ be the set of the equivalence relations ${\sim}$ on $X$ such that the quotient space $X/{\sim}$ is a Hausdorff space. Let $R$ be the intersection of all the relations in $E$, and let $q \colon X \to X/R$ be the quotient map. Then $X/R$ is a Hausdorff space, and each continuous map $f \colon X \to H$ into a Hausdorff space $H$ is $\bar f \circ q$ for exactly one continuous map $\bar f \colon X/R \to H$.
:::

::: proof
For ${\sim}$ in $E$, the quotient map $X \to X/{\sim}$ is constant on each class of $R$, so it factors through $q$ by a continuous map $X/R \to X/{\sim}$ (G1, @thm:spq-quotient-universal). Together these maps give a continuous map $j \colon X/R \to \prod_{\sim \in E} X/{\sim}$ (@thm:spq-product-universal). The map $j$ is one to one: if two classes of $R$ have the same image, then their points are related by every ${\sim}$ in $E$, so they are related by $R$. A product of Hausdorff spaces is a Hausdorff space, and a space with a continuous injection into a Hausdorff space is a Hausdorff space, since disjoint open sets pull back to disjoint open sets. So $X/R$ is a Hausdorff space.

Let $f \colon X \to H$ be continuous, and let $x \sim_f x'$ when $f(x) = f(x')$. By @thm:spq-quotient-universal, $f$ induces a continuous injection $X/{\sim_f} \to H$, so $X/{\sim_f}$ is a Hausdorff space, and ${\sim_f}$ is in $E$. So $R \subseteq {\sim_f}$, and $f$ is constant on each class of $R$. By @thm:spq-quotient-universal again, $f = \bar f \circ q$ for exactly one continuous $\bar f$.
:::

::: lean prop:adj-hausdorff
:::

The fourth reflection is the Stone-Čech compactification of G1. Let $\mathsf{CHaus}$ be the full subcategory of $\mathsf{Top}$ of the compact Hausdorff spaces. G1 builds $\beta X$ for a completely regular space $X$, but the construction works for every space.

::: proposition prop:adj-stone-cech (Compact Hausdorff spaces are reflective)
Let $X$ be a topological space, let $J$ be the set of the continuous maps $X \to [0, 1]$, and let $e \colon X \to [0, 1]^J$ be the map $e(x) = (u(x))_{u \in J}$. Let $\beta X$ be the closure of $e(X)$. Then $\beta X$ is a compact Hausdorff space, and each continuous map $f \colon X \to K$ into a compact Hausdorff space $K$ is $\bar f \circ e$ for exactly one continuous map $\bar f \colon \beta X \to K$. So $\mathsf{CHaus}$ is a reflective subcategory of $\mathsf{Top}$.
:::

::: proof
Read the existence part of the proof of @thm:tych-stone-cech for this $X$. That proof uses the complete regularity of $X$ only to show that $e$ is an embedding. The rest, the compactness of $\beta X$, the construction of $\bar f = e_K^{-1} \circ \varphi$ and its uniqueness from the density of $e(X)$, holds for every space $X$. So $(\beta X, e)$ is a universal arrow from $X$ to the inclusion $\mathsf{CHaus} \to \mathsf{Top}$, and @thm:adj-universal-arrows gives the left adjoint $\beta$.
:::

::: lean prop:adj-stone-cech
:::

When $X$ is completely regular, $e$ is an embedding and $\beta X$ is the [[stone-cech-compactification|Stone-Čech compactification]] of G1. When $X$ is not, the unit $e$ can identify points. @fig:adj-stone-cech shows the extreme case of a finite space. A finite Hausdorff space is discrete, and a continuous map into a discrete space is constant on each [[top-component|component]] (G1, @thm:tcon-image). A finite space has finitely many components, each of them closed, so each of them is open too. So a map from $X$ to a compact Hausdorff space is continuous exactly when it is constant on the components, and the reflection of a finite space is its discrete set of components.

::: figure fig:adj-stone-cech {fig=f6-adj-stone-cech width=0.85}
The universal map $X \to \beta X$ and the extension of a map to a compact Hausdorff space. Left: the unit $\eta \colon X \to \beta X$, a continuous map $f$ from $X$ to a compact Hausdorff space $K$, and the one continuous map $\bar f \colon \beta X \to K$, dashed, with $\bar f \circ \eta = f$. Right: the reflection of a finite space. A finite Hausdorff space is discrete, so $\beta X$ is the set of the connected components of $X$, and $\eta$ sends a point to its component. Here $X$ has the points $1$, $2$, $3$, $4$ and the open sets generated by $\{1\}$, $\{1, 2\}$, $\{3\}$ and $\{3, 4\}$. The program lists the topologies on at most $3$ points and checks that the Hausdorff ones are discrete. It then takes each of the $29$ topologies on $3$ points and the space $X$ of the picture. For each, it checks that the continuous maps to a discrete space $K$ with at most $3$ points are the maps $k \circ \eta$, each for exactly one map $k$ from the components to $K$.
:::

In these cases the reflection is a quotient of $X$, or the closure of an image of $X$. This is typical: the unit of a reflection forces a property by identifying elements or by adding limits.

## A subcategory that is not reflective

The fields form a full subcategory $\mathsf{Field}$ of $\mathsf{CRing}$, since a ring homomorphism between fields is a field homomorphism. This subcategory is not reflective. A reflection of $\mathbb{Z}$ would be a field $K$ with a homomorphism $\mathbb{Z} \to K$ through which each homomorphism $\mathbb{Z} \to L$ into a field factors. Since $\mathbb{Z}$ is initial in $\mathsf{CRing}$, such a $K$ would have exactly one homomorphism to each field. As in @sec:adj-free, $K$ would then map to both $\mathbb{F}_2$ and $\mathbb{Q}$, which is not possible. For an integral domain $D$ the field of fractions is a reflection of a different kind, with the injective homomorphisms as morphisms (@exr:adj-fractions).

::: check chk:adj-reflective
1. Compute the reflection of $\mathbb{Z}/4 \oplus \mathbb{Z}^2 \oplus \mathbb{Q}/\mathbb{Z}$ in the torsion-free abelian groups.
2. Let $X = \{1, 2\}$ with the open sets $\varnothing$, $\{1\}$ and $X$. Compute the Hausdorff reflection of $X$, and the number of continuous maps from $X$ to a discrete space with $3$ points.
3. In the adjunction $D \dashv U$ of @prop:adj-discrete-indiscrete, is $D$ fully faithful? Is $U$? Use @thm:adj-reflective.
:::
