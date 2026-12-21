---
title: Cup products
---

The torus and the wedge $S^1 \vee S^1 \vee S^2$ have the same homology and cohomology groups. So do $\mathbb{C}P^2$ and $S^2 \vee S^4$. Cochains are functions, and this chapter multiplies them. The product makes the cohomology of a space a ring, and the ring tells these spaces apart. On the torus the product of two classes of degree $1$ counts the points where two curves meet. On a wedge all such products vanish (@fig:cup-opening).

::: figure fig:cup-opening {fig=g5-cup-opening width=0.9}
(a) The torus $T^2$ with the curves $a$ and $b$, which meet in one point. (b) The wedge $W = S^1 \vee S^1 \vee S^2$ of two circles and a sphere, with the circles $a$ and $b$. Both spaces have one $0$-cell, two $1$-cells and one $2$-cell, and the same homology and cohomology groups.
:::

Section 10.1 states the question. Section 10.2 defines the cup product by the front face and the back face of a simplex, and proves its rules. Section 10.3 computes the rings of the surfaces, of $\mathbb{R}P^2$ and of wedge sums. Section 10.4 proves the Künneth formula for products. Section 10.5 finds the rings of the projective spaces. Section 10.6 uses the ring of $\mathbb{R}P^n$ to prove the Borsuk-Ulam theorem, and Section 10.7 defines the Hopf invariant.

## Goals

After this chapter you can:

- compute cup products of cochains on a Delta complex, by hand and with the Go package `cup`;
- find the rings of the torus, the surfaces $M_g$, $\mathbb{R}P^2$ and the Klein bottle, and of wedge sums;
- use graded commutativity and naturality to show that two spaces with the same groups are not homotopy equivalent;
- compute the ring of a product of spaces with the Künneth formula, such as the ring of $T^n$;
- prove that the rings of $\mathbb{R}P^n$ and $\mathbb{C}P^n$ are truncated polynomial rings;
- prove the Borsuk-Ulam theorem and the ham sandwich theorem;
- compute the Hopf invariant of the map $S^3 \to S^2$ of Hopf.

## Prerequisites

From Chapter 9 you need cochains and cohomology (@def:coh-cohomology, @thm:coh-cohomology-axioms) and the free case (@prop:coh-free-case, @cor:coh-quasi-iso). You also need the cohomology of Delta complexes and CW complexes (@prop:coh-cellular), and the groups of $\mathbb{R}P^n$ (@prop:coh-rpn). From Chapter 8 you need the cellular homology of the surfaces and of $\mathbb{C}P^n$ (@prop:cell-surfaces, @prop:cell-cpn). From Chapter 7 you need small chains (@prop:exc-small-chains), good pairs (@prop:exc-good-pair-quotient) and the homology of a wedge (@eq:exc-wedge). From Chapter 6 you need Delta complexes (@def:shom-delta-complex) and the Delta complex of the torus (@prop:shom-torus). From Chapter 5 you need the cells of the projective spaces (@prop:cw-projective), and from Chapter 4 the sheets of a covering (@prop:covr-sheets). From A2 you need the exterior algebra (@def:wedge-exterior-algebra).
