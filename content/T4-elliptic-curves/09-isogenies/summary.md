---
title: Summary
---

- An isogeny is a nonconstant rational map $E \to E'$ with $O \mapsto O'$. It is a homomorphism, and it has the form $(r(x), \ y\,s(x))$ (@thm:isog-homomorphism, @lem:isog-form).
- The degree is the degree of $r$ and is multiplicative. An isogeny is onto, and $\#\ker \phi \leq \deg \phi$ with equality exactly for separable $\phi$ (@thm:isog-kernel-degree). The map $[n]$ is separable exactly when $p \nmid n$ (@lem:isog-differential).
- Vélu's formulas give the curve $E/G$ and the separable isogeny $E \to E/G$ with kernel $G$ for any finite subgroup $G$. The 2-isogenies over $\mathbb{F}_p$ form graphs (@thm:isog-velu).
- Every isogeny of degree $m$ has a dual with $\hat{\phi}\phi = [m]$. So $\deg[n] = n^2$, $E[n] \cong (\mathbb{Z}/n)^2$ for $p \nmid n$, and the degree is a quadratic form. Given the cited facts, this completes Hasse's bound (@thm:isog-dual, @prop:isog-deg-n).
- Each endomorphism satisfies $\alpha^2 - (\alpha + \hat{\alpha})\alpha + \deg \alpha = 0$. The ring $\operatorname{End}(E)$ is $\mathbb{Z}$, an imaginary quadratic order or a quaternion order, the last only for supersingular curves (@thm:isog-endomorphism-classification).
- For $p \nmid n$ the Weil pairing is bilinear, alternating, nondegenerate and Galois-equivariant, with bilinearity and nondegeneracy cited. It forces $\mu_n \subseteq K$ when $E[n] \subseteq E(K)$ (@thm:isog-weil-properties).
- The Tate module $T_\ell(E) \cong \mathbb{Z}_\ell^2$ carries a continuous action $\rho_\ell$ of $G_{\mathbb{Q}}$ with $\det \rho_\ell = \chi_\ell$ (@prop:isog-galois-gl2).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n]$ | the multiplication-by-$n$ map | @sec:isog-isogenies |
| $\operatorname{Hom}(E, E')$ | the isogenies from $E$ to $E'$ and the zero map | @sec:isog-isogenies |
| $\deg(\phi)$ | the degree of an isogeny $\phi$ | @sec:isog-degree |
| $c_\phi$ | the constant $r'/s$ of an isogeny $\phi$ | @sec:isog-degree |
| $E/G$ | the image curve of Vélu's isogeny with kernel $G$ | @sec:isog-velu |
| $\hat{\phi}$ | the dual of an isogeny $\phi$ | @sec:isog-dual |
| $\operatorname{End}(E)$ | the endomorphism ring of an elliptic curve $E$ | @sec:isog-endomorphisms |
| $e_n$ | the Weil pairing on $E[n]$ | @sec:isog-weil |
| $\mu_n$ | the group of $n$-th roots of 1 in an algebraic closure | @sec:isog-weil |
| $T_\ell(E)$ | the Tate module of $E$ at the prime $\ell$ | @sec:isog-weil |
| $\rho_\ell$ | the Galois action on the Tate module | @sec:isog-weil |
