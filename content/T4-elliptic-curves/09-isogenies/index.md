---
title: Isogenies and endomorphisms
---

The map $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ takes $y^2 = x^3 - x$ to $y^2 = x^3 + 4x$ and respects the group laws. It sends $T = (0, 0)$ to $O'$, so $P$ and $P + T$ have the same image (@fig:isog-opening).

::: figure fig:isog-opening {fig=t4-isog-opening width=0.95}
The 2-isogeny $\phi$ from $E : y^2 = x^3 - x$ (left) to $E' : y^2 = x^3 + 4x$ (right) on real points. The point $P = (2, \sqrt6)$ on the branch of $E$ and the point $P + T = (-1/2, \sqrt6/4)$ on the oval have the same image $\phi(P) = (3/2, 5\sqrt6/4)$. The dashed arrow from $T = (0, 0)$ marks $\phi(T) = O'$.
:::

Chapters 4 and 6 took facts about such maps on credit, and this chapter proves most of them. The degree of a separable isogeny counts its kernel. Vélu's formulas build an isogeny with a given finite kernel, and every isogeny has a dual.

Given the facts it cites, the dual completes the proof of Hasse's bound. The endomorphism ring of a curve is $\mathbb{Z}$, an order in an imaginary quadratic field or an order in a quaternion algebra. The Weil pairing forces roots of unity into fields that contain $E[n]$. On the Tate module the absolute Galois group acts by $2 \times 2$ matrices.

## Goals

After this chapter you can:

- compute the degree, the kernel and the separability of an isogeny from its formulas;
- build the isogeny with a given finite kernel by Vélu's formulas, over $\mathbb{Q}$ and over $\mathbb{F}_p$;
- use the dual isogeny, and decide whether $\operatorname{End}(E)$ is commutative in examples;
- compute the Weil pairing by Miller's functions, and describe the Galois action on the Tate module.

## Prerequisites

From Chapter 2 you need [[weierstrass-equation|Weierstrass equations]] (@def:glaw-weierstrass) and the [[group-law-elliptic|group law]] (@def:glaw-group). From Chapter 3 you need [[torsion-point|torsion points]] (@def:tors-torsion-point) and [[division-polynomial|division polynomials]] (@def:tors-division-polynomial). From Chapter 4 you need the 2-isogeny (@prop:mord-two-isogeny). From Chapter 6 you need the [[frobenius-endomorphism|Frobenius endomorphism]] (@def:ecff-frobenius), its [[trace-of-frobenius|trace]] (@def:ecff-trace) and [[supersingular-curve|supersingular curves]] (@def:ecff-supersingular). From Chapter 8 you need the maps between tori (@thm:ctor-maps). From A5 you need Artin's theorem, [[inverse-limit|inverse limits]] (@def:igal-inverse-limit), the [[krull-topology|Krull topology]] (@def:igal-krull) and the [[absolute-galois-group|absolute Galois group]].
