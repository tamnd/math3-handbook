---
title: Differentials and smooth morphisms
---

The graph of $f = x^3 + 2x + 1$ over $\mathbb{F}_5$ has five points (@fig:smo-opening). Does it have a tangent line at the point $(2, 3)$? There is no limit over a finite field, and there are no small numbers. But the line $y = 4x$ goes through $(2, 3)$, and $f - 4x = (x - 2)^2(x - 1)$. So the line meets the graph twice at $(2, 3)$, and once more at $(1, 4)$. No other line through $(2, 3)$ has a double zero there.

::: figure fig:smo-opening {fig=g13-smo-opening width=0.7}
The graph of $x^3 + 2x + 1$ over $\mathbb{F}_5$ and its tangent line $y = 4x$ at $(2, 3)$. The program finds the slope $4$ with a number $\varepsilon$ whose square is $0$. The line meets the graph again at $(1, 4)$.
:::

The derivative of a polynomial is a rule of algebra. This chapter gives this rule a home: a module $\Omega_{B/A}$ for each homomorphism of rings $A \to B$, and a quasi-coherent sheaf $\Omega_{X/S}$ for each morphism of schemes. The rank of its fibres tells you where a morphism behaves like the projection of a product. Such a morphism is *smooth*.

A curve with integer coefficients gives a curve over $\mathbb{F}_p$ for each prime $p$. For which $p$ does the curve over $\mathbb{F}_p$ have a singular point? At the end of the chapter you can answer this for one curve, and a program answers it for many.

## Goals

After this chapter you can:

- compute the module of differentials of an algebra from its equations;
- use the two exact sequences of differentials, and find where they fail to be exact on the left;
- decide whether a morphism is smooth, étale or unramified, and find its relative dimension;
- compare smooth schemes over a field with regular schemes, also over a field that is not perfect;
- lift points of a smooth scheme step by step, and get Hensel's lemma from this;
- compute the canonical sheaf of projective space and of a smooth hypersurface;
- find the primes at which a plane curve over $\mathbb{Z}$ becomes singular.

## Prerequisites

You need Chapters 1 to 5 and Chapter 8 of this book, and the diagonal from Chapter 6. The dual numbers (@def:aff-thickening), morphisms locally of finite presentation (@def:mph-finite-type) and the fibres of a quasi-coherent sheaf (@prop:qcoh-nakayama) occur most often. From A7 the text uses regular local rings (Chapter 11) and complete local rings (Chapter 8). From A6 it uses split exact sequences (Chapter 3) and exterior powers (Chapter 8). From A5 it uses separable extensions (Chapter 4). From G7 it uses separating transcendence bases (Chapter 4), and it compares the new notions with smooth points (Chapter 5) and canonical divisors (Chapter 8). Only Section 10.10 mentions the divisors of Chapter 9, to connect two notations.
