---
title: Summary
---

- A coproduct is disjoint and stable when its injections are monos, two different injections have an initial pullback, and pullback along any map gives a coproduct (@def:gira-disjoint). Sheaves have such sums (@prop:gira-sums), and abelian groups do not.
- An internal equivalence relation is effective when it has a coequalizer and is the kernel pair of that coequalizer. In a category of sheaves each equivalence relation is effective, each epi is effective, and epis are stable under pullback (@thm:gira-exactness). In spaces the first two fail.
- A generating set detects each pair of different maps (@def:gira-generating-set). Each object is then a quotient of a sum of generators, with relations again from generators (@thm:gira-generators). Subobjects and quotients form sets (@prop:gira-well-powered).
- Giraud's theorem: a locally small category is a Grothendieck topos if and only if it satisfies five conditions (@thm:gira-giraud). It has finite limits, and disjoint and stable small sums. Equivalence relations are effective, and epis are effective and stable. There is a generating set. No colimits beyond sums and quotients are assumed.
- The site has the generators as objects and the jointly epic sieves as covers (@lem:gira-topology). The functor $X \mapsto \mathcal{E}(-, X)$ is fully faithful into its sheaves (@lem:gira-restricted-yoneda), and each sheaf is glued from generators by a sum and a quotient (@prop:gira-left-adjoint).
- Each Grothendieck topos is the topos of sheaves on a small site with finite limits and a subcanonical topology (@cor:gira-good-site).
- On a topos, a functor to sets that sends colimits to limits is representable, and a functor that preserves colimits has a right adjoint (@cor:gira-representable, @cor:gira-adjoint). The slice over a sheaf $F$ is the topos of sheaves on $\operatorname{el} F$ (@thm:gira-slice).
- A topos is localic when its subterminal objects generate. Then it is the topos of sheaves on the frame $\operatorname{Sub}(1)$ (@thm:gira-localic).
- $\mathsf{Ab}$, $\mathsf{Top}$, $\mathsf{CHaus}$, $\mathsf{FinSet}$, $\mathsf{Pos}$ and $\mathsf{Cat}$ are not toposes (@prop:gira-non-examples). With finite sums and no generating set, the conditions define pretoposes (@def:gira-pretopos), such as $\mathsf{FinSet}$ and $\mathsf{CHaus}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{C}_{\mathcal{G}}$ | the full subcategory on a generating set $\mathcal{G}$ | @sec:gira-site |
| $J_{\mathcal{G}}$ | the topology of the jointly epic sieves on $\mathcal{C}_{\mathcal{G}}$ | @sec:gira-site |
| $\Phi$ | the functor $X \mapsto \mathcal{E}(-, X)$ from a topos into sheaves on $\mathcal{C}_{\mathcal{G}}$ | @sec:gira-site |
| $L$ | the left adjoint of $\Phi$, which glues a sheaf from generators | @sec:gira-equivalence |
| $\Pi_f$ | the dependent product along a map $f$, right adjoint to pullback | @sec:gira-uses |
| $J_F$ | the topology on $\operatorname{el} F$ that comes from a topology on the site of $F$ | @sec:gira-uses |
| $\mathsf{CHaus}$ | the category of the compact Hausdorff spaces | @sec:gira-non-examples |
