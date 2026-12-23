---
title: The Weyl integration and character formulas
---

Take a unitary matrix with two rows at random, and mark its trace as a point in the plane. Do this $500$ times, and then do the same with matrices that have three rows. @fig:wint-opening shows the two clouds. The trace is a sum of $n$ eigenvalues of absolute value $1$, so the first cloud lies in the disk of radius $2$ and the second one in the disk of radius $3$. Most of the points stay near the center.

::: figure fig:wint-opening {fig=g12-wint-opening width=1.0}
The traces of $500$ random matrices of $U(2)$, on the left, and of $U(3)$, on the right. The large circles have the radii $2$ and $3$, and the small one has the radius $1$. The mean of $|\operatorname{tr} g|^2$ is $1$ for both groups.
:::

How large is the trace on average? The mean of $|\operatorname{tr} g|^2$ is $1$ for both clouds. The mean of $|\operatorname{tr} g|^{10}$ is $42$ for $U(2)$ and $103$ for $U(3)$. Why are these averages whole numbers, and what do they count?

They count pieces of representations. To find them we need all irreducible representations of $U(n)$ and their characters. This chapter gives them for each compact connected group. It uses one tool, and this tool is an integral. By Chapter 8 the conjugates of a maximal torus $T$ fill the group $G$. Section 9.2 turns this into a formula: the integral of a class function over $G$ is an integral over $T$ with a weight function. For $U(n)$ this function says how the eigenvalues of a random matrix keep away from each other.

With the integral we find the characters. Section 9.4 proves Weyl's formula: each irreducible character is a quotient of two alternating sums over the Weyl group. Section 9.5 lists the irreducible representations by their highest weights, and Section 9.6 finds their dimensions. For $U(n)$ the characters are Schur polynomials, and we can read a representation row by row from a triangle of whole numbers. Section 9.8 finds the eigenvalues of the Laplace operator of $G$ and builds the representations as spaces of functions on $G$. In Section 9.9 a computer splits tensor products.

A9 has the formulas for characters and dimensions with a proof from algebra. Here they come from the group. The two proofs use different facts, and Section 9.6 compares them.

## Goals

After this chapter you can:

- write the integral of a class function as an integral over a maximal torus;
- find the density of the eigenvalues of a random matrix in a classical group;
- list the irreducible representations of a compact connected group by their highest weights;
- compute characters, dimensions and weights with multiplicities;
- restrict a representation of $U(n)$ to $U(n-1)$ and count with patterns;
- find the eigenvalues of the Casimir operator;
- split a tensor product into irreducible representations by hand and with a computer.

## Prerequisites

Chapters 5 to 8: the Haar measure, the representations of $SU(2)$, the Peter-Weyl theorem and maximal tori. From A9 Chapters 7, 8 and 12: root systems, Weyl groups and the denominator identity.
