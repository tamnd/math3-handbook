---
title: The Liouville-Arnold theorem
---

A planet returns to its place after one period. The curve of @fig:larn-opening never returns, but it is not without order: it has two frequencies, and it fills a rectangle evenly. A free rigid body moves in a similar way. The runs of the double pendulum in Chapter 2 look different: two motions with almost the same start separate fast. What makes the difference?

::: figure fig:larn-opening {fig=c8-larn-opening width=0.95}
Motions of two oscillators that do not act on each other, in the plane of $q^1$ and $q^2$. (a) The frequencies are $1$ and $2$. The orbit closes after the time $2\pi$. (b) The frequencies are $1$ and $\sqrt2$, up to the time $80$. The orbit never closes, and it comes near each point of the rectangle.
:::

The answer of this chapter is a count. A system with $n$ degrees of freedom that has $n$ independent integrals in involution moves on tori of dimension $n$. In suitable angles each motion on such a torus is a straight line with constant speed. This is the theorem of Liouville and Arnold. The areas of $n$ closed curves on the tori give the best momenta. They are the action variables, and they turn Hamilton's equations into $I' = 0$ and $\varphi' = \nu(I)$.

## Goals

After this chapter you can:

- decide if given functions make a system integrable, and find where they are dependent;
- explain why a compact regular level set of $n$ integrals is a torus;
- find a basis of a discrete subgroup of $\mathbb{R}^n$;
- say which motions on a torus are periodic, which are dense, and compute their time averages;
- compute actions as areas, and periods as derivatives of actions, by hand and on a computer;
- construct action-angle variables, and say where they do not exist;
- find the frequencies of a central field, and explain why the Kepler problem has only one.

## Prerequisites

From Chapter 8 you need the Poisson bracket (@def:cano-poisson-bracket), @prop:cano-bracket-fields and canonical coordinates (@def:cano-canonical-coordinates). From Chapter 1 you need the effective potential (@def:nwtn-effective-potential) and the period of the pendulum (@prop:nwtn-pendulum-period). From G4 you need regular level sets (@thm:sie-regular-level-set), local sections of submersions (@thm:sie-submersion-sections), complete fields (@thm:vff-compact-complete), commuting flows (@thm:vff-commuting-flows), smooth actions of [[lie-group|Lie groups]] (@def:lgp-smooth-action) and the Poincaré lemma (@thm:drc-poincare-lemma). Section 10.5 uses the Stone-Weierstrass theorem of N3 (@thm:sw-complex).
