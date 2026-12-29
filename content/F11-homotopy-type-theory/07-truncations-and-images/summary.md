---
title: Summary
---

- The $n$-truncation $\lVert A \rVert_n$ is an $n$-type with a point $\lvert a \rvert_n$ for each $a : A$. Its sections into a family of $n$-types are the sections over the points (@def:trnc-n, @prop:trnc-universal). At $n = -1$ it is the propositional truncation $\lVert A \rVert$ (@def:trnc-propositional).
- "There merely is" and "merely or" are truncations of a Σ-type and of a sum (@def:trnc-logic). Unique data can leave a truncation (@prop:trnc-unique-choice), but univalence refutes a choice from $\lVert A \rVert$ for all types (@prop:trnc-no-global-choice). Choice for sets is a named hypothesis (@def:trnc-ac).
- The truncation is a functor, it commutes with Σ in the inner form, and two truncations collapse to the lower one (@lem:trnc-functor, @prop:trnc-sigma, @lem:trnc-twice).
- The paths of $\lVert A \rVert_{n+1}$ are the $n$-truncated paths of $A$ (@thm:trnc-paths). So $\Omega^k(\lVert A \rVert_{n+k}) \simeq \lVert \Omega^k(A) \rVert_n$, as pointed types and with concatenation (@cor:trnc-loops).
- A type is $n$-connected if its $n$-truncation is contractible, and a map is $n$-connected if its fibers are (@def:trnc-connected). The indexing of maps differs by one from the classical indexing.
- A map is $n$-connected exactly when precomposition with it is an equivalence on sections of families of $n$-types (@thm:trnc-connected-induction). Such a map is an equivalence on the $n$-truncations (@cor:trnc-connected-truncation). A pointed type is $n$-connected exactly when its point is an $(n-1)$-connected map (@prop:trnc-point-connected).
- Each map factors through its $n$-image into an $n$-connected map and an $n$-truncated map, and the type of such factorizations is contractible (@def:trnc-image, @thm:trnc-image-factorization). A surjective embedding is an equivalence (@cor:trnc-surjective-embedding).
- The set quotient $A / R$ is the $0$-truncation of a coequalizer (@def:trnc-quotient). Its maps into sets are the maps that respect $R$ (@prop:trnc-quotient-induction), and for an equivalence relation its paths are $R$ (@thm:trnc-quotient-effective).
- Precomposition with an $n$-connected map has truncated fibers on families of $k$-types (@lem:trnc-precompose). The join of an $n$-connected and an $m$-connected type is $(n+m+2)$-connected (@thm:trnc-join-connectivity), and $S^n$ is $(n-1)$-connected (@cor:trnc-spheres).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert A \rVert$, $\lvert a \rvert$ | the propositional truncation of $A$ and its point for $a : A$ | @sec:trnc-propositional |
| $\exists_{x : A} P(x)$ | there merely is an $x : A$ with $P(x)$, the type $\lVert \sum_{x : A} P(x) \rVert$ | @sec:trnc-propositional |
| $A \lor B$ | merely $A$ or $B$, the type $\lVert A + B \rVert$ | @sec:trnc-propositional |
| $\mathrm{AC}_{i, j}$ | the axiom of choice for sets of $\mathcal{U}_i$ and families of sets of $\mathcal{U}_j$ | @sec:trnc-propositional |
| $\lVert A \rVert_n$ | the $n$-truncation of $A$ | @sec:trnc-n |
| $\lvert a \rvert_n$ | the point of $\lVert A \rVert_n$ for $a : A$ | @sec:trnc-n |
| $\lVert f \rVert_n$ | the map $\lVert A \rVert_n \to \lVert B \rVert_n$ that $f : A \to B$ gives | @sec:trnc-n |
| $\mathrm{isConn}_n(A)$ | the proposition that $A$ is $n$-connected, $\mathrm{isContr}(\lVert A \rVert_n)$ | @sec:trnc-connected |
| $\mathrm{im}_n(f)$ | the $n$-image of $f$, with the maps $h_f : A \to \mathrm{im}_n(f)$ and $g_f : \mathrm{im}_n(f) \to B$ | @sec:trnc-images |
| $\mathrm{im}(f)$ | the image of $f$, the $(-1)$-image $\mathrm{im}_{-1}(f)$ | @sec:trnc-images |
| $\mathrm{Fact}_n(f)$ | the type of factorizations of $f$ into an $n$-connected and an $n$-truncated map | @sec:trnc-images |
| $A / R$, $[a]$ | the set quotient of $A$ by $R$ and the class of $a$ | @sec:trnc-quotients |
