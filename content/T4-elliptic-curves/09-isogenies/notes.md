---
title: Notes
---

## History

Hasse proved his bound in 1936 through the ring of endomorphisms of the curve [@hasse1936]. Section 9.4 is his method in modern dress. Deuring classified the endomorphism rings in 1941 [@deuring1941].

Weil defined his pairing in the 1940s as part of his proof of the Riemann hypothesis for curves over finite fields. Miller's algorithm dates from 1986 and was published in 2004 [@miller2004]. Vélu published his formulas in a short note of 1971 [@velu1971]. Tate proved in 1966 that over $\mathbb{F}_q$ the isogenies, tensored with $\mathbb{Z}_\ell$, are the maps of Tate modules that commute with Frobenius [@tate1966]. So two curves over $\mathbb{F}_q$ are isogenous over $\mathbb{F}_q$ exactly when they have the same number of points, the converse of @exr:isog-isogenous-count.

## Other books

[@silverman2009, Chapter III] covers this chapter in more depth. It has the proofs that we cite. [@washington2008, Chapters 11 and 12] computes the Weil pairing and Vélu's formulas with many examples.

## Links

Chapter 4 used the 2-isogeny of @prop:mord-two-isogeny for the weak Mordell theorem (@thm:mord-weak). Chapter 6 took the facts of @prop:ecff-degree on credit for Hasse's bound. Section 9.4 proves them from cited facts on the dual and on $c_\phi$. A5, Chapter 12, defined the Krull topology and the cyclotomic character used in @prop:isog-galois-gl2. A6, Chapter 1, gives the endomorphism ring of a module used in the last section.

## Where it goes

Chapter 10 studies curves whose endomorphism ring is an order in an imaginary quadratic field, the curves with complex multiplication. Serre's open image theorem says that for a curve over $\mathbb{Q}$ without complex multiplication, $\rho_\ell$ is onto for all but finitely many $\ell$. The formula $\#E(\mathbb{F}_q) = \det(I - \varphi_\ell)$ is the model for the Weil conjectures on varieties over finite fields [@weil1949], with étale cohomology in place of the Tate module. T10 proves Tate's isogeny theorem for Jacobians over finite fields, and T12 studies the representations $\rho_\ell$ in general. Over number fields the theorem is due to Faltings. Graphs like those of Section 9.3, built on supersingular curves, underlie isogeny-based cryptography, which C9 treats beside the pairing-based schemes.
