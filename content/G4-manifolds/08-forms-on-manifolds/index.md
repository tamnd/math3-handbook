---
title: Differential forms
---

A $1$-form measures a tangent vector at each point, as the differential $df$ of a function does. A $2$-form measures a small piece of surface spanned by two tangent vectors, with its sense of turning. On a manifold such forms need no coordinates and no metric, and they pull back along every smooth map. @fig:dfm-opening draws a $1$-form as a stack of level lines, the area form of $S^2$ as a field of small squares, and a $2$-form on the torus.

::: figure fig:dfm-opening {fig=g4-dfm-opening width=1.0}
Forms of degree $1$ and $2$. (a) The $1$-form $df$ of $f(x, y) = x + y^2/4$ as the stack of the level lines $f = k/2$, with a vector $v = (0.9, 0.6)$ at $p = (0.2, 0.5)$. The value $(df)_p(v) = 1.05$ is the count of the lines that $v$ crosses, about $2.1$, times their spacing $1/2$. (b) The area form of $S^2$ as a field of small tangent squares of one area, each with an arc that turns from the east to the north, the sense of the outward normal. (c) The form $d\theta \wedge d\varphi$ on $T^2$, drawn on the square $[0, 2\pi]^2$ with its opposite sides glued: sixteen equal cells with the same counterclockwise arc.
:::

N2 built forms and the exterior derivative $d$ on open sets of $\mathbb{R}^n$, and A2 built the exterior algebra of a vector space. This chapter moves both to manifolds. A $k$-form on $M$ is a smooth choice of an alternating $k$-tensor on each tangent space. The pullback by a smooth map, the wedge product and $d$ are defined without charts, and they commute with each other. So every formula of N2 holds on $M$, and the area form of $S^2$, the angle form of the circle and the forms on $SO(3)$ and $\mathbb{R}P^2$ become examples.

The Lie derivative of Chapter 7 measures how a flow changes a tensor field. On forms it has a short expression in $d$ and the interior product, Cartan's formula. With it we show that rotations keep the area of the sphere, and that a flow keeps the volume of $\mathbb{R}^n$ exactly when its field has divergence $0$.

A form with $d\omega = 0$ need not be $d$ of another form. The angle form of the circle and the area form of the sphere are the first examples, and their failure to be exact detects holes. Chapters 9 and 10 make this precise. The last two sections show forms at work in physics. Maxwell's four equations of electromagnetism become $dF = 0$ and $d{\star}F = j$, in suitable units, for a $2$-form $F$ on space and time. Hamilton's equations of mechanics become $i_{X_H} \omega = dH$ for a symplectic form $\omega$, and the pendulum is the running example.

## Goals

After this chapter you can:

- compute wedge products and interior products of alternating tensors, and expand them in the basis of wedges;
- write differential forms on a manifold in charts, and change their components from one chart to another;
- pull forms back along smooth maps, such as the stereographic chart and the Hopf map;
- compute the exterior derivative on a manifold, and use its invariant formula;
- compute Lie derivatives of forms with Cartan's formula, and decide whether a flow keeps a volume form;
- tell closed forms from exact forms on the circle, the torus and the sphere;
- write Maxwell's equations with forms, and find a potential and its gauge freedom;
- find the Hamiltonian vector field of a function on a symplectic manifold, and prove that its flow keeps the energy and the volume;
- compute wedges, $d$ and Lie derivatives of polynomial forms with a program.

## Prerequisites

From Chapter 1 you need the stereographic charts (@eq:smf-stereographic), the torus (@ex:smf-torus), $SO(3)$ (@thm:smf-so3) and $\mathbb{R}P^2$ (@def:smf-real-projective-space). From Chapter 2 you need the cotangent bundle (@def:tgt-cotangent-bundle) and @eq:tgt-df-coordinates. From Chapter 3 you need the Hopf map (@prop:sie-hopf-map). From Chapter 4 you need bump functions (@def:pou-bump). From Chapter 5 you need flows and the Lie bracket (@def:vff-flow, @def:vff-lie-bracket). From Chapter 7 you need tensor fields, pullbacks of tensors and the Lie derivative (@def:tlie-tensor-field, @eq:tlie-pullback-tensor, @def:tlie-lie-derivative, @thm:tlie-invariance). From A2 you need [[alternating-map|alternating maps]], [[exterior-power|exterior powers]] and the [[hodge-star|Hodge star]] (@def:wedge-alternating, @thm:wedge-basis, @def:wedge-hodge-star). From N2 you need [[differential-form|differential forms]], the [[exterior-derivative|exterior derivative]] and the [[pullback-form|pullback]] on open sets (@def:k-form, @def:exterior-derivative, @def:pullback-form), with the Poincaré lemma (@thm:poincare-lemma-forms).
