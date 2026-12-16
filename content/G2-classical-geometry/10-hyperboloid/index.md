---
title: The hyperboloid model and the Lorentz group
---

The unit sphere of Chapter 7 is the set of vectors $x$ of $\mathbb{R}^3$ with $x_1^2 + x_2^2 + x_3^2 = 1$. Change one sign and solve $x_1^2 + x_2^2 - x_3^2 = -1$ instead. The solutions form a hyperboloid of two sheets, and its upper sheet is shown in @fig:hyb-opening. On this sheet we build a plane in which a line has many parallels through a point.

::: figure fig:hyb-opening {fig=g2-hyb-opening width=0.8}
The upper sheet of the hyperboloid $x_1^2 + x_2^2 - x_3^2 = -1$ inside the light cone $x_1^2 + x_2^2 = x_3^2$. The sides of the triangle $PQR$ are cut from the sheet by planes through $0$, as the sides of a spherical triangle are cut from the sphere.
:::

The construction copies the sphere. The Lorentz form $x_1 y_1 + x_2 y_2 - x_3 y_3$ takes the place of the dot product, the lines are cut out by planes through $0$, and the motions are the matrices that keep the form. Most proofs of Chapter 7 then work again with $\cosh$ and $\sinh$ in place of $\cos$ and $\sin$.

The result is the hyperbolic plane $\mathbf{H}^2$. It satisfies all the axioms of a Hilbert plane except Playfair's axiom, so the parallel postulate does not follow from the others. The angle sum of each triangle is less than $\pi$. We finish with a Go package that Chapters 11 and 12 use again.

## Goals

After this chapter you can:

- compute with the Lorentz form, distances and lines in the hyperboloid model;
- test whether a matrix lies in $\mathrm{O}^+(2,1)$, and prove that these matrices are the isometries of $\mathbf{H}^2$;
- write each isometry as a product of at most three reflections, and classify it by its trace;
- solve a hyperbolic triangle, and prove that its angle sum is less than $\pi$;
- find the lines through a point that miss a given line, and compute the angle of parallelism;
- explain why the parallel postulate is independent of the other axioms of a Hilbert plane.

## Prerequisites

From A2 you need symmetric bilinear forms (@def:form-bilinear), the signature (@def:form-signature) and Sylvester's law of inertia (@thm:form-sylvester). From A1 you need the cross product (@def:cross-product) and orthogonal matrices (@def:orthogonal-matrix). From N1 you need $\cosh$ and $\sinh$ (@def:cosh, @def:sinh), and from A3 group actions (@def:act-action). From Chapter 1 you need the axioms of a Hilbert plane (@def:hax-hilbert-plane). Chapter 7 is the model for the whole chapter, above all @sec:sph-isometries and @sec:sph-trigonometry.
