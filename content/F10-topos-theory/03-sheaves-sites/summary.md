---
title: Summary
---

- A presheaf can fail to be a sheaf in two ways: a matching family has no amalgamation, or it has two.
- The plus construction $P^+$ takes the matching families on covering sieves, up to agreement on a smaller covering sieve (@def:shfs-plus). As a filtered colimit, it needs a small site. It is separated, and it is a sheaf if $P$ is separated (@thm:shfs-plus).
- The associated sheaf $\mathbf{a} P = P^{++}$ is left adjoint to the inclusion of sheaves, and $\mathbf{a}$ preserves finite limits (@thm:shfs-sheafification). It inverts exactly the maps that are locally injective and locally surjective (@prop:shfs-local-iso).
- Limits and exponentials of sheaves are those of presheaves. A colimit of sheaves is $\mathbf{a}$ of the colimit of presheaves (@prop:shfs-limits-colimits, @prop:shfs-exponential).
- A map of sheaves is mono exactly when it is injective at each stage, and epi exactly when it is locally surjective (@thm:shfs-epi). A map that is mono and epi is an isomorphism (@cor:shfs-balanced). On the circle, the exponential map of continuous functions is epi, but not surjective on the whole circle.
- The closed sieves form a sheaf $\Omega_J$, and it classifies subsheaves (@thm:shfs-classifier). The subsheaves are the closed subpresheaves (@lem:shfs-closed-sub).
- The subsheaves of a sheaf form a Heyting algebra. Meets and implications are those of subpresheaves, and joins and images are closures (@prop:shfs-subsheaves, @prop:shfs-quantifiers).
- If a full subcategory $\mathcal{D}$ covers each object of a site, then the restriction to $\mathcal{D}$ is an equivalence of the categories of sheaves (@thm:shfs-comparison). A Grothendieck topos is a category that is equivalent to $\mathsf{Sh}(\mathcal{C}, J)$ for a small site (@def:shfs-grothendieck-topos).
- The continuous $G$-sets of a topological group are the sheaves for the atomic topology on the small site $\mathcal{O}_G$ of orbits (@thm:shfs-continuous-g-sets).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Match}(S, P)$ | the set of the matching families for a presheaf $P$ on a sieve $S$ | @sec:shfs-plus |
| $P^{+}$ | the plus construction of a presheaf $P$ | @sec:shfs-plus |
| $\mathbf{a}$ | the associated sheaf functor | @sec:shfs-sheafification |
| $\overline{S}$ | the closure of a sieve $S$, or of a subpresheaf, for a Grothendieck topology | @sec:shfs-classifier |
| $\Omega_J$ | the sheaf of the closed sieves for a topology $J$ | @sec:shfs-classifier |
| $\exists_\varphi$ | the image of subsheaves along a map $\varphi$ of sheaves | @sec:shfs-subsheaves |
| $\forall_\varphi$ | the universal image of subsheaves along a map $\varphi$ of sheaves | @sec:shfs-subsheaves |
| $J_{\mathcal{D}}$ | the topology induced on a dense full subcategory $\mathcal{D}$ of a site | @sec:shfs-comparison |
| $\mathsf{B} G$ | the category of the continuous $G$-sets of a topological group $G$ | @sec:shfs-continuous-actions |
| $\mathcal{O}_G$ | the site of the orbits $G/U$ of a topological group $G$, with $U$ an open subgroup | @sec:shfs-continuous-actions |
