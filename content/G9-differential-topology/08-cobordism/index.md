---
title: Cobordism
---

Take a pair of trousers and look only at the hems. At the top there is one circle, at the bottom there are two. The cloth between them is a compact surface, and the three circles are its boundary. @fig:cobd-opening shows it as a film: the horizontal slices begin with one circle, the circle gets a waist, it crosses itself for one moment, and then there are two circles.

::: figure fig:cobd-opening {fig=g9-cobd-opening width=1.0}
(a) A pair of pants $W$, a surface whose boundary consists of the circle $M$ and the two circles of $M'$. (b) Five slices of $W$, from the top to the bottom. The third one goes through the saddle point of the height.
:::

This chapter puts two closed manifolds in one class if they are together the boundary of a compact manifold. A torus and a sphere are then the same, and a projective plane and a sphere are not. The relation forgets much, so there are few classes, and they can be added and multiplied. The same idea with frames counts the maps from a sphere to a sphere of smaller dimension: a drawing of a circle with its frame stands for a map $S^3 \to S^2$. How many maps are there, and which numbers show that a manifold does not bound?

If you read on your own, take Sections 8.1, 8.2, 8.3 and 8.6 first. Chapter 9 builds on cobordisms and their handles, and Chapter 10 needs the signature and @eq:cobd-l-genus. Sections 8.4, 8.5 and 8.7 can wait for a second reading. No later chapter of this volume needs them, and you can take on trust what Section 8.6 quotes from Section 8.5.

## Goals

After this chapter you can:

- decide whether a closed manifold of dimension at most $2$ bounds, and compute with classes in $\mathfrak{N}_n$ and $\Omega_n$;
- turn a cobordism into a chain of surgeries, and make a manifold of dimension at least $4$ simply connected by surgeries;
- go from a map $M \to S^k$ to a framed submanifold and back;
- find the class of a map $S^3 \to S^2$ from a linking number, and the class of a map $S^{n+1} \to S^n$ from the turns of a frame;
- explain how a map to a Thom space describes a closed manifold up to cobordism;
- compute the signature of a manifold and of an integral form, and use it to show that a manifold does not bound;
- find the dimension of $\mathfrak{N}_n$ and the rank of $\Omega_n$ from generating functions.

## Prerequisites

From Chapter 2 you need the transversality theorems (@thm:trnv-extension, @thm:trnv-parametric), preimages with boundary (@thm:trnv-preimage-boundary) and embedded discs (@prop:trnv-discs). From Chapter 4 you need the degree, the theorem of Poincaré and Hopf (@thm:oint-poincare-hopf) and the linking number (@def:oint-linking-number). From Chapter 5 you need tubes (@thm:tubn-tubular) and gluing (@prop:tubn-gluing). From Chapter 7 you need surgery and its trace (@def:hndl-surgery, @prop:hndl-trace) and duality for a manifold with boundary (@thm:hndl-duality).

From G4 you need Stokes's theorem (@thm:stk-stokes) and the [[boundary-orientation|boundary orientation]]. From G5 you need the [[fundamental-group|fundamental group]] with the theorem of van Kampen (@thm:svk-van-kampen), the [[cup-product|cup product]], the [[fundamental-class|fundamental class]] and the Hopf invariant (@def:cup-hopf-invariant). From linear algebra you need the signature of a symmetric form (@def:form-signature).
