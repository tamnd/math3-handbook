---
title: Summary
---

- Let the fibre of a fibre bundle have a free cohomology with a finite basis, and let classes on the total space restrict to a basis on each fibre. Then $H^*(E)$ is a free module over $H^*(B)$ with these classes as a basis (@thm:swhc-leray-hirsch). The same holds for pairs (@prop:swhc-relative) and gives the Künneth formula for products (@cor:swhc-kunneth).
- A bundle $E$ of rank $k$ gives the bundle $P(E)$ of the lines in its fibres, with the line bundle $\ell_E$ and the class $x_E = w_1(\ell_E)$ (@prop:swhc-projective-bundle). The powers $1, x_E, \dots, x_E^{k-1}$ form a basis over $H^*(B)$, and $x_E^k$ is a combination of them whose coefficients are the Stiefel-Whitney classes (@def:swhc-classes, @prop:swhc-relation).
- The classes are natural, they vanish above the rank, they satisfy the Whitney formula $w(E \oplus F) = w(E) \, w(F)$, and the tautological line bundle over $\mathbb{R}P^\infty$ has $w = 1 + a$ (@thm:swhc-axioms). These four properties determine the classes (@prop:swhc-unique). A bundle with $m$ independent sections has $w_i = 0$ for $i > k - m$ (@cor:swhc-sections).
- Over the flag bundle $\operatorname{Fl}(E)$ each bundle becomes a sum of line bundles, and the pullback of cohomology is injective (@thm:swhc-splitting). So an identity between the classes of sums of line bundles holds for all bundles. This gives the classes of $E \otimes L$ for a line bundle $L$ (@prop:swhc-tensor).
- The tangent bundle of $\mathbb{R}P^n$ has $w = (1 + a)^{n+1}$ (@prop:swhc-projective). So $\mathbb{R}P^n$ is parallelizable only if $n + 1$ is a power of $2$ (@prop:swhc-parallelizable), and a real division algebra has a dimension that is a power of $2$ (@prop:swhc-division). An immersion in $\mathbb{R}^{n+k}$ forces $\bar w_i = 0$ for $i > k$ (@prop:swhc-dual-classes), and $\mathbb{R}P^{2^r}$ does not immerse in $\mathbb{R}^{2^{r+1}-2}$ (@prop:swhc-immersion).
- The cohomology of $\operatorname{Gr}_k$ with coefficients in $\mathbb{Z}/2$ is the polynomial ring on $w_1, \dots, w_k$, and it maps onto the symmetric polynomials in $k$ classes of degree $1$ (@thm:swhc-grassmannian). So each characteristic class with coefficients in $\mathbb{Z}/2$ is one polynomial in the Stiefel-Whitney classes (@cor:swhc-all-classes).
- The class $w_1$ classifies line bundles (@prop:swhc-line-bundles), and a bundle is orientable exactly if $w_1 = 0$ (@prop:swhc-orientable). An oriented bundle of rank at least $3$ over a CW complex has $w_2 = 0$ exactly if it is trivial over the $2$-skeleton (@thm:swhc-w2).
- The Stiefel-Whitney numbers of a closed manifold are the values of the monomials in its classes on the fundamental class (@def:swhc-numbers). They are $0$ for a boundary, so they are homomorphisms on $\mathfrak{N}_n$ (@prop:swhc-boundary). They show that $\mathfrak{N}_4$ has at least four elements (@prop:swhc-n4).
- A short program computes the classes of $\mathbb{R}P^n$ and the bounds for immersions, and the relations in the cohomology of $\operatorname{Gr}_2(\mathbb{R}^N)$ (@eq:swhc-dual-recursion).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(E)$ | the space of the lines in the fibres of a bundle $E$ | @sec:swhc-classes |
| $\ell_E$ | the tautological line bundle over $P(E)$ | @sec:swhc-classes |
| $x_E$ | the class $w_1(\ell_E)$ of degree $1$ of $P(E)$ | @sec:swhc-classes |
| $w_i(E)$ | the $i$-th Stiefel-Whitney class of a bundle $E$ | @sec:swhc-classes |
| $w(E)$ | the total Stiefel-Whitney class $1 + w_1(E) + w_2(E) + \cdots$ | @sec:swhc-classes |
| $\operatorname{Fl}(E)$ | the bundle of the flags of orthogonal lines in the fibres of $E$ | @sec:swhc-splitting |
| $\bar w(M)$ | the dual class $w(TM)^{-1}$ of a manifold $M$ | @sec:swhc-projective |
| $\mu_L$ | the homomorphism $\pi_1(X, x_0) \to \mathbb{Z}/2$ that records where a line bundle $L$ turns over | @sec:swhc-low |
| $w_r[M]$ | the Stiefel-Whitney number of a closed manifold $M$ for a partition $r$ | @sec:swhc-numbers |
