---
title: Generating functions and the Arnold conjecture for the torus
---

A Hamiltonian flow can mix a torus so strongly that no point seems to stay where it was. This chapter proves that some points always return at the time $1$. On $T^{2n}$ there are at least $2n + 1$ of them, however long and complicated the motion is. This is the theorem of Conley and Zehnder, the first case of a conjecture of Arnold.

@fig:genf-mixing shows such a motion of $T^2$. It is a product of four shears, and each of them is a Hamiltonian flow. A grid becomes a pattern of long folds. The program of this chapter finds $14$ points that the motion brings back.

::: figure fig:genf-mixing {fig=g16-genf-mixing width=0.95}
A motion of $T^2$ by four shears with the amplitude $.4$. (a) A grid on the square $[0, 1]^2$, whose opposite sides are glued. (b) The image of the grid after the four shears, drawn on the torus. The dots are the $14$ fixed points that the program finds.
:::

Three questions guide us. Why must a large motion have fixed points, when no estimate of its size is left? How many points must return, and is this number the best possible one? And which part of the proof is special to the torus?

The method is old. We cut the motion into small steps. Each small step comes from a function of $2n$ variables, its generating function. The sum of these functions along a broken path is a function on a space of finite dimension, and its critical points are the fixed points that we look for. Topology then gives a lower bound for the number of critical points.

## The way through the chapter

@sec:genf-opening explains why the usual theorems on fixed points say nothing about such motions. @sec:genf-arnold states the conjecture of Arnold in its strong and weak forms, with the state of each form. @sec:genf-generating turns a Hamiltonian flow on $T^{2n}$ into one function, the discrete action. It is a quadratic form plus a bounded function.

@sec:genf-conley-zehnder proves the bound $2n + 1$ with the product of cohomology classes. @sec:genf-morse treats the case where all fixed points are nondegenerate, and there the bound is $4^n$. @sec:genf-examples shows that both bounds are sharp on $T^2$. @sec:genf-zero-section applies the same method to the zero section of $T^*T^n$.

The last two sections state results without proofs. @sec:genf-next says what changes on other manifolds, where Floer homology takes the place of our function. @sec:genf-link-dynamics compares the torus with a ring and a disc.

If you want only the main theorem, read @sec:genf-generating and @sec:genf-conley-zehnder.

## Goals

After this chapter you can:

- state the forms of the conjecture of Arnold, and say what is known about each of them;
- compute the generating function of a small symplectic map, and decide if it is periodic;
- write the fixed points of a Hamiltonian map of $T^{2n}$ as the critical points of a discrete action;
- prove that a generating function quadratic at infinity on $T^m \times \mathbb{R}^k$ has at least $m + 1$ critical points, and at least $2^m$ if all of them are nondegenerate;
- find fixed points and their indices with a program;
- give maps of $T^2$ with exactly three and with exactly four fixed points;
- prove that the zero section of $T^*T^n$ meets each of its Hamiltonian images.

## Prerequisites

From Chapter 3 we use the group of Hamiltonian maps (@thm:hflw-ham-group), the rules for products of flows (@prop:hflw-group-rules), the flux (@def:hflw-flux) and the bound for short periods (@exr:hflw-small-period). From Chapter 4 we use exact Lagrangian submanifolds (@def:lagr-exact) for a comparison in @sec:genf-zero-section.

From other volumes we use the contraction theorem (@thm:cmap-banach), the inverse function theorem (@thm:inverse-function), the Poincaré lemma (@thm:drc-poincare-lemma) and the existence of flows under linear growth (@prop:exu-linear-growth). The topology is singular cohomology with its exact sequences and excision (@thm:coh-cohomology-axioms), the relative cup product (@eq:cup-relative) and the ring of the torus (@prop:cup-tn).

The signs are those of the volume. On $T^{2n} = \mathbb{R}^{2n}/\mathbb{Z}^{2n}$ we write $z = (x, y)$, where $x$ has the role of $q$ and $y$ the role of $p$. So $\omega_0 = \sum_j dx_j \wedge dy_j$, and Hamilton's equations are $x' = \partial H/\partial y$ and $y' = -\partial H/\partial x$. A prime on a point, as in $(x', y')$, denotes the image of the point $(x, y)$. The action of a path is the integral of $\langle y, dx \rangle - H\,dt$. The norm of a matrix is its operator norm.
