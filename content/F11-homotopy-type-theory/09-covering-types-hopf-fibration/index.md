---
title: "Covering spaces and the Hopf fibration"
---

A family of types over a type $B$ is a space over $B$: each point of $B$ gets a fiber, and each path of $B$ moves the fibers. This chapter studies such families in two ways. When the fibers are sets, the families are the coverings, and we classify them by actions of the fundamental group. When the fibers are not sets, the long exact sequence connects the homotopy groups of the fiber, the total space and the base. Then we build a family of circles over the $2$-sphere whose total space is the $3$-sphere, and compute $\pi_2(S^2) \cong \mathbb{Z}$ from it. @fig:hfib-rings shows the circles of this family as linked rings.

::: figure fig:hfib-rings {fig=f11-hfib-rings width=0.8}
Fibers of the Hopf fibration, drawn in space by the stereographic projection. Each ring is the fiber over one point of a circle of latitude on $S^2$. Each two rings link once, and together the rings of one latitude fill a torus.
:::

## Goals

After this chapter you can:

- classify the coverings of a pointed $0$-connected type by the sets with an action of its fundamental group, and count small coverings;
- give the fiber sequence of a pointed map, and prove that its homotopy groups form a long exact sequence;
- use exactness and connectivity to compute homotopy groups;
- define an H-space, and show that the circle is one;
- build the Hopf construction on an H-space, and prove that its total space is a join;
- compute $\pi_2(S^2) \cong \mathbb{Z}$ with the Hopf fibration, and compare it with the classical map of Hopf.

## Prerequisites

You need Chapter 2: loop spaces (@def:pths-loops), transport (@thm:pths-transport-paths) and paths in a $\Sigma$-type (@thm:pths-sigma-paths). You need Chapter 3: the [[homotopy-fibre-of-map|homotopy fiber of a map]] and the fibers of a projection (@prop:eqvt-fibre-projection). You need Chapter 4: the [[univalence-axiom|univalence axiom]] and function extensionality (@thm:uafe-funext). You need Chapter 6: the [[suspension-type|suspension]], the [[join-of-types|join]] and the [[flattening-lemma|flattening lemma]] (@thm:hits-flattening). You need Chapter 7: [[connected-type|connected types]], [[connected-map|connected maps]] and set quotients (@thm:trnc-connected-induction, @def:trnc-quotient). You need Chapter 8: the [[homotopy-group-of-type|homotopy groups of a type]] (@prop:scir-groups) and the [[universal-cover-of-circle|universal cover of the circle]] (@thm:scir-loops). From Volume A3 you need [[group-action|group actions]] and their orbits (@def:act-action, @thm:act-burnside). From Volume G5 you need [[covering-space|covering spaces]] (@thm:covr-classification) and the Hopf invariant (@thm:cup-hopf-map) for comparison and for one exercise about spaces.
