---
title: Flat morphisms
---

The hyperbola $xy = t$ depends on a number $t$. When $t$ goes to $0$, it becomes the union of the two axes (@fig:flm-opening). The equation at $t = 0$ is what we expect as the last member of the family. Now look at the blow-up of the plane at the origin as a family of its fibres. Over each point except the origin the fibre is one point. Over the origin it is a whole projective line. Here the last member has nothing in common with the others.

::: figure fig:flm-opening {fig=g13-flm-opening width=0.95}
Left: the curves $xy = t$ for some $t > 0$, and the two axes for $t = 0$. Right: some fibres of the blow-up of the plane. The fibre over a point different from the origin is one point, and the fibre over the origin is a projective line, drawn as a circle.
:::

Both families are given by polynomials, and both total spaces are smooth surfaces. So what is the difference? The answer is a condition from algebra, *flatness*. A7 studied it for modules. Here it decides which families are good, and it has consequences that you can see: the dimension of the fibres does not jump, open sets have open images, and curves in space keep their degree.

A second question goes in the other direction. We often know an object only after a field extension, or on the pieces of a cover. When does it come from an object below? For flat extensions there is an exact answer, called *descent*.

## Goals

After this chapter you can:

- decide whether a morphism is flat, on stalks, on affine sets, or over a curve by its components;
- compute the dimension of a fibre from the dimensions of the source and the base;
- prove that a flat morphism of finite type is open, and that a smooth morphism is flat;
- find the flat limit of a family of curves or points, by hand and with a Gröbner basis;
- use the Hilbert polynomial to test whether a family can be flat;
- construct a module below from a module above with a descent datum;
- describe real forms of complex objects by semilinear maps, and find a conic without real points that becomes a projective line.

## Prerequisites

You need Chapters 1 to 5, 7 and 9 of this book, and from Chapter 10 regular schemes (@def:smo-regular) and smooth morphisms (@def:smo-smooth). Quasi-coherent sheaves (@def:qcoh-quasi-coherent) occur in the definition of flatness. The main tool is A7, Chapter 12: [[flat-ring-homomorphism|flat ring homomorphisms]], [[faithfully-flat-module|faithfully flat modules]], going down and the dimension formula. @sec:flm-limits and @sec:flm-computing use [[groebner-basis|Gröbner bases]] (A7, Chapter 13). @sec:flm-galois uses the Galois group of a field extension (A5, Chapter 6).
