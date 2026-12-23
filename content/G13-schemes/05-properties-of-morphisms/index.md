---
title: Properties of schemes and of morphisms
---

Take the plane and send the point $(x, y)$ to $(x, xy)$. Which points of the plane do you hit? The image is the plane without the line $x = 0$, together with the origin (@fig:mph-opening). This set is not open, and it is not closed. What can the image of a polynomial map be?

::: figure fig:mph-opening {fig=g13-mph-opening width=0.95}
The map $(x, y) \mapsto (x, xy)$. Left: horizontal lines and the line $x = 0$ in the source. Right: their images. The horizontal lines become the lines through the origin, and the line $x = 0$ becomes one point. The open circles show that the vertical axis without the origin is not in the image.
:::

The answer is short: the image is a finite union of sets that are the intersection of an open and a closed set. This is a theorem of Chevalley. It needs one condition on the map, that it is described by finitely many coordinates. The map $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ does not satisfy it, and its image is not of this form.

This chapter gives names to such conditions. Most of them are conditions on a morphism and not on a scheme, because a morphism is a family of schemes. For each condition we ask the same questions. Can we test it on affine pieces? Does it remain for a composition and after a change of the base? What does it say about the fibres and the image? In the second half we count closed points, measure dimensions of fibres, move results from the rational numbers to almost all primes, and make a scheme normal.

## Goals

After this chapter you can:

- test on one affine cover whether a morphism is quasi-compact, affine, of finite type or finite;
- find the image of a morphism of finite type, by hand and by elimination;
- tell apart finite, integral and quasi-finite morphisms, with an example for each difference;
- count the closed points of each degree of a scheme over a finite field;
- compute the dimension of a scheme of finite type over a field, and tell where the dimension of a fibre jumps;
- spread a property of the generic fibre out to an open set of the base;
- find the normalization of a curve and of a ring of algebraic numbers, and say when it is finite.

## Prerequisites

You need Chapters 3 and 4 of this book: affine communication (@lem:schm-communication), the criterion for affine schemes (@thm:schm-affine-criterion), fibres, base change and closed subschemes. From A7 you need integral extensions (Chapter 5), Noether normalization and the dimension of affine domains (Chapter 6) and the dimension formula for fibres (Chapter 7). The last section uses the Gröbner bases of its Chapter 13. From G7 the text recalls the [[constructible-set|constructible sets]] of Chapter 4.
