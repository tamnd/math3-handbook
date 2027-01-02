---
title: Stiefel-Whitney classes
---

A real vector bundle can be twisted in ways that no single fibre shows. The Möbius band turns over along its circle. The tangent bundle of $\mathbb{R}P^2$ has no section without a zero. This chapter measures such twists with cohomology classes. Each real bundle $E$ over $X$ gets classes $w_i(E) \in H^i(X; \mathbb{Z}/2)$, the Stiefel-Whitney classes, and the rule $w(E \oplus F) = w(E) \, w(F)$ makes them easy to compute. @fig:swhc-pascal shows the classes of the tangent bundles of the projective spaces as rows of Pascal's triangle modulo $2$.

::: figure fig:swhc-pascal {fig=g11-swhc-pascal width=0.9}
Pascal's triangle modulo $2$, with a dark square for each odd binomial coefficient. Row $n + 1$ lists the coefficients of $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$, cut off above degree $n$. The rows $n + 1 = 2, 4, 8, 16$ have dark squares only at the two ends, so $w(T\mathbb{R}P^n) = 1$ for $n = 1, 3, 7, 15$.
:::

The classes come from one construction. The lines in the fibres of $E$ form a space $P(E)$ over $X$, and the theorem of Leray and Hirsch computes its cohomology. The cohomology is free over $H^*(X)$, and one relation of degree $k$ defines the classes. The splitting principle then reduces each question to sums of line bundles, where the classes are products of classes of degree $1$.

The classes answer old questions. A projective space $\mathbb{R}P^n$ is parallelizable only if $n + 1$ is a power of $2$, and a real division algebra has dimension a power of $2$. The space $\mathbb{R}P^n$ with $n = 2^r$ does not immerse in $\mathbb{R}^{2n-2}$. The classes $w_1$ and $w_2$ say whether a bundle is orientable and whether it is trivial over the $2$-skeleton. The Stiefel-Whitney numbers of a closed manifold vanish if it is a boundary. So $\mathbb{R}P^{2m}$ bounds no compact manifold.

If you read on your own, take Sections 2.2 and 2.3 first, and read the proof of @thm:swhc-leray-hirsch once for its plan only. Sections 2.4 and 2.5 give the tools and the main examples. Sections 2.6 to 2.8 can be read in any order.

## Goals

After this chapter you can:

- compute the cohomology of a fibre bundle with the theorem of Leray and Hirsch;
- define the Stiefel-Whitney classes and compute them with the Whitney formula;
- reduce a question on classes to line bundles by the splitting principle;
- compute $w(T\mathbb{R}P^n)$, and use it to bound immersions and to decide parallelizability;
- state the cohomology of $\operatorname{Gr}_k(\mathbb{R}^\infty)$ with coefficients in $\mathbb{Z}/2$;
- decide orientability by $w_1$ and triviality over the $2$-skeleton by $w_2$;
- prove with Stiefel-Whitney numbers that a manifold is not a boundary.

## Prerequisites

From Chapter 1 you need the classification of bundles by maps to $\operatorname{Gr}_k(\mathbb{R}^\infty)$ (@thm:clsp-classification), homotopy invariance (@thm:clsp-homotopy), the Schubert cells (@thm:clsp-schubert) and the bundles over $S^2$ (@prop:clsp-over-s2). From G5 you need [[cup-product|cup products]] (@thm:cup-properties), their graded commutativity (@thm:cup-commutative), the rings of the projective spaces (@thm:cup-projective), [[cw-complex|CW complexes]] and the [[fundamental-class|fundamental class]] (@thm:pdual-fundamental-class). From G9 you need [[cobordism|cobordism]] (@def:cobd-cobordism) and collars (@thm:tubn-collar). From G4 you need [[vector-bundle|vector bundles]] and [[immersion|immersions]] (@def:sie-immersion).
