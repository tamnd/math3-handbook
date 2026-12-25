---
title: "Conditional expectation and ergodic decomposition"
---

A system that is not ergodic has a part of measure strictly between $0$ and $1$ that no orbit leaves. If this part is not ergodic, we can cut again. Does this process end, and does it end with ergodic systems? The map $(x, y) \mapsto (x, y + x)$ of the torus shows the difficulty. It keeps each circle of @fig:edc-opening, and it is ergodic on almost every one. But there are uncountably many circles, and each has the measure $0$.

In this chapter we build a measure on each part from conditional expectations. Each system on a standard space is a mean of ergodic systems, in one way only. Over each factor a system is a family of measures on the fibers. This leads to joinings over a factor, and to a linear algebra with functions of the factor as scalars. Chapter 11 proves Furstenberg's theorem with these tools.

::: figure fig:edc-opening {fig=n16-edc-opening width=0.95}
The first $60$ points of one orbit of $(x, y) \mapsto (x, y + x)$ on each of four circles. On the circle $x = \frac13$ the orbit has three points. On the other three circles $x$ is irrational, and the orbit fills the circle evenly.
:::

## Goals

After this chapter you can:

- pass from an invariant σ-algebra to a factor map and back;
- compute conditional measures, and prove that they exist on a standard space;
- find the ergodic parts of a system, and prove that they are ergodic and unique;
- build the relatively independent joining over a factor, and use it for integrals of products of conditional expectations;
- prove that two systems are disjoint by a comparison of their eigenfunctions.

## Prerequisites

From this volume you need standard and invertible systems and factors (@def:mps-standard, @def:mps-invertible, @def:mps-factor), the σ-algebra $\mathcal{I}$ (@def:bkh-invariant-algebra, @lem:bkh-invariant) and the pointwise ergodic theorem (@thm:bkh-birkhoff). @sec:edc-joinings also uses weakly mixing systems (@thm:wmx-eigenfunctions), discrete spectrum (@def:kpm-discrete) and the definition of a joining (@def:orn-joining). @sec:edc-unique uses extreme points (@thm:uqe-extreme) and entropy (@def:kse-entropy). From P3 you need conditional expectations (@thm:cexp-existence-l1, @thm:cexp-properties), and from N6 the theorem of Riesz on measures (@thm:rmk-riesz).

In this chapter $(X, \mathcal{B}, \mu, T)$ is a system, that is, a probability space with a map that keeps the measure. A standard space is a Borel subset of a compact metric space with a probability measure on its Borel sets. We say in each statement whether the space must be standard and whether $T$ must be invertible.
