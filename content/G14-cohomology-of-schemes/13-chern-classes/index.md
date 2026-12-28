---
title: Chern classes and intersection theory
---

A vector field on the projective plane has zeros. If they are isolated and we count them with multiplicity, there are always three (@fig:chrn-fields). Where does this number come from?

::: figure fig:chrn-fields {fig=g14-chrn-fields width=0.95}
Curves of two vector fields on $\mathbb{P}^2$. Left: three simple zeros, the corners of a triangle. Right: one zero, and it has multiplicity three.
:::

Chapter 12 cuts a cycle with one equation. A vector field has two coordinates, and this chapter cuts with $e$ equations at once. The Chern classes of a bundle give the class of the zeros of a section. The Gysin homomorphism cuts with a subscheme that has locally $d$ equations, also if the intersection is too large. With the diagonal of a smooth variety it gives a product of cycles. Serre's formula for multiplicities and the theorem of Grothendieck, Riemann and Roch are only stated.

## Goals

After this chapter you can:

- compute Chern classes with exact sequences and with roots, and count the zeros of sections;
- find normal cones, and use the Gysin homomorphism of a regular embedding;
- multiply cycles on a smooth variety, and compare the multiplicity at a point with a length;
- compute Euler characteristics from Chern numbers.

## Prerequisites

You need all of Chapter 12.

From G13 you need projective bundles and Grassmannians (@def:fop-projective-bundle, @thm:fop-grassmannian), blow-ups (@prop:prj-blow-up-pieces, @prop:prj-strict), flat families over a line (@prop:flm-curve), the dimension over a field (@prop:mph-dimension), and the relative spectrum (@thm:qcoh-relative-spec). You also need smooth schemes (@def:smo-sheaf, @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-euler, @prop:smo-permanence, @thm:smo-regular, @thm:smo-adjunction).

From A7 you need lowest forms (@lem:hsam-lowest-form), and from A10 the Koszul complex (@thm:exto-koszul-regular). From this volume you need Cohen-Macaulay rings (@def:sdua-cohen-macaulay, @prop:sdua-cm-rules) and normal sheaves (@def:cohb-normal). The examples use the lines on a cubic surface (@thm:cubs-27, @ex:cohb-line-on-cubic, @prop:cohb-hilbert-tangent). The checks of Section 13.5 use @cor:cpsp-numbers, @thm:rrcv-riemann-roch and Chapter 7 (@thm:rrsf-riemann-roch, @thm:rrsf-noether, @eq:rrsf-hodge-sum).
