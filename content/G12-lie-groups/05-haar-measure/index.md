---
title: Haar measure
---

A computer program must turn a ball in a random way, so that no position is preferred. You could choose the axis at random on the sphere, and then an angle between $0^\circ$ and $180^\circ$ at random. This looks fair, but it is not. Small turns come up far too often. For a fair choice the angle has the density $(1 - \cos\theta)/\pi$ on $[0, \pi]$, and its mean is about $126.48^\circ$ (@fig:lhaa-opening).

::: figure fig:lhaa-opening {fig=g12-lhaa-opening width=1.0}
The density of the angle $\theta$ of a random rotation, for two laws. The dashed line is the law with a uniform angle, with the mean $90^\circ$. The solid curve $(1 - \cos\theta)/\pi$ is the only law that prefers no rotation, and its mean is $126.48^\circ$.
:::

The fair choice is a measure on the group $SO(3)$ that does not change if we multiply by a fixed rotation. Each Lie group has such a measure, and it is unique up to a factor. With it we can take averages over a compact group. This is the tool for the next chapters: an average turns any scalar product into one that the group preserves, and any function into one that is constant on orbits.

Section 5.1 studies the random rotation. Section 5.2 constructs the invariant measure from a differential form and proves that it is unique. Multiplication from the left and from the right can give two different measures, and Section 5.3 compares them by the modular function. Section 5.4 has formulas in coordinates. Section 5.5 carries the measure to the quotient $G/H$. Section 5.6 takes averages over a compact group, and it finds the Lie algebras of the compact groups. Section 5.7 makes random orthogonal matrices from normal numbers, and Section 5.8 computes.

## Goals

After this chapter you can:

- write down the left and the right Haar measure of a Lie group in coordinates;
- compute the modular function, and decide if a group is unimodular;
- decide if a quotient $G/H$ has an invariant measure, and integrate over $G$ in two steps;
- make a scalar product invariant under a compact group, and split a representation;
- decide if a Lie algebra belongs to a compact group;
- generate a random orthogonal matrix with the invariant law, and test the program.

## Prerequisites

From Chapter 1: the adjoint representation. From Chapter 2: the derivative of the exponential map. From Chapter 3: closed subgroups and the manifold $G/H$. From N6: Fubini's theorem, change of variables, and the theorem of Riesz in Chapter 12. From G4: differential forms and their integrals. From A9: the Killing form.
