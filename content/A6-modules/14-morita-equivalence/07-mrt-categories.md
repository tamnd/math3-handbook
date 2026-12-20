---
title: Equivalences of categories
---

## Equivalences of categories {#sec:mrt-link-f6 link=F6}

This optional section links Morita theory to the [[equivalence-of-categories|equivalence of categories]] of F6 (@def:eqv-equivalence).

**The criterion.** By @thm:eqv-criterion, a functor is part of an equivalence exactly when it is [[fully-faithful-functor|fully faithful]] (@def:fnt-full-faithful) and [[essentially-surjective-functor]] (@def:eqv-essentially-surjective). An equivalence between module categories is additive even if we do not ask for it. The equations of a direct sum of two modules say that a module with four maps is a product and a coproduct. By @thm:adj-adjoint-equivalence, an equivalence $F$ is a left and a right adjoint, so it keeps products and coproducts by @thm:adj-preserves-limits. Now $f + g$ is the composite of the diagonal $M \to M \oplus M$, then $f \oplus g$, then the sum map $M' \oplus M' \to M'$. So $F(f + g) = F(f) + F(g)$.

**Adjunctions.** For a progenerator $P$ with $S = \operatorname{End}_R(P)^{\mathrm{op}}$, @thm:hadj-adjunction gives the isomorphism
$$ \operatorname{Hom}_R(P \otimes_S N, M) \cong \operatorname{Hom}_S(N, \operatorname{Hom}_R(P, M)) , $$
natural in $N$ and $M$. So $T = P \otimes_S -$ is left adjoint to $H = \operatorname{Hom}_R(P, -)$, with unit $\nu \colon 1 \Rightarrow HT$ and counit $\mu \colon TH \Rightarrow 1$ as in @eq:mrt-unit-counit. @thm:mrt-morita says that $\nu$ and $\mu$ are isomorphisms, so the pair is an [[adjoint-equivalence|adjoint equivalence]] (@def:adj-adjoint-equivalence).

**Abelian categories.** The proof of @thm:mrt-keeps uses maps, kernels, cokernels and direct sums, not elements. A category with kernels, cokernels and direct sums that behave as in $R\text{-Mod}$ is called abelian. A theorem of Gabriel and Mitchell [@gabriel1962; @mitchell1964] extends @thm:mrt-morita and its converse to abelian categories with all direct sums. Such a category is equivalent to $S\text{-Mod}$ exactly when it has a projective generator $P$ for which $\operatorname{Hom}(P, -)$ commutes with direct sums.
