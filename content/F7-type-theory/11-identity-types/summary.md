---
title: Summary
---

- Equality has two forms: definitional equality, decided by the kernel, and the identity type, whose terms are proofs (@fig:idty-opening). In Lean `Eq` is the identity type in `Prop`, and a rewrite is an elimination.
- The identity type has formation, $\mathrm{refl}$ and the eliminator J with its computation rule (@def:idty-identity, @def:idty-j, @fig:idty-j). Lean's `Eq.rec` is J in its based form. The kernel of Chapter 9 accepts `Id` and J (@alg:idty-j).
- Path induction gives symmetry, transitivity, the action of functions and transport (@prop:idty-symm, @prop:idty-trans, @prop:idty-ap, @def:idty-transport, @prop:idty-transport, @fig:idty-transport). The paths of a type form a groupoid up to paths (@thm:idty-groupoid, @fig:idty-groupoid), and the kernel checks each law (@alg:idty-paths).
- UIP and axiom K are equivalent (@def:idty-uip, @thm:idty-k-uip), and the groupoid model shows that neither follows from the rules (@thm:idty-hofmann-streicher, @fig:idty-groupoid-model). In Lean both hold by proof irrelevance (@prop:idty-lean-uip).
- Function extensionality does not follow from the rules either. Lean proves it from quotients, and W-types need it.
- Types read as spaces: contractible types, propositions and sets are the first h-levels (@def:idty-contractible, @fig:idty-hlevels). Equivalences are bi-invertible maps (@def:idty-equivalence), and small finite types have $n!$ of them (@alg:idty-equivs).
- The univalence axiom makes $\mathrm{idtoeqv}$ an equivalence (@def:idty-univalence, @fig:idty-univalence) and implies function extensionality (@thm:idty-ua-funext). It has models in simplicial and in cubical sets.
- `Bool ≃ Bool` has two elements (@prop:idty-bool-equivs, @fig:idty-bool), so univalence contradicts the proof irrelevance of Lean (@thm:idty-not-lean, @fig:idty-lean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{Id}_A(a, b)$ | the identity type of the terms $a$ and $b$ of $A$ | @sec:idty-rules |
| $\mathrm{refl}_a$ | the reflexivity path of $a$ | @sec:idty-rules |
| $\mathrm{J}$ | the eliminator of the identity type, path induction | @sec:idty-rules |
| $\mathrm{sym}(p)$ | the inverse of the path $p$ | @sec:idty-groupoid |
| $\mathrm{trans}(p, q)$ | the composite of the paths $p$ and $q$ | @sec:idty-groupoid |
| $\mathrm{ap}_f$ | the action of the function $f$ on paths | @sec:idty-groupoid |
| $\mathrm{transport}^P(p, u)$ | the transport of $u$ along the path $p$ in the family $P$ | @sec:idty-groupoid |
| $\mathrm{isContr}(A)$ | the type of proofs that $A$ is contractible | @sec:idty-homotopy |
| $\mathrm{isProp}(A)$ | the type of proofs that $A$ is a proposition | @sec:idty-homotopy |
| $\mathrm{isSet}(A)$ | the type of proofs that $A$ is a set | @sec:idty-homotopy |
| $\mathrm{biinv}(f)$ | the type of left and right inverses of $f$ with their paths | @sec:idty-homotopy |
| $A \simeq B$ | the type of equivalences from $A$ to $B$ | @sec:idty-homotopy |
| $\mathrm{idtoeqv}$ | the map from paths between types to equivalences | @sec:idty-homotopy |
| $\mathrm{ua}$ | the inverse of $\mathrm{idtoeqv}$ given by univalence | @sec:idty-homotopy |
