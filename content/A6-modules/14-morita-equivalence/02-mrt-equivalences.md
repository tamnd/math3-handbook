---
title: Equivalences of module categories
---

@thm:mrt-matrix gives two passages, $M \mapsto M^n$ and $N \mapsto E_{11}N$, which are inverse up to natural isomorphisms. This section makes the idea into a definition and finds the properties of modules that such a pair keeps.

## Morita equivalence

Write $R\text{-Mod}$ for the category of left $R$-modules. A functor $F \colon R\text{-Mod} \to S\text{-Mod}$ is additive when $F(f + g) = F(f) + F(g)$ for all $f, g \colon M \to M'$.

::: definition def:mrt-equivalence (Morita equivalence)
Rings $R$ and $S$ are **[[morita-equivalence|Morita equivalent]]** when there are additive functors $F \colon R\text{-Mod} \to S\text{-Mod}$ and $G \colon S\text{-Mod} \to R\text{-Mod}$ and [[natural-isomorphism|natural isomorphisms]] $\eta \colon 1 \to GF$ and $\varepsilon \colon FG \to 1$. Then $F$ and $G$ are **equivalences**. For algebras over a commutative ring $k$, the rings are Morita equivalent over $k$ when $F$ and $G$ can be chosen $k$-linear on each set of maps. We write $R \sim S$.
:::

This is an [[equivalence-of-categories]] in the sense of @def:eqv-equivalence, with additive functors. In Mathlib, `MoritaEquivalence R A B` holds an equivalence `ModuleCat A ≌ ModuleCat B` that is linear over the base ring `R`, and `IsMoritaEquivalent R A B` says that one exists. Isomorphic rings are Morita equivalent, and so is $R$ with $M_n(R)$ by @thm:mrt-matrix. The relation is reflexive, symmetric and transitive, since natural isomorphisms compose. Mathlib has these four facts as `IsMoritaEquivalent.refl`, `symm`, `trans` and `IsMoritaEquivalent.matrix`.

Fix an equivalence $F$, $G$, $\eta$, $\varepsilon$. For $f \colon M \to M'$ the naturality of $\eta$ says $GF(f) = \eta_{M'} f \eta_M^{-1}$. So $F(f) = 0$ gives $f = 0$, and $F$ is injective on each set of maps. For $h \colon FM \to FM'$, put $f = \eta_{M'}^{-1}G(h)\eta_M$. Then $GF(f) = G(h)$, and $G$ is injective on maps by the same reason with $\varepsilon$, so $F(f) = h$. Thus $F$ is [[fully-faithful-functor|fully faithful]]: it gives bijections $\operatorname{Hom}_R(M, M') \to \operatorname{Hom}_S(FM, FM')$, which are additive. Each $S$-module $N$ is isomorphic to $F(GN)$ by $\varepsilon_N$.

## What an equivalence keeps

A property of modules is **Morita invariant** when each equivalence $F$ maps the modules with the property to modules with the property.

::: theorem thm:mrt-keeps (Equivalences keep the module theory)
Let $F \colon R\text{-Mod} \to S\text{-Mod}$ be an equivalence with $G$, $\eta$, $\varepsilon$ as above, and let $f \colon M \to M'$ be $R$-linear.

1. $f$ is injective exactly when $F(f)$ is injective, and $f$ is surjective exactly when $F(f)$ is surjective.
2. $F$ gives a bijection, which keeps inclusions, from the submodules of $M$ to the submodules of $FM$.
3. $M$ is simple, semisimple, Noetherian or Artinian exactly when $FM$ is, and $M$ and $FM$ have the same length.
4. $M$ is finitely generated, projective or injective exactly when $FM$ is.
5. $F(M_1 \oplus M_2) \cong FM_1 \oplus FM_2$, and $M$ is indecomposable exactly when $FM$ is.
:::

::: proof
Since $G$ is an equivalence too, it is enough to prove each "only if" for $F$ and each "if" for $G$; the "if" for $F$ then follows from $M \cong GFM$. We prove the statements for $F$.

1. A map $f$ is injective exactly when $fa = 0$ gives $a = 0$ for all maps $a \colon U \to M$; take $U = \ker f$ for the "only if" part. Each $b \colon V \to FM$ is $F(a)\varepsilon_V^{-1}$ with $a \colon GV \to M$, since $F$ is full and $\varepsilon_V$ is an isomorphism. Then $F(f)b = 0$ gives $F(fa) = 0$, so $fa = 0$, $a = 0$ and $b = 0$. So $F(f)$ is injective. For surjective, use $af = 0 \Rightarrow a = 0$ for maps $a \colon M' \to U$, with $U = \operatorname{coker} f$, in the same way.

