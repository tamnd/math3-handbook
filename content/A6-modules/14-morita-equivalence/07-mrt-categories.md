---
title: Equivalences of categories
---

## Equivalences of categories {#sec:mrt-link-f6 link=F6}

This optional section links Morita theory to category theory. F6 defines an [[equivalence-of-categories|equivalence of categories]] (@def:eqv-equivalence) as a pair of functors with natural isomorphisms $\eta \colon 1 \Rightarrow GF$ and $\varepsilon \colon FG \Rightarrow 1$. @def:mrt-equivalence is this definition for module categories, with additive functors.

**The criterion.** By @thm:eqv-criterion, a functor is part of an equivalence exactly when it is [[fully-faithful-functor|fully faithful]] (@def:fnt-full-faithful) and essentially surjective (@def:eqv-essentially-surjective). Section 14.2 proved the first property for an equivalence by hand. An equivalence between module categories is additive by itself: it keeps the equations of a direct sum of two modules, since these state that a module with four maps is a product and a coproduct, and @prop:eqv-preserves says that an equivalence keeps products and coproducts. So the word "additive" in @def:mrt-equivalence can be dropped.

**Adjunctions.** For a progenerator $P$ with $S = \operatorname{End}_R(P)^{\mathrm{op}}$, @thm:hadj-adjunction gives the isomorphism
$$ \operatorname{Hom}_R(P \otimes_S N, M) \cong \operatorname{Hom}_S(N, \operatorname{Hom}_R(P, M)) , $$
natural in $N$ and $M$. So $T = P \otimes_S -$ is left adjoint to $H = \operatorname{Hom}_R(P, -)$, with unit $\nu \colon 1 \Rightarrow HT$ and counit $\mu \colon TH \Rightarrow 1$ as in @eq:mrt-unit-counit. @thm:mrt-morita says that $\nu$ and $\mu$ are isomorphisms, so the pair is an [[adjoint-equivalence|adjoint equivalence]] (@def:adj-adjoint-equivalence). By @thm:adj-adjoint-equivalence each equivalence can be made an adjoint equivalence by a change of $\varepsilon$, so the triangle identities $\varepsilon_{FM}F(\eta_M) = 1$ and $G(\varepsilon_N)\eta_{GN} = 1$ can be assumed. The proof of @thm:mrt-keeps did not use them, at the cost of the automorphism $\theta$.

**Abelian categories.** The proof of @thm:mrt-keeps uses maps, kernels, cokernels and direct sums, not elements. A category with kernels, cokernels and direct sums that behave as in $R\text{-Mod}$ is called abelian. Seen this way, @thm:mrt-morita and its converse say: $R\text{-Mod}$ is equivalent to $S\text{-Mod}$ exactly when $R\text{-Mod}$ has a finitely generated projective generator $P$ with $\operatorname{End}(P)^{\mathrm{op}} \cong S$. A theorem of Gabriel and Mitchell extends this to abelian categories with all direct sums: such a category is equivalent to $S\text{-Mod}$ exactly when it has a projective generator $P$ for which $\operatorname{Hom}(P, -)$ commutes with direct sums. In Mathlib, `ModuleCat.isSeparator` says that $R$ is a generator of `ModuleCat R`, in the sense of `CategoryTheory.IsSeparator`, and `IsMoritaEquivalent` asks for an equivalence `ModuleCat A ≌ ModuleCat B` that is linear over the base ring.
