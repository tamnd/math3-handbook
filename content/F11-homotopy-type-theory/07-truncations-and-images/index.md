---
title: Truncations and the image factorization
---

A proof of "there is an $x$ with $P(x)$" can name one $x$, or it can say only that some $x$ exists. Type theory needs both readings. This chapter adds the $n$-truncation $\lVert A \rVert_n$, a type that keeps the paths of $A$ up to height $n$ and forgets the rest. At level $-1$ it gives logic with mere existence, and at level $0$ it gives set quotients. We compute the path types of a truncation and define connected types and maps. With them every map factors in exactly one way into an $n$-connected map and an $n$-truncated map. At the end we prove that a join of connected types is connected to a higher level, and that the sphere $S^n$ is $(n-1)$-connected. @fig:trnc-levels shows one type at three levels of truncation.

::: figure fig:trnc-levels {fig=f11-trnc-levels width=0.9}
The truncations of $X := S^1 + S^2$. On the left is $X$, a circle and a hollow ball. Then come $\lVert X \rVert_1$, where the hole of the circle stays and the ball is filled, $\lVert X \rVert_0$ with two points, and $\lVert X \rVert_{-1}$ with one point.
:::

## Goals

After this chapter you can:

- state the rules of the $n$-truncation with its universe and its computation rule, and derive its universal property;
- read "there merely is", "merely or" and the axiom of choice for sets as types, and prove that univalence refutes a choice from $\lVert A \rVert$ for all types $A$;
- compute the path types of $\lVert A \rVert_n$ and the loop spaces of a truncation by encode and decode;
- prove that a type or a map is $n$-connected with the induction principle for connected maps;
- factor a map through its $n$-image, and prove that the type of such factorizations is contractible;
- build the set quotient of a type by a relation, and prove that its path types are the relation when the relation is an equivalence relation;
- bound the connectivity of joins, suspensions and spheres.

## Prerequisites

You need Chapter 5 in full: propositions and sets (@prop:ntyp-prop-characterization, @lem:ntyp-logical-equivalence), [[propositional-extensionality|propositional extensionality]] (@prop:ntyp-prop-extensionality), the closure rules (@thm:ntyp-closure), truncated maps (@def:ntyp-truncated-map, @prop:ntyp-truncated-maps) and the type of $n$-types (@thm:ntyp-type-of-types). From Chapter 4 you need [[function-extensionality|function extensionality]] (@thm:uafe-funext), the maps out of the type formers (@prop:uafe-choice, @cor:uafe-universal-dependent) and families against maps (@thm:uafe-families-maps). From Chapter 3 you need fibers (@def:eqvt-fibre, @prop:eqvt-fibre-projection) and the three kinds of data for an equivalence (@thm:eqvt-contractible-fibres). From Chapter 6 you need the circle, the coequalizer and the join (@def:hits-circle, @def:hits-coequalizer, @def:hits-join-wedge-cofiber) with their maps out. From F4 you need the quotient types of Lean (@def:sfq-quotient-type) for comparison, and from F7 the theorem of Diaconescu (@thm:lkern-diaconescu).
