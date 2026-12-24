---
title: Summary
---

- A sequence of modules is exact when each image is the next kernel. A map $f$ gives the exact sequence $0 \to \ker f \to M \to N \to \operatorname{coker} f \to 0$, and a map of short exact sequences is a commutative diagram with exact rows (@def:exsq-commutative-diagram).
- The short five lemma (@prop:exsq-short-five) and the five lemma (@thm:exsq-five) are proved by diagram chases. The outer conditions cannot be dropped (@pit:exsq-five-hypotheses).
- The snake lemma (@thm:exsq-snake) joins the kernels and cokernels of a map of exact rows by the connecting homomorphism $\delta$, built in four steps. For multiplication by $n$ on $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$ it gives $0 \to \mathbb{Z}/d \to \mathbb{Z}/n \xrightarrow{m} \mathbb{Z}/n \to \mathbb{Z}/d \to 0$ with $d = \gcd(m, n)$. @alg:exsq-snake computes it for finite abelian groups.
- The splitting lemma holds over any ring. $0 \to \mathbb{Z}/p \to \mathbb{Z}/p^2 \to \mathbb{Z}/p \to 0$ does not split, and over a division ring every short exact sequence splits (@prop:exsq-division-ring-splits).
- Equivalent extensions are compared by a map that is the identity at both ends (@def:exsq-module-extension). There are $p$ classes of extensions of $\mathbb{Z}/p$ by $\mathbb{Z}/p$, and $p - 1$ of them have the middle module $\mathbb{Z}/p^2$ (@prop:exsq-zp-extensions).
- The index $i(f) = |\operatorname{coker} f| / |\ker f|$ is multiplicative (@thm:exsq-index-product), by the snake lemma. It is $|N|/|M|$ for a map of finite modules (@prop:exsq-index-endomorphism), and $|\det A|$ for a square integer matrix with $\det A \neq 0$.
- The homology of a complex is $H_k = \ker d_k / \operatorname{im} d_{k+1}$ (@def:exsq-chain-complex). Over $\mathbb{Z}$ it comes from the Smith normal forms of the boundary matrices (@prop:exsq-homology-smith, @alg:exsq-homology). A short exact sequence of complexes gives a long exact sequence of homology (@thm:exsq-long-exact).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{coker} f$ | the cokernel of a module homomorphism, the quotient of its target by its image | @sec:exsq-diagrams |
| $i(f)$ | the index of a map $f$, the order of its cokernel over the order of its kernel | @sec:exsq-index |
| $H_k(C)$ | the $k$-th homology of a chain complex $C$ | @sec:exsq-homology |
