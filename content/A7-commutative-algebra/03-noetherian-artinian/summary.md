---
title: Summary
---

- Quotients, localizations, finitely generated algebras and finite products of Noetherian rings are Noetherian (@prop:nart-stability). In a Noetherian ring, Noetherian induction proves a property for all ideals from one step (@prop:nart-noetherian-induction).
- In a Noetherian ring a power of $\operatorname{rad}(I)$ lies in $I$, and the nilradical is nilpotent (@prop:nart-radical-power). This fails in $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$.
- Cohen's theorem: a ring is Noetherian when its primes are finitely generated (@thm:nart-cohen). A ring whose primes are principal is a principal ideal ring (@prop:nart-principal-primes).
- In an Artinian ring every prime is maximal (@prop:nart-primes-maximal), there are finitely many maximal ideals (@prop:nart-finite-maximal), and the nilradical, their intersection, is nilpotent (@cor:nart-artinian-radical).
- If a product of maximal ideals is $0$, then the ring is Noetherian exactly when it is Artinian, and then it has finite length (@lem:nart-chain-length).
- Akizuki's theorem: a ring is Artinian exactly when it is Noetherian and every prime is maximal (@thm:nart-akizuki).
- An Artinian ring is the product of its localizations at its finitely many maximal ideals, and this splitting into local rings is unique (@thm:nart-structure). It has $2^r$ idempotents, where $r$ is the number of maximal ideals.
- An Artinian local ring $(A, \mathfrak{m}, k)$ has $\mathfrak{m}^n = 0$ and $\ell(A) = \sum_i \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1}$ (@prop:nart-local-length).
- A finite algebra over a field $k$ has $\dim_k A = \sum_i \ell(A_{\mathfrak{m}_i}) [A/\mathfrak{m}_i : k]$ (@prop:nart-finite-algebra).
- A Noetherian ring is Artinian exactly when its spectrum is finite and discrete (@cor:nart-discrete).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ell(M)$ | the length of a module $M$, the length of a composition series | @sec:nart-akizuki |
| $(P : a)$ | the ideal of the $x$ with $xa$ in $P$ | @sec:nart-cohen |
| $(A, \mathfrak{m}, k)$ | a local ring $A$ with maximal ideal $\mathfrak{m}$ and residue field $k$ | @sec:nart-local |
