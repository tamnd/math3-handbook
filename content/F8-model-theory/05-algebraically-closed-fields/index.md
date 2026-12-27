---
title: Algebraically closed fields, the Lefschetz principle and the Ax-Grothendieck theorem
---

Do the polynomials $x^2 - 3x + 2$ and $x^2 - x - 2$ have a common root? Over the real numbers we can look at their graphs, as in @fig:acfm-opening. Both parabolas cross the axis at $x = 2$. Over the complex numbers we cannot draw the graphs, but one polynomial in the coefficients still gives the answer.

::: figure fig:acfm-opening {fig=f8-acfm-opening width=0.95}
The graphs of $y = x^2 - 3x + 2$ and $y = x^2 - x - 2$ over the real line, between $x = -2$ and $x = 4$. They meet the axis together at $x = 2$, and the value $R = 0$ of Section 5.1 says this from the coefficients. Complex roots, which the picture cannot show, give the same answer.
:::

For two monic quadratic polynomials $x^2 + ax + b$ and $x^2 + cx + d$, Section 5.1 shows that a common root exists in an algebraically closed field if and only if
$$ a^2 d - abc - acd + b^2 + bc^2 - 2bd + d^2 = 0 . $$
The quantifier "there is a root" has gone, and the same polynomial works in each characteristic. This chapter proves that each first-order question about algebraically closed fields has an answer of this kind, and it draws consequences in algebra and in geometry.

Section 5.2 eliminates the quantifiers with the test of Chapter 4, and Section 5.3 turns the proof into a program. Sections 5.4 to 5.7 draw consequences: the theorem of the zeros, the closures, the definable functions and the codes. Section 5.8 carries sentences from positive characteristic to $\mathbb{C}$, and Section 5.9 proves the theorem of Ax and Grothendieck.

## Goals

After this chapter you can:

- prove that the theory of algebraically closed fields eliminates quantifiers, and compute the quantifier-free form of a formula with one quantifier;
- decide which subsets of $K^n$ are definable in an algebraically closed field $K$, and show that a set such as $\mathbb{R}$ is not;
- prove the theorem of the zeros from the elimination, in the weak and in the strong form;
- compute the definable closure and the algebraic closure of a set in an algebraically closed field;
- write a definable function by rational functions on pieces, and find the code of a finite set;
- move a sentence between $\mathbb{C}$ and the algebraically closed fields of large characteristic, and know which statements cannot move;
- prove the theorem of Ax and Grothendieck, and its form for definable maps.

## Prerequisites

From F2 you need the theories $\operatorname{ACF}$ and $\operatorname{ACF}_p$ (@prop:dfn-acf-complete) and the Lefschetz principle in four forms (@lem:dfn-lefschetz), with the polynomial case of the Ax-Grothendieck theorem (@prop:dfn-ax-grothendieck). From this volume you need the closures and the imaginary elements of Chapter 1 (@def:mstr-closure, @def:mstr-eq), the ultraproducts of Chapter 3, and the test for [[quantifier-elimination|quantifier elimination]] of Chapter 4 (@thm:qelm-test). From A4 and A5 you need [[unique-factorization-domain|unique factorization]] of polynomials (@cor:pring-z-ufd), Hilbert's basis theorem (@thm:noeth-hilbert-basis), the [[algebraic-closure|algebraic closure]] of a field (@thm:aclo-uniqueness) and [[perfect-field|perfect fields]] (@def:sepn-perfect).
