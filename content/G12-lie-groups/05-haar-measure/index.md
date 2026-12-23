---
title: Haar measure
---

A computer program must turn a ball in a random way, so that no position is preferred. You could choose the axis at random on the sphere, and then an angle between $0^\circ$ and $180^\circ$ at random. This looks fair, but it is not. Small turns come up far too often. For a fair choice the angle has the density $(1 - \cos\theta)/\pi$ on $[0, \pi]$, and its mean is about $126.48^\circ$ (@fig:lhaa-opening).

::: figure fig:lhaa-opening {fig=g12-lhaa-opening width=1.0}
The density of the angle $\theta$ of a random rotation, for two laws. The dashed line is the law with a uniform angle, with the mean $90^\circ$. The solid curve $(1 - \cos\theta)/\pi$ belongs to the only law that prefers no rotation, and its mean is $126.48^\circ$.
:::

The fair choice is a measure on the group $SO(3)$ that does not change if we multiply by a fixed rotation. Each Lie group has such a measure, and it is unique up to a factor. With it we can take averages over a compact group. An average turns any scalar product into one that the group preserves. This is the tool for the next chapters.

Sections 5.1 and 5.2 construct the invariant measure and prove that it is unique. Section 5.3 compares multiplication from the left and from the right, Section 5.4 has formulas in coordinates, and Section 5.5 carries the measure to $G/H$. Section 5.6 takes averages over a compact group. Sections 5.7 and 5.8 make random orthogonal matrices.

## Goals

After this chapter you can:

- write down the left and the right Haar measure of a Lie group in coordinates;
- compute the modular function, and decide if a group is unimodular;
- decide if $G/H$ has an invariant measure, and integrate over $G$ in two steps;
- make a scalar product invariant under a compact group;
- decide if a Lie algebra belongs to a compact group;
- generate a random orthogonal matrix, and test the program.

## Prerequisites

From Chapter 1: the adjoint representation. From Chapter 2: the derivative of the exponential map. From Chapter 3: closed subgroups and the manifold $G/H$. From N6: Fubini's theorem, change of variables, and the theorem of Riesz in Chapter 12. From G4: differential forms and their integrals. From A9: the Killing form.
