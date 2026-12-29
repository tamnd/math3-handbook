---
title: Summary
---

- An operator $j$ on $\Omega$ keeps $\top$, is idempotent and keeps $\wedge$ (@def:lawt-topology). Operators, universal closure operators and subobjects of dense truth values are the same data (@thm:lawt-closure).
- On $\mathsf{PSh}(\mathcal{C})$ the operators are the Grothendieck topologies on $\mathcal{C}$, and the dense truth values at $c$ are the covering sieves (@thm:lawt-grothendieck). The graphs have four operators (@ex:lawt-graph-operators).
- An object is a $j$-sheaf if each map from a dense part extends in exactly one way (@def:lawt-sheaf). It is separated exactly when its diagonal is closed (@prop:lawt-separated). The object $\Omega_j$ is a sheaf that classifies closed subobjects (@prop:lawt-closed-classifier).
- The associated sheaf is the quotient by the closed diagonal, closed inside a sheaf. It is a left adjoint that keeps finite limits (@thm:lawt-associated-sheaf).
- The $j$-sheaves form a topos (@thm:lawt-sheaf-topos). Each geometric embedding is the inclusion of the sheaves for exactly one operator (@thm:lawt-embedding), so the Grothendieck toposes are the subtoposes of presheaf toposes (@cor:lawt-subtoposes-presheaves).
- A geometric morphism is a surjection exactly when its operator is $1_\Omega$ (@prop:lawt-surjection). Each geometric morphism is a surjection followed by an embedding, and the factorization is unique up to equivalence (@thm:lawt-factorization).
- The sheaves for $\neg\neg$ form a Boolean topos (@thm:lawt-double-negation), the smallest dense subtopos (@prop:lawt-dense). On a poset, $\neg\neg$ is the dense topology.
- Each subterminal $u$ gives an open and a closed subtopos, which meet in the trivial subtopos and join to the whole topos (@prop:lawt-open-closed). For a finite poset the subtoposes are the subsets (@cor:lawt-finite-poset). The sheaves for $\neg\neg$ on the line form a nontrivial topos with no point (@ex:lawt-no-point).
- The package `examples/F10/operators` finds all operators on a finite category, compares them with the topologies, and computes closures and associated sheaves.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{A}$ | the closure of a subobject $A$ for an operator | @sec:lawt-operators |
| $\Omega_j$ | the classifier of closed subobjects, the equalizer of $j$ and $1_\Omega$ | @sec:lawt-sheaves |
| $\mathsf{Sh}_j(\mathcal{E})$ | the $j$-sheaves of a topos $\mathcal{E}$ | @sec:lawt-sheaves |
| $j_f$ | the operator of a geometric morphism $f$ | @sec:lawt-sheaf-topos |
| $\neg\neg$ | the double negation topology | @sec:lawt-double-negation |
| $u \Rightarrow {-}$ | the operator of the open subtopos of $u$ | @sec:lawt-subtoposes |
| $u \vee {-}$ | the operator of the closed subtopos of $u$ | @sec:lawt-subtoposes |
