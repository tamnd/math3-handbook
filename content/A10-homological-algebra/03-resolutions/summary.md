---
title: Summary
---

- Projective and injective objects are defined by lifting and extending morphisms, and they are dual (@def:resl-projective-injective). A right adjoint of an exact functor keeps injective objects (@prop:resl-adjoint).
- A resolution replaces an object by a complex, with a quasi-isomorphism. A morphism lifts to resolutions, uniquely up to homotopy (@thm:resl-comparison). So the cohomology of $F(P)$ depends only on the object, for every additive functor $F$ (@prop:resl-invariant).
- Resolutions of the ends of a short exact sequence give one of the middle, with one extra entry $\theta$ in the differential (@thm:resl-horseshoe).
- Sheaves have enough injectives, by products of skyscrapers (@thm:resl-sheaves), but on the line they do not have enough projectives (@prop:resl-no-projectives).
- A complex that is bounded below has a quasi-isomorphism into a bounded below complex of injective objects (@thm:resl-complex-injective). Between such complexes a quasi-isomorphism is a homotopy equivalence (@thm:resl-injective-qis).
- The projective dimension can be read from any one resolution (@thm:resl-syzygy). The field $k$ has dimension $1$ over $k[x]$, $2$ over $k[x, y]$ and $\infty$ over $k[x]/(x^2)$.
- Every module has an injective hull, unique up to isomorphism (@thm:resl-hull). Hulls give the minimal injective resolution, which is a summand of every other one.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P_n$ | the term of degree $-n$ of a projective resolution | @sec:resl-objects |
| $\mathbb{Z}_U$ | the subsheaf of the constant sheaf with stalk 0 outside the open set $U$ | @sec:resl-enough-injectives |
| $\Omega_n(P)$ | the $n$-th syzygy in the resolution $P$ | @sec:resl-length |
| $\operatorname{pd} M$ | the projective dimension of a module | @sec:resl-length |
| $\operatorname{id} M$ | the injective dimension of a module | @sec:resl-length |
| $E(M)$ | the injective hull of a module | @sec:resl-hulls |
