---
title: Summary
---

- An isogeny is a nonconstant rational map $E \to E'$ with $O \mapsto O'$. It is a homomorphism, and it has the form $(r(x), \ y\,s(x))$ (@def:isog-isogeny, @thm:isog-homomorphism, @lem:isog-form).
- The degree is the degree of $r$ and is multiplicative. An isogeny is onto, and $\#\ker \phi \leq \deg \phi$ with equality exactly for separable $\phi$. The map $[n]$ is separable exactly when $p \nmid n$ (@def:isog-degree, @lem:isog-field-degree, @thm:isog-kernel-degree, @lem:isog-differential).
- Vélu's formulas give the curve $E/G$ and the separable isogeny $E \to E/G$ with kernel $G$ for any finite subgroup $G$. The 2-isogenies over $\mathbb{F}_p$ form graphs (@thm:isog-velu, @alg:isog-velu, @prop:isog-two-isogeny, @alg:isog-graph).
- Every isogeny of degree $m$ has a dual with $\hat{\phi}\phi = [m]$ and $\phi\hat{\phi} = [m]$, and the dual is additive. So $\deg[n] = n^2$, $E[n] \cong (\mathbb{Z}/n)^2$ for $p \nmid n$, and the degree is a positive definite quadratic form, which completes Hasse's bound (@lem:isog-factor, @thm:isog-dual, @prop:isog-deg-n, @prop:isog-deg-quadratic).
- Each endomorphism satisfies $\alpha^2 - (\alpha + \hat{\alpha})\alpha + \deg \alpha = 0$. The ring $\operatorname{End}(E)$ is $\mathbb{Z}$, an imaginary quadratic order or a quaternion order, the last only for supersingular curves (@def:isog-endomorphism-ring, @thm:isog-endomorphism-classification).
- The Weil pairing, computed from Miller's functions, is bilinear, alternating, nondegenerate and Galois-equivariant. It forces $\mu_n \subseteq K$ when $E[n] \subseteq E(K)$ (@def:isog-weil-pairing, @thm:isog-weil-properties, @alg:isog-miller, @prop:isog-roots-of-unity).
- The Tate module $T_\ell(E) \cong \mathbb{Z}_\ell^2$ carries a continuous action $\rho_\ell$ of $G_{\mathbb{Q}}$ with $\det \rho_\ell = \chi_\ell$, and $\operatorname{End}(E)$ embeds in $M_2(\mathbb{Z}_\ell)$ with $\det \alpha_\ell = \deg \alpha$ (@def:isog-tate-module, @prop:isog-galois-gl2, @eq:isog-tate-rep).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[n]$ | the multiplication-by-n map P to nP of an elliptic curve | @sec:isog-isogenies |
| $\operatorname{Hom}(E, E')$ | the group of isogenies from E to E' together with the zero map | @sec:isog-isogenies |
| $\deg \phi$ | the degree of an isogeny phi | @sec:isog-degree |
| $c_\phi$ | the constant r'/s of an isogeny phi, nonzero exactly when phi is separable | @sec:isog-degree |
| $E/G$ | the image curve of the isogeny with kernel G given by Vélu's formulas | @sec:isog-velu |
| $\hat{\phi}$ | the dual of an isogeny phi | @sec:isog-dual |
| $\operatorname{End}(E)$ | the endomorphism ring of an elliptic curve E | @sec:isog-endomorphisms |
| $e_n$ | the Weil pairing on E[n] with values in the n-th roots of unity | @sec:isog-weil |
| $\mu_n$ | the group of n-th roots of 1 in an algebraic closure | @sec:isog-weil |
| $T_\ell(E)$ | the Tate module of E at the prime l, the inverse limit of the groups E[l^k] | @sec:isog-weil |
| $\rho_\ell$ | the action of the absolute Galois group of Q on the Tate module, as 2 by 2 matrices over the l-adic integers | @sec:isog-weil |
