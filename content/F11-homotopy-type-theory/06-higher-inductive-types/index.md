---
title: "Higher inductive types: the circle, suspensions, pushouts"
---

An inductive type is given by its points. A higher inductive type is given by its points and by paths between them. With such rules we build the circle from one point and one loop, and we glue types along a third type to get pushouts. Suspensions, spheres, joins, wedges and cofibers are pushouts. The rules say how to map out of these types, and maps out are all we know of them. So this chapter proves its theorems by maps out: a type is known by its maps out, and a family over a pushout has a pushout as its total space. @fig:hits-sphere-tower shows the first spheres, each glued from two copies of a point along the sphere before it.

::: figure fig:hits-sphere-tower {fig=f11-hits-sphere-tower width=0.9}
The spheres $S^0$, $S^1$ and $S^2$. The sphere $S^0 = \mathbf{2}$ has two points. The suspension of a type adds two poles $\mathrm{N}$ and $\mathrm{S}$ and a meridian from $\mathrm{N}$ to $\mathrm{S}$ for each point of the type. The two meridians over $S^0$ form a circle, and the meridians over the circle form a sphere.
:::

## Goals

After this chapter you can:

- state the rules of the circle and of a pushout, with the universe of each type and the computation rules, and derive recursion from induction;
- compute the type of maps out of the circle, a pushout, a suspension, a join, a wedge and a cofiber;
- prove that the circle is the suspension of $\mathbf{2}$, and that pointed maps out of a suspension are pointed maps into a loop space;
- prove that two types are equivalent from a natural equivalence of their maps out;
- describe a family over a pushout by data on the pieces, and compute its total space with the flattening lemma;
- prove that the join of two circles is the sphere $S^3$.

## Prerequisites

You need Chapter 2: [[dependent-action-on-paths|dependent action on paths]] (@def:pths-apd), transport (@prop:pths-transport-laws, @thm:pths-transport-paths), paths over paths (@def:pths-over), paths in Σ-types (@thm:pths-sigma-paths) and pointed types with their loop spaces (@def:pths-pointed, @def:pths-loops). You need Chapter 3: singletons (@prop:eqvt-singleton), inverses (@lem:eqvt-biinv-inverse), the calculus of equivalences (@sec:eqvt-calculus) and the [[fundamental-theorem-of-identity-types|fundamental theorem]] (@thm:eqvt-fundamental-identity). You need Chapter 4: transport along $\mathrm{ua}$ (@lem:uafe-transport-ua), a loop of the universe that is not $\mathrm{refl}$ (@prop:uafe-universe-not-set), equivalence induction (@thm:uafe-equivalence-induction), [[function-extensionality]] (@thm:uafe-funext) and the maps out of the type formers (@prop:uafe-universal, @prop:uafe-choice). From Chapter 1 you need the list of what the volume assumes (@sec:mltt-axioms), where the circle and the pushout first appear. From Chapter 5 you need only the words set and proposition. From G5 you need the suspension of a space for comparison, and no proof uses it.
