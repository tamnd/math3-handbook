---
title: Summary
---

- An ideal whose radical is maximal is primary (@prop:pdec-maximal-radical). A power of a prime need not be primary: on the cone $xy = z^2$, $\mathfrak{p} = (x, z)$ has $\mathfrak{p}^2 = (x) \cap \mathfrak{m}^2$ (@prop:pdec-power-not-primary).
- The symbolic power $\mathfrak{p}^{(n)}$ is the smallest $\mathfrak{p}$-primary ideal that contains $\mathfrak{p}^n$ (@prop:pdec-symbolic).
- A minimal primary decomposition has distinct radicals and no redundant piece. Over a Noetherian ring every ideal $I \neq A$ has one (@prop:pdec-minimal-exists).
- First uniqueness theorem: the radicals of a minimal decomposition of $I$ are the primes among the $\operatorname{rad}(I : x)$, so they depend only on $I$ (@thm:pdec-first-uniqueness).
- Over a Noetherian ring, $\operatorname{Ass} M$ is not empty for $M \neq 0$, finite for $M$ finitely generated, and its union is the set of the zero divisors on $M$ (@prop:pdec-ass-nonempty, @prop:pdec-ass-finite, @thm:pdec-zero-divisors).
- Associated primes behave well along exact sequences and localizations (@prop:pdec-ass-exact). The minimal elements of $\operatorname{Ass} M$ and $\operatorname{Supp} M$ agree (@thm:pdec-ass-supp).
- The radicals of a minimal decomposition of $I$ form $\operatorname{Ass}(A/I)$ (@prop:pdec-ass-decomposition). The isolated ones are the minimal primes of $I$ (@prop:pdec-isolated-minimal).
- Second uniqueness theorem: the component at an isolated prime $\mathfrak{p}$ is the contraction of $I A_{\mathfrak{p}}$ (@thm:pdec-second-uniqueness). The components at embedded primes can move, as for $(x^2, xy)$.
- Every proper submodule of a Noetherian module is an intersection of irreducible ones, which are primary (@prop:pdec-irreducible-primary). So submodules have primary decompositions, with $\operatorname{Ass}(M/N)$ as the radicals (@cor:pdec-modules).
- A monomial ideal splits as $(I, uv) = (I, u) \cap (I, v)$ for monomials $u$, $v$ without a common variable (@prop:pdec-monomial), and @alg:pdec-monomial turns this into a minimal decomposition.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(I : x)$ | the ideal quotient, the $a$ with $ax \in I$ | @sec:pdec-primary |
| $\mathfrak{p}^{(n)}$ | the $n$-th symbolic power of a prime $\mathfrak{p}$ | @sec:pdec-primary |
| $\operatorname{Ass} M$ | the set of the associated primes of a module $M$ | @sec:pdec-associated |
