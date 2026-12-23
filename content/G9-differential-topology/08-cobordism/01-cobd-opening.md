---
title: A pair of pants
---

The circle $M$ and the two circles of $M'$ in @fig:cobd-opening are different manifolds, and no homotopy equivalence connects them. But the surface $W$ leads from one to the other. We call two closed manifolds of the same dimension *cobordant* if they are together the boundary of a compact manifold. How much does this relation forget, and what does it keep?

## What it forgets

It forgets the number of components, as the pants show. It forgets the fundamental group too. Cut a torus along a circle that does not separate it, and close the two holes with discs. The result is a sphere. If we do this slowly, the torus and the sphere are the two ends of a compact 3-manifold. To see it, take the ball with a handle, whose boundary is the torus, and take a small open ball inside it away.

It even forgets that the circle is there at all. A circle is the boundary of a disc. So a circle is cobordant to the empty manifold, which has no points. The same holds for each sphere, and for each closed manifold that is the boundary of a compact one.

## What it keeps

A single point is not the boundary of a compact 1-manifold, since each compact 1-manifold has an even number of boundary points (@prop:pou-one-manifolds). So one point and no point are not cobordant. This is the count modulo 2 of Chapter 3. With a sign at each point, the count of Chapter 4 is kept as an integer.

In dimension 2 the first example is the projective plane. It is not the boundary of a compact 3-manifold: the [[euler-characteristic-of-manifold|Euler characteristic]] of a boundary is even, as we saw after @thm:hndl-duality, and $\chi(\mathbb{R}P^2) = 1$. In dimension 4 the plane $\mathbb{C}P^2$ is no boundary either. A closed oriented manifold of dimension $4k$ has a second number, the signature of its intersection form. We shall see that this number is $0$ for each boundary.

So the relation is coarse, but it does not make all manifolds equal. The gain is that we can compute with it, since the classes in each dimension form an abelian group. The groups are finite if we forget orientations, and they are all known.

## Two ways to use it

There are two reasons to study such a coarse relation. The first one looks at invariants. A number that is additive and does not change under cobordism needs to be computed on generators of the group only. Hirzebruch proved his signature theorem in this way, and Chapter 10 needs this theorem in dimension 8.

The second reason is a translation. Homotopy classes of maps to a sphere are cobordism classes of framed submanifolds (Section 8.4). Thom read this in the other direction, and he computed cobordism groups from homotopy classes of maps to one special space (Section 8.5).

::: check chk:cobd-opening
1. Describe a compact surface whose boundary has two circles at the top and two at the bottom. Can it have two components? Can it be connected?
2. Three points and one point are cobordant. Draw a compact 1-manifold that shows it. How many components does it have?
3. Why is the Möbius band no cobordism between two circles? Between which closed 1-manifolds is it one?
:::
