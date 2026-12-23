---
title: Summary
---

- The module $\Omega_{B/A}$ has the generators $db$, and it represents the derivations of $B$ over $A$. For $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ it is the cokernel of the matrix of the derivatives (@prop:smo-jacobian).
- Two exact sequences compute differentials for $A \to B \to C$ and for a quotient $C = B/J$ (@thm:smo-sequences). For a finitely generated extension $K/k$ with $k$ perfect, $\dim\Omega_{K/k}$ is the transcendence degree (@prop:smo-fields).
- The modules glue to the sheaf $\Omega_{X/S}$, the conormal sheaf of the diagonal (@prop:smo-affine-sheaf). On $\mathbb{P}^n$ the Euler sequence computes it (@thm:smo-euler).
- A morphism is smooth if it is locally given by $r$ equations in $n$ variables with an invertible $r \times r$ minor. Then $\Omega_{X/S}$ is locally free of rank $n - r$ (@prop:smo-locally-free).
- Over a field, smooth means that the rank of $\Omega$ is the dimension. Smooth implies regular, and over a perfect field the converse holds (@thm:smo-regular). The curve $y^2 = x^p - t$ is regular and not smooth (@ex:smo-regular-not-smooth).
- Étale means smooth of relative dimension $0$. A smooth morphism is locally étale over an affine space (@thm:smo-etale-local).
- Smooth, unramified and étale morphisms are those for which first-order thickenings have local lifts, at most one lift, and exactly one lift (@thm:smo-lifting). Hensel's lemma is a consequence (@cor:smo-hensel).
- The canonical sheaf is $\omega_X = \det\Omega_X$. For a smooth hypersurface of degree $d$ in $\mathbb{P}^n$ it is $\mathcal{O}(d - n - 1)$ (@cor:smo-hypersurface).
- Over $\mathbb{C}$, smooth morphisms of smooth schemes are the algebraic maps that are submersions of manifolds (@prop:smo-submersion).
- The bad primes of a plane curve are found with resultants (@alg:smo-bad-primes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A[\varepsilon]$ | the dual numbers $A[x]/(x^2)$ | @sec:smo-opening |
| $\Omega_{B/A}$, $d$ | the module of Kähler differentials with its derivation | @sec:smo-kaehler |
| $\Omega_{X/S}$ | the sheaf of differentials of $X$ over $S$ | @sec:smo-sheaf |
| $\mathcal{I}/\mathcal{I}^2$ | the conormal sheaf of a closed immersion | @sec:smo-sheaf |
| $\det\mathcal{E}$ | the top exterior power of a locally free sheaf | @sec:smo-canonical |
| $\omega_{X/S}$, $\omega_X$ | the canonical sheaf | @sec:smo-canonical |
| $K_X$ | a canonical divisor | @sec:smo-canonical |
