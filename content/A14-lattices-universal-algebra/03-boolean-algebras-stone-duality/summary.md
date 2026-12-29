---
title: Summary
---

- A Boolean algebra is a complemented distributive lattice. From this chapter on, the one-element algebra counts as one, and its Stone space is empty.
- In a Boolean algebra the prime filters and the ultrafilters are the same. They are the proper filters that contain exactly one of $a$ and $a'$ for each $a$ (@prop:stn-prime-ultrafilter).
- A space is zero-dimensional when its clopen sets form a basis. A compact Hausdorff space is zero-dimensional exactly when it is totally disconnected (@prop:stn-boolean-space). These spaces are the Boolean spaces. Examples are the Cantor set, Cantor cubes, one-point compactifications of discrete spaces and $\beta \mathbb{N}$.
- The Stone space $S(A)$ is the set of the ultrafilters of $A$ with the basis of the sets $\widehat{a}$. It is a Boolean space, and $a \mapsto \widehat{a}$ is an isomorphism of $A$ onto $\operatorname{Clop} S(A)$ (@thm:stn-stone-space). The proof of compactness uses the ultrafilter lemma.
- Each Boolean space $X$ is homeomorphic to $S(\operatorname{Clop} X)$, by the map that sends $x$ to the set of the clopen sets about $x$ (@thm:stn-recover).
- Homomorphisms $A \to B$ correspond to continuous maps $S(B) \to S(A)$, with composition reversed. A homomorphism is injective exactly when its dual map is onto. It is onto exactly when its dual map is injective, and then the dual map is an embedding (@thm:stn-maps). Filters correspond to closed sets, ideals to open sets, and finite products to disjoint unions (@prop:stn-dictionary).
- The Stone space of the finite-cofinite algebra of $\mathbb{N}$ is $\mathbb{N}^*$, and that of $\mathcal{P}(\mathbb{N})$ is $\beta \mathbb{N}$.
- The free Boolean algebra on a set $G$ is $\operatorname{Clop} 2^G$, with $2^{2^n}$ elements when $G$ has $n$ elements (@prop:stn-free).
- Any two countable atomless Boolean algebras with $0 \ne 1$ are isomorphic, by a back-and-forth argument. So each nonempty compact metrizable zero-dimensional space with no isolated points is homeomorphic to the Cantor set (@thm:stn-cantor).
- A Boolean algebra is complete exactly when its Stone space is extremally disconnected (@prop:stn-complete). The regular open sets of each space form a complete Boolean algebra (@prop:stn-regular-open). The extremally disconnected compact Hausdorff spaces are the projective ones (@thm:stn-gleason, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{FC}(\mathbb{N})$ | the algebra of the finite and cofinite subsets of the natural numbers | @sec:stn-opening |
| $\mathbb{N}^*$ | the one-point compactification of the discrete natural numbers | @sec:stn-opening |
| $\operatorname{Clop} X$ | the algebra of the clopen sets of a space X | @sec:stn-boolean-spaces |
| $S(A)$ | the Stone space of a Boolean algebra A | @sec:stn-stone-space |
| $\widehat{a}$ | the set of the ultrafilters that contain a | @sec:stn-stone-space |
| $\varepsilon(x)$ | the ultrafilter of the clopen sets that contain x | @sec:stn-recover |
| $h^*$ | the dual map of a homomorphism h | @sec:stn-maps |
| $[s]$ | the cylinder of the points of a Cantor cube that agree with s | @sec:stn-boolean-spaces |
| $\operatorname{RO}(X)$ | the algebra of the regular open sets of a space X | @sec:stn-complete |
| $O^\perp$ | the complement of the closure of an open set O | @sec:stn-complete |
