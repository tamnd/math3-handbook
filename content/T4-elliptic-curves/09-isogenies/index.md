---
title: Isogenies and endomorphisms
---

The map $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ takes $y^2 = x^3 - x$ to $y^2 = x^3 + 4x$ and respects the group laws. It sends $T = (0, 0)$ to $O'$, so it sends $P$ and $P + T$ to the same point (@fig:isog-opening).

::: figure fig:isog-opening {fig=t4-isog-opening width=0.95}
The 2-isogeny $\phi$ from $E : y^2 = x^3 - x$ (left) to $E' : y^2 = x^3 + 4x$ (right) on real points. The point $P = (2, \sqrt6)$ on the branch of $E$ and the point $P + T = (-1/2, \sqrt6/4)$ on the oval have the same image $\phi(P) = (3/2, 5\sqrt6/4)$. The dashed arrow from $T = (0, 0)$ marks $\phi(T) = O'$.
:::

Chapter 4 used this map and its partner to prove the weak Mordell theorem, and Chapter 6 bounded $\#E(\mathbb{F}_q)$ with the Frobenius endomorphism. Both proofs took facts about such maps on credit. This chapter proves most of them. It defines isogenies and their degrees, and shows that the degree of a separable isogeny counts its kernel. Vélu's formulas build an isogeny with any given finite kernel, and every isogeny has a dual that reverses it up to multiplication by the degree.

The dual makes the degree a positive definite quadratic form, which completes the proof of Hasse's bound. The endomorphisms of a curve form a ring, and that ring is $\mathbb{Z}$, an order in an imaginary quadratic field or an order in a quaternion algebra. The Weil pairing on $E[n]$ forces roots of unity into fields that contain $E[n]$. The Tate module collects the points of $\ell$-power order into $\mathbb{Z}_\ell^2$, on which the absolute Galois group acts by $2 \times 2$ matrices. A last section links this action to the endomorphism rings of A6.

## Goals

After this chapter you can:

- compute the degree, the kernel and the separability of an isogeny from its formulas;
- build the isogeny with a given finite kernel by Vélu's formulas, over $\mathbb{Q}$ and over $\mathbb{F}_p$;
- use the dual isogeny to compute degrees, and decide whether $\operatorname{End}(E)$ is commutative in examples;
- compute the Weil pairing by Miller's functions, and describe the Galois action on the Tate module.

## Prerequisites

From Chapter 2 you need [[weierstrass-equation|Weierstrass equations]] (@def:glaw-weierstrass) and the [[group-law-elliptic|group law]] (@def:glaw-group). From Chapter 3 you need [[torsion-point|torsion points]] (@def:tors-torsion-point) and [[division-polynomial|division polynomials]] (@def:tors-division-polynomial). From Chapter 4 you need the 2-isogeny (@prop:mord-two-isogeny). From Chapter 6 you need the [[frobenius-endomorphism|Frobenius endomorphism]] (@def:ecff-frobenius), its [[trace-of-frobenius|trace]] (@def:ecff-trace) and [[supersingular-curve|supersingular curves]] (@def:ecff-supersingular). From Chapter 8 you need the maps between tori (@thm:ctor-maps) and the Galois action on torsion (@prop:ctor-galois-torsion). From A5 you need Artin's theorem (@thm:ftgt-artin), [[inverse-limit|inverse limits]] (@def:igal-inverse-limit), the [[krull-topology|Krull topology]] (@def:igal-krull) and the [[absolute-galois-group|absolute Galois group]].
