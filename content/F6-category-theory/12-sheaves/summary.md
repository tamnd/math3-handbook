---
title: Summary
---

- A presheaf on a space $X$ is a functor on the opposite of the category $\mathsf{Open}(X)$ of open sets, with sections $F(U)$ and restriction maps $s \mapsto s|_V$ (@def:shv-presheaf).
- A sheaf is a presheaf with locality and gluing for each cover (@def:shv-sheaf), that is, with an equalizer for each cover (@thm:shv-equalizer). Continuous maps, differentiable functions and sections of a map form sheaves (@prop:shv-continuous). Bounded functions and constants do not, and the constant presheaf is a sheaf exactly when the nonempty open sets are connected (@prop:shv-constant-connected).
- Sheaves on a discrete space are families of sets (@prop:shv-discrete), and sheaves on the Sierpiński space are maps of sets (@prop:shv-sierpinski). Sheaves on a finite space are fixed by their values on the smallest open sets $U_x$ (@prop:shv-finite).
- The stalk $F_x$ is the filtered colimit of the sets $F(U)$ over the open sets around $x$, and its elements are germs (@def:shv-stalk). In a sheaf, germs determine sections (@prop:shv-germs-equal), and a morphism of sheaves is an isomorphism exactly when it is one on stalks (@thm:shv-stalks-iso).
- The étalé space $\operatorname{Et}(F)$ is a local homeomorphism over $X$ (@def:shv-etale), and sheaves are equivalent to local homeomorphisms (@thm:shv-etale-equivalence). The constant sheaf $\underline{A}$ consists of the locally constant functions (@def:shv-constant), and the helix over the circle gives a locally constant sheaf that is not constant.
- The sheafification $F^{\#}$ consists of the continuous sections of $\operatorname{Et}(F)$, keeps the stalks, and makes sheaves a reflective subcategory (@thm:shv-sheafification). It turns $P_A$ into $\underline{A}$ (@prop:shv-constant).
- Sheaves of abelian groups form an abelian category, with sectionwise kernels and sheafified cokernels (@thm:shv-abelian). The exponential is onto on stalks and not on global sections (@prop:shv-exponential).
- A continuous map $f$ gives the direct image $f_\ast$ and the inverse image $f^{-1}$ (@def:shv-images), with $f^{-1} \dashv f_\ast$ (@thm:shv-image-adjunction). Global sections, constant sheaves, stalks and skyscraper sheaves are instances.
- The package `sheaf` checks the sheaf condition over all covers (@alg:shv-check) and sheafifies on finite spaces (@alg:shv-sheafify).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{Open}(X)$ | the category of the open sets of a space $X$, with one morphism from $U$ to $V$ when $U$ is contained in $V$ | @sec:shv-presheaves |
| $s\vert_V$ | the restriction of a section $s$ of a presheaf to an open set $V$ | @sec:shv-presheaves |
| $\mathsf{PSh}(X)$ | the category of the presheaves of sets on a space $X$ | @sec:shv-presheaves |
| $\mathsf{Sh}(X)$ | the category of the sheaves of sets on a space $X$ | @sec:shv-sheaves |
| $F_x$ | the stalk of a presheaf $F$ at a point $x$, the colimit of the sets $F(U)$ over the open sets $U$ that contain $x$ | @sec:shv-stalks |
| $[s]_x$ | the germ at a point $x$ of a section $s$ of a presheaf | @sec:shv-stalks |
| $\operatorname{Et}(F)$ | the étalé space of a presheaf $F$, the disjoint union of its stalks with the topology from its sections | @sec:shv-etale |
| $F^{\#}$ | the sheafification of a presheaf $F$ | @sec:shv-sheafification |
| $\underline{A}$ | the constant sheaf with the value $A$, the locally constant functions to $A$ | @sec:shv-etale |
| $x_\ast A$ | the skyscraper sheaf at a point $x$ with the value $A$ | @sec:shv-sheafification |
| $f_\ast F$ | the direct image of a sheaf $F$ along a continuous map $f$, with the sections $F(f^{-1}(V))$ over $V$ | @sec:shv-images |
| $f^{-1} G$ | the inverse image of a sheaf $G$ along a continuous map $f$ | @sec:shv-images |
