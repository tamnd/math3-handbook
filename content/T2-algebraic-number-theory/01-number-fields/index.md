---
title: Number fields and algebraic integers
---

Which squares are 26 less than a cube? A search finds $1 = 27 - 26$ and $42849 = 207^2 = 35^3 - 26$ (@fig:nfld-opening). To explain them, write $y^2 + 26 = (y + \sqrt{-26})(y - \sqrt{-26})$ and work with the numbers $a + b\sqrt{-26}$. The method that solved $y^2 + 2 = x^3$ in T1 then finds one of the two squares and misses the other. So before we factor, we must know which numbers of a field such as $\mathbb{Q}(\sqrt{-26})$ deserve to be called integers.

::: figure fig:nfld-opening {fig=t2-nfld-opening width=0.95}
Left: the curve $y = \sqrt{x^3 - 26}$ for $3 \leq x \leq 38$ and its two points with integer coordinates. Right: the distance from $\sqrt{x^3 - 26}$ to the nearest integer for each integer $x$ in this range. It is $0$ at $x = 3$ and at $x = 35$ only.
:::

This chapter sets up the objects of the book. A number field $K$ is a finite extension of $\mathbb{Q}$, and its integers are the elements that are roots of monic polynomials with integer coefficients. They form a ring $\mathcal{O}_K$, a lattice of rank $[K : \mathbb{Q}]$. We look at a number field through all its embeddings into $\mathbb{C}$ at once. This gives a size to each integer, only finitely many integers of a given size, and a proof that an integer with no large conjugate is $0$ or a root of unity.

## Goals

After this chapter you can:

- compute in a number field with polynomials in a primitive element, and find inverses and minimal polynomials;
- decide whether an element of a number field is an integer, by its minimal polynomial;
- write down all embeddings of a number field into $\mathbb{C}$, its signature, and the conjugates of an element;
- prove that the ring of integers has an integral basis, and give one for each quadratic field;
- list all algebraic integers of a given degree whose conjugates are bounded, and prove Kronecker's theorem;
- find the roots of unity in a number field of small degree.

## Prerequisites

From A5 you need finite extensions, the [[element-minimal-polynomial|minimal polynomial]] and the [[field-trace|field trace]] (Chapter 1), and the [[elementary-symmetric-polynomial|elementary symmetric polynomials]] with the [[resultant]] (Chapter 2). You also need separable extensions with the [[primitive-element-theorem|primitive element theorem]] (Chapter 4) and cyclotomic fields (Chapter 7). From A7 you need [[integral-element|integral elements]] and the [[integral-closure|integral closure]] (Chapter 5), and from A4 submodules of free modules (Chapter 9). From T1 you need the equation $y^2 = x^3 - 2$ (Chapter 9).
