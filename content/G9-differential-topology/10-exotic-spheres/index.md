---
title: Exotic spheres
---

You have two smooth manifolds, and somebody gives you a homeomorphism between them. Must there also be a diffeomorphism? For curves and surfaces the answer is yes. For the sphere of dimension $7$ it is no. How can you prove that something as flexible as a diffeomorphism does not exist, when all the tools of topology say that the two manifolds are the same? @fig:exot-opening shows the first difficulty.

::: figure fig:exot-opening {fig=g9-exot-opening width=1.0}
One topological sphere with two grids of coordinates. (a) The usual coordinates. (b) Coordinates that turn when they cross the equator, and the turn has a corner there. On the 2-sphere a homeomorphism repairs this. On $S^7$ there are atlases that no homeomorphism repairs.
:::

The proof uses almost everything in this book: bundles, a Morse function with two critical points, manifolds glued along a boundary, the signature, and the h-cobordism theorem. One fact comes from outside, the signature theorem in dimension $8$. It says that a certain combination of integers is divisible by $7$. For Milnor's manifolds it would not be.

After the proof we ask how many exotic spheres there are. The homotopy spheres of one dimension form a group, and for dimension $7$ it has $28$ elements.

If you study without a class, take @sec:exot-opening to @sec:exot-invariant first: they contain a complete proof that exotic spheres exist, up to the box of facts on Pontryagin classes. You can skip the proof of @prop:exot-p1-bundle at first. @sec:exot-plumbing is a second proof with another manifold. @sec:exot-group needs Chapter 9 and can wait, and so can its proof of @lem:exot-sum-cobordism. @sec:exot-table is a report without proofs, and you can read it at any time.

## Goals

After this chapter you can:

- glue Milnor's bundles over $S^4$ with quaternions and compute their homology;
- show with one explicit function that such a manifold is homeomorphic to $S^7$;
- explain how the signature theorem excludes a diffeomorphism to $S^7$, and compute the number modulo $7$;
- plumb disc bundles along a tree, and read the homology of the boundary from a matrix;
- add homotopy spheres, and prove that they form a group;
- describe a homotopy sphere by a diffeomorphism of a sphere of one dimension less;
- read the table of the orders of these groups, and compute the part that comes from Bernoulli numbers;
- say what is known and what is open about smooth structures on spheres.

## Prerequisites

From Chapter 9 you need homotopy spheres and h-cobordisms (@def:hcob-homotopy-sphere, @prop:hcob-homology-form, @thm:hcob-poincare, @cor:hcob-diffeomorphic). From Chapter 8 you need the signature theorem as it is stated there (@eq:cobd-l-genus). From Chapter 7 you need handles (@lem:hndl-side), the dual decomposition (@prop:hndl-dual), the intersection form of a manifold with boundary (@def:hndl-form-boundary, @prop:hndl-radical) and the matrix $E_8$ (@ex:hndl-e8). From Chapter 6 you need the theorem of Reeb (@thm:mrse-reeb). From Chapter 5 you need gluing and the disc theorem (@prop:tubn-gluing, @thm:tubn-disc) and connected sums (@thm:tubn-connected-sum). From Chapter 4 you need Euler numbers (@def:oint-euler-number). From G5 you need cohomology with products and duality (@thm:cup-kunneth, @thm:pdual-duality) and the sequence of Mayer and Vietoris (@thm:exc-mayer-vietoris). From G4 you need vector bundles from gluing maps (@thm:vbd-cocycle).
