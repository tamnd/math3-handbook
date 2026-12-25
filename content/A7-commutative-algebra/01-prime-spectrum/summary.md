---
title: Summary
---

- The prime spectrum $\operatorname{Spec} A$ is the set of the prime ideals of $A$ (@def:prsp-spectrum). An element $f$ has a value at each point $\mathfrak{p}$, its class in $A/\mathfrak{p}$.
- The nilradical is the intersection of all primes (@thm:prsp-nilradical), so $f$ vanishes at every point exactly when it is nilpotent. The radical of $I$ is the intersection of the primes that contain $I$ (@cor:prsp-radical-primes).
- The sets $V(I)$ are the closed sets of the Zariski topology (@def:prsp-zariski). The basic open sets $D(f)$ form a basis. The spectrum is quasi-compact (@prop:prsp-quasi-compact), and a ring map gives a continuous map backward (@prop:prsp-functorial).
- The maps $V$ and $I$ are inverse bijections between the radical ideals and the closed sets (@thm:prsp-correspondence). The closure of a point $\mathfrak{p}$ is $V(\mathfrak{p})$, so the closed points are the maximal ideals.
- The idempotents of $A$ match the open and closed sets of $\operatorname{Spec} A$ (@prop:prsp-idempotents).
- The irreducible closed sets are the sets $V(\mathfrak{p})$, each with the unique generic point $\mathfrak{p}$ (@thm:prsp-irreducible). The irreducible components are the sets $V(\mathfrak{p})$ for the minimal primes $\mathfrak{p}$ (@cor:prsp-minimal-components).
- The spectrum of a Noetherian ring is a Noetherian space (@prop:prsp-noetherian-space). A Noetherian space has finitely many irreducible components (@thm:prsp-components), so a Noetherian ring has finitely many minimal primes.
- The Krull dimension is the supremum of the lengths of the chains of primes (@def:prsp-krull-dimension). A field has dimension $0$, $\mathbb{Z}$ and $k[x]$ have dimension $1$, and $\mathbb{Z}[x]$ has dimension $2$ (@prop:prsp-dim-zx). Also $\operatorname{ht}(\mathfrak{p}) + \dim A/\mathfrak{p} \le \dim A$ (@prop:prsp-height-dim).
- A spectrum is quasi-compact and $T_0$, and it is $T_1$ exactly when every prime is maximal. Hochster's theorem describes the spaces that are spectra.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Spec} A$ | the prime spectrum of a ring $A$ | @sec:prsp-opening |
| $\operatorname{nil}(A)$ | the nilradical of $A$ | @sec:prsp-radical |
| $\operatorname{rad}(I)$ | the radical of an ideal $I$ | @sec:prsp-radical |
| $V(I)$ | the primes that contain $I$, a closed set | @sec:prsp-zariski |
| $D(f)$ | the primes that do not contain $f$, a basic open set | @sec:prsp-zariski |
| $I(Y)$ | the intersection of the primes in a set $Y$ | @sec:prsp-correspondence |
| $\overline{Y}$ | the closure of a set $Y$ of points | @sec:prsp-correspondence |
| $\dim A$ | the Krull dimension of $A$ | @sec:prsp-dimension |
| $\operatorname{ht}(\mathfrak{p})$ | the height of a prime ideal | @sec:prsp-dimension |
