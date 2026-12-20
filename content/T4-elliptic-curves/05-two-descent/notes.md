---
title: Notes
---

## History

Fermat's method of descent, which he used to show that no right triangle with rational sides has square area, is the ancestor of this chapter. Weil traces it from Fermat's letters through Euler and Lagrange [@weil1984]. In modern terms Fermat computed a descent on $E_1$, as in @prop:tdsc-x3-minus-x.

Ernst Selmer studied the cubics $ax^3 + by^3 + cz^3 = 0$ by descent and computed large tables [@selmer1951]. He found that $3x^3 + 4y^3 + 5z^3 = 0$ has points everywhere locally but none over $\mathbb{Q}$. Lind and Reichardt had found the quartic $2w^2 = u^4 - 17v^4$ with the same property a decade earlier. Cassels studied the group of such coverings and introduced the letter Ш for it. His short book develops the theory at the level of this chapter [@cassels1991].

Birch and Swinnerton-Dyer programmed 2-descent on the EDSAC 2 computer at Cambridge [@birch1963]. Their tables of ranks, set beside counts of points modulo $p$, led to the conjecture of Chapter 12. Cremona turned descent, heights and modular symbols into algorithms and tabulated every curve of small conductor [@cremona1997].

## Where it goes

Chapter 6 counts points over finite fields, as @sec:tdsc-examples did at $p = 7$ and $p = 11$, and proves Hasse's bound. Chapter 11 returns to the curves $E_n$ with Tunnell's theorem, which settles $n = 17$. Chapter 12 states the conjecture of Birch and Swinnerton-Dyer, which predicts the rank and the order of Ш. T16 defines the Selmer group and Ш by Galois cohomology over any number field.

## Other books

[@silvermantate2015, Chapter 3] computes ranks by 2-isogeny and works out the curves $y^2 = x^3 + px$. [@silverman2009, Chapter X] treats descent in general, with the Selmer group and Ш, and gives the local images used in @sec:tdsc-local. [@cassels1991] gives complete 2-descent and the theory of coverings. [@cremona1997] describes the algorithms in the form used by modern programs.

In Mathlib [@mathlib2026], the cubic whose roots are the $e_i$ is `WeierstrassCurve.twoTorsionPolynomial`. The residues of @prop:tdsc-local-test use `ZMod` and `legendreSym`, and $\mathbb{Q}_p$ is `Padic`. The descent map, the coverings and the Selmer group are not yet in Mathlib.

## Links

T1, Chapter 1 gives Hensel lifting (@thm:zn-hensel), the engine of the $p$-adic tests. T1, Chapter 3 gives the Legendre symbol (@def:qres-legendre) and the squares modulo $2^k$ (@prop:qres-mod-2k). T1, Chapter 9 proves Legendre's theorem on conics (@thm:dio-legendre), the Hasse principle that fails for the coverings of @sec:tdsc-selmer. N3, Chapter 3 builds the $p$-adic numbers (@def:cmpl-p-adic-numbers). Chapter 4 of this volume proves Mordell's theorem (@thm:mord-mordell), which @thm:tdsc-rank-formula uses, and the index formula (@prop:mord-index-formula) behind @sec:tdsc-isogeny.
