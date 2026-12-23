---
title: Ramification groups
---

The fields $\mathbb{Q}_2(\zeta_8)$ and $\mathbb{Q}_2(\sqrt5, \sqrt3)$ have the same Galois group over $\mathbb{Q}_2$. The splitting fields of $x^3 - 2$ and $x^3 - 3$ over $\mathbb{Q}_3$ have the same group and the same ramification index. Yet these fields are different, and an arithmetic invariant should see it. The idea is to measure how far each automorphism moves the elements of the field. This gives a chain of subgroups with numbers, as in @fig:lrmg-chain.

::: figure fig:lrmg-chain {fig=t5-lrmg-chain width=0.95}
The chain of the ramification groups, with the quotients and the fields. $G/G_0$ is the group of the residue extension. $G_0/G_1$ is isomorphic to a subgroup of $\ell^\times$, and each later quotient to a subgroup of $\ell$. The field $L^{G_0} = L_0$ is the largest unramified extension of $K$ in $L$, and $L^{G_1}$ is the largest tame one.
:::

Chapter 6 split an extension into an unramified and a totally ramified step. It described the tame extensions completely. This chapter looks into the wild part, where the residue characteristic $p$ divides the ramification index. We find the structure of the chain, and with it a strong restriction on the Galois groups over a local field: they are solvable. Then we ask how the chain behaves in a tower of fields. A change of the numbers, found by Herbrand, makes it work for quotient groups.

At the end the chain answers a question on norms. For a cyclic extension $L/K$ of prime degree $r$ the norms form a subgroup of index $r$ in $K^\times$. The break of the chain says at which level of the units a norm can fail to exist. This is the first step of class field theory, and T6 starts from it.

## Goals

After this chapter you can:

- compute the ramification groups and their breaks for a Galois extension of a local field;
- describe the quotients of the chain, and use them to exclude Galois groups;
- compute the Herbrand function, and change between the lower and the upper numbering;
- find the breaks of a subfield or of a composite without new computations;
- find the norm group of a cyclic extension of prime degree;
- read the breaks from the Newton polygon of an Eisenstein polynomial.

## Prerequisites

From Chapter 3 you need Newton's method for roots (@prop:lhen-newton), and from Chapter 4 the filtration of the units (@prop:lcdv-filtration) and the square classes of $\mathbb{Q}_2$ (@ex:lcdv-square-classes-two). From Chapter 5 you need the formula $n = ef$ with its basis (@thm:lext-ef) and the Newton polygon (@thm:lext-newton-polygon). From Chapter 6 you need the unramified part of an extension (@cor:lunr-inertia-field), Eisenstein polynomials (@thm:lunr-eisenstein) and the fields of roots of unity (@thm:lunr-cyclotomic). From A5 you need Galois theory. @cor:lrmg-infinite also uses infinite Galois groups.

In this chapter $K$ is a complete field with a discrete valuation, and $k$ is its residue field. For a finite extension $L/K$ the residue field of $L$ is $\ell$. The valuation $v_L$ is normalized: $v_L(\Pi) = 1$ for a uniformizer $\Pi$ of $L$.
