---
title: Notes
---

## History

Hasse proved his bound in 1936 through the ring of endomorphisms of the curve, which he called meromorphisms [@hasse1936]. The degree as a quadratic form and the dual of Frobenius, as in Section 9.4, are his method in modern dress. Deuring classified the endomorphism rings in 1941 [@deuring1941]. He found the quaternion orders of supersingular curves, the case of @exr:isog-deuring1941.

Weil defined his pairing in the 1940s as part of his proof of the Riemann hypothesis for curves over finite fields. Miller's algorithm dates from 1986 and was published in 2004 [@miller2004]; it made the pairing a tool of computation and later of cryptography. Vélu published his formulas in a short note of 1971 [@velu1971]. Tate proved in 1966 that over $\mathbb{F}_q$ the map from $\operatorname{Hom}(E, E') \otimes \mathbb{Z}_\ell$, for isogenies defined over $\mathbb{F}_q$, to the maps $T_\ell(E) \to T_\ell(E')$ that commute with Frobenius is an isomorphism [@tate1966]. So two curves over $\mathbb{F}_q$ are isogenous over $\mathbb{F}_q$ exactly when they have the same number of points, the converse of @exr:isog-isogenous-count.

## Other books

[@silverman2009, Chapter III] covers this chapter in more depth, with the proofs that we cite: the extension of rational maps, the dual for inseparable maps, the Weil pairing and the rank bound. [@washington2008, Chapters 11 and 12] computes the Weil pairing and Vélu's formulas with many examples, at the level of this chapter.

## Links

Chapter 4 used the 2-isogeny of @prop:mord-two-isogeny for the weak Mordell theorem (@thm:mord-weak), and @fig:mord-isogeny draws it. Chapter 6 took the facts of @prop:ecff-degree on credit for Hasse's bound, and Section 9.4 proves them. Chapter 8 found the maps of tori (@thm:ctor-maps), which over $\mathbb{C}$ are the isogenies. A5, Chapter 12, defined the Krull topology and the cyclotomic character used in @prop:isog-galois-gl2. A6, Chapter 1, gives the endomorphism ring of a module used in @sec:isog-endomorphism-modules.

## Where it goes

Chapter 10 studies curves whose endomorphism ring is an order in an imaginary quadratic field, the curves with complex multiplication. Their j-invariants generate class fields. The open image theorem of Serre says that for a curve over $\mathbb{Q}$ without complex multiplication, the image of $\rho_\ell$ is all of $\operatorname{GL}_2(\mathbb{Z}_\ell)$ for all but finitely many $\ell$. The formula $\#E(\mathbb{F}_q) = \det(I - \varphi_\ell)$ is the model for the Weil conjectures on varieties over finite fields [@weil1949], with étale cohomology in place of the Tate module. T10 proves Tate's isogeny theorem for Jacobians over finite fields, and T12 studies the representations $\rho_\ell$ in general. Over number fields the theorem is due to Faltings: the Tate module with its Galois action determines a curve up to isogeny. Graphs like those of Section 9.3, built on supersingular curves, underlie isogeny-based cryptography, which C9 treats beside the pairing-based schemes.