2. Send a submodule $L \subseteq M$ to the image of $F(\iota_L)$, where $\iota_L$ is the inclusion; $F(\iota_L)$ is injective by 1. If $L \subseteq L'$, then $\iota_L$ factors through $\iota_{L'}$, so the images are in order. Conversely, let the image of $F(\iota_L)$ lie in the image of $F(\iota_{L'})$. Then $F(\iota_L) = F(\iota_{L'})h$, and $h = F(c)$ as $F$ is full. So $\iota_L = \iota_{L'}c$ as $F$ is faithful, and $L \subseteq L'$. Thus the map keeps and reflects inclusions and is injective. Now let $u \colon U \to FM$ be the inclusion of a submodule. The map $a = \eta_M^{-1}G(u) \colon GU \to M$ is injective by 1 for $G$; let $L$ be its image. Naturality of $\varepsilon$ gives $FG(u) = \varepsilon_{FM}^{-1}u\varepsilon_U$, so $F(a) = \theta u\varepsilon_U$ with $\theta = (\varepsilon_{FM}F(\eta_M))^{-1}$, and the image of $F(\iota_L)$ is $\theta(U)$. The automorphism $\theta$ is $F(c)$ for an automorphism $c$ of $M$, as $F$ is fully faithful. Then $c^{-1}(L)$ is a submodule, and the image of $F(\iota_{c^{-1}(L)})$ is $\theta^{-1}\theta(U) = U$.

3. Simple, Noetherian, Artinian and length are properties of the lattice of submodules, so 2 gives them. A module is semisimple when each submodule is a direct summand (@thm:ssm-equivalent). Submodules $L$, $L'$ satisfy $L \cap L' = 0$ and $L + L' = M$ exactly when $0$ and $M$ are their meet and join in the lattice, so 2 keeps this too.

4. $M$ is finitely generated exactly when each directed family of submodules with union $M$ contains $M$. For the "if" part, use the family of the finitely generated submodules. In a directed family the union is the join, so this is a lattice property, and 2 gives it. $M$ is projective when each map from $M$ lifts along each surjective map. Let $g \colon N \to N'$ be a surjective $S$-linear map and $h \colon FM \to N'$. By 1 for $G$, $G(g)$ is surjective, so $G(h)\eta_M$ lifts to $k \colon M \to GN$. Then $l = \varepsilon_N F(k)F(\eta_M)^{-1}\varepsilon_{FM}^{-1}$ satisfies $gl = h$, by the naturality of $\varepsilon$. Injective is the dual statement.

5. $M = M_1 \oplus M_2$ exactly when there are maps $\iota_k \colon M_k \to M$ and $\pi_k \colon M \to M_k$ with $\pi_k\iota_k = 1$, $\pi_2\iota_1 = 0$, $\pi_1\iota_2 = 0$ and $\iota_1\pi_1 + \iota_2\pi_2 = 1$. An additive functor keeps these equations. A nonzero module is indecomposable exactly when $0$ and $1$ are its only idempotent endomorphisms, and $F$ gives a ring isomorphism $\operatorname{End}_R(M) \to \operatorname{End}_S(FM)$.
:::

## A property that is not kept

Free modules are the first thing that an equivalence does not keep.

::: proposition prop:mrt-free-not-kept (Freeness is not Morita invariant)
Let $k$ be a field and $F(M) = M^2$ the equivalence from $k\text{-Mod}$ to $M_2(k)\text{-Mod}$ of @thm:mrt-matrix. Then $F(k)$ is not free, and the free module $M_2(k)$ of rank $1$ is $F(k^2)$.
:::

::: proof
$F(k)$ is the column module $k^2$, of dimension $2$ over $k$. A free $M_2(k)$-module has dimension $4r$ over $k$ for some $r$, so $k^2$ is not free; this is @prop:proj-columns. The isomorphism $M_2(k) \cong (k^2)^2$ is in @ex:mrt-lattices.
:::

So $k$, the free module of rank $1$ over $k$, goes to a module that is not free, and $k^2$ goes to the free module of rank $1$ (@fig:mrt-not-free). Rank is not kept either: $k^2$ has rank $2$, and its image has rank $1$. What is kept is the set of all summands of free modules: the projective modules, by part 4.

::: figure fig:mrt-not-free {fig=a6-mrt-not-free width=0.85}
The equivalence $M \mapsto M^2$ from vector spaces over $k$ to modules over $M_2(k)$, on dimensions. The free modules of $k$ have each dimension $r$; the free modules of $M_2(k)$ have dimensions $4r$. The image of $k^r$ has dimension $2r$, so it is free only for even $r$.
:::

::: check chk:mrt-equivalences
1. Why is a Morita equivalence injective on each set of maps?
2. Which of these properties are Morita invariant: simple, free, finitely generated, of dimension $2$ over $k$?
3. Which module over $M_3(k)$ corresponds to $k^3$?
:::
