---
title: Thick curves
---

@fig:tubn-opening shows two strips. The first one has two edges, and the second one has a single edge. This section shows that a thin strip round a closed curve has no third form.

## Two strips and no more

Let $C$ be a closed curve in a surface $M$ without boundary, that is, a compact connected submanifold of dimension $1$ without boundary. By @lem:trnv-compact-tube a neighbourhood of $C$ looks like the set $D_c\nu_C$ of the short normal vectors, for a small $c > 0$. The [[normal-bundle|normal bundle]] $\nu_C$ is a line bundle over a circle. By @thm:vbd-line-bundles-circle there are two such bundles up to isomorphism, the cylinder and the Möbius band. The length $|v|$ of a normal vector does not change when $v$ becomes $-v$, so the vectors with $|v| \leq c/2$ form a closed annulus or a closed Möbius band, with $C$ in the middle.

So the strip needs one bit of information, and the normal bundle has it. Three facts of the earlier chapters say how to find this bit.

- In an orientable surface each closed curve is two-sided, and its strip is an annulus (@prop:mint-one-sided).
- The strip of $C$ is a Möbius band exactly if $C \cdot C = 1$ modulo $2$ (@prop:mint-one-sided).
- If $C$ is a level set of a function near $C$, with derivative not $0$ along $C$, then the gradient is a normal field without zeros. So the strip is an annulus.

::: example ex:tubn-klein-curves (Four curves on the Klein bottle)
Let $K$ be the quotient of $\mathbb{R}^2$ by the maps $(x, y) \mapsto (x, y + 1)$ and $(x, y) \mapsto (x + 1, -y)$. Follow the normal vector $\partial/\partial y$ along the image of the line $y = 0$, from $x = 0$ to $x = 1$. The second map identifies $(0, 0)$ with $(1, 0)$ and turns $\partial/\partial y$ into $-\partial/\partial y$. So this curve has a Möbius band as its strip. The same holds for $y = \tfrac12$, since $-\tfrac12$ and $\tfrac12$ are identified by the first map.

The line $y = \tfrac14$ needs the length $2$ in the $x$-direction to close up, since it goes to $y = -\tfrac14$ after the length $1$. After the length $2$ the normal vector is back, so the strip is an annulus. The line $x = 0$ closes up after the length $1$ in the $y$-direction, where $\partial/\partial x$ comes back to itself. Its strip is an annulus too.
:::

## Questions for this chapter

In higher dimensions there are more normal bundles, and the questions are the same.

1. Does each submanifold have a neighbourhood that is a copy of its normal bundle? @sec:tubn-tubes says yes, also for a submanifold that is not compact.
2. Are two such neighbourhoods the same up to a motion of the whole manifold? This is a question about motions, and @sec:tubn-isotopy and @sec:tubn-uniqueness answer it.
3. Can we cut manifolds along the boundaries of tubes and glue the pieces in another way? We can, and the result is well defined (@sec:tubn-gluing, @sec:tubn-discs, @sec:tubn-corners).
4. What does a family of disjoint submanifolds look like? @sec:tubn-ehresmann treats the fibres of a map.
5. How thick can the tube be? @sec:tubn-computing finds a number for a given curve or surface.

A drawing in a surface hides one thing. The two ends of a closed strip can be joined in two ways, since $\mathrm{GL}_1(\mathbb{R})$ has two components and a circle has one direction to go round. Over a sphere $S^2$ with normal vectors in a plane there are infinitely many oriented bundles, one for each Euler number (@ex:oint-clutching). The curve in a surface shows the first two members of a long list.

::: check chk:tubn-opening
1. Which curves on the torus have a Möbius band as their strip?
2. The projective plane contains the image $C$ of the equator of $S^2$. Which strip does $C$ have, and what is the rest of the projective plane?
3. Cut the strip of $C$ along $C$. How many pieces do you get in each of the two cases?
:::
