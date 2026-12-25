---
title: Two spheres that look the same
---

A closed manifold with a Morse function that has exactly two critical points is homeomorphic to a sphere (@thm:mrse-reeb). The proof glues two discs along their boundary. The gluing map is a diffeomorphism $\varphi$ of $S^{n-1}$. A homeomorphism from the result to $S^n$ sends each ray of the second disc to a ray, as in @eq:hcob-cone. In general this map is not smooth at the centre of the disc.

So the proof leaves a question open. Perhaps another map is smooth, and perhaps no map is. In 1956 Milnor found manifolds of dimension $7$ with such a function that are not diffeomorphic to $S^7$ [@milnor1956].

::: definition def:exot-exotic-sphere (Exotic sphere) {lean="none: Mathlib has no example of two smooth structures on one manifold that are proved to be different"}
An **exotic sphere** of dimension $n$ is a smooth manifold that is homeomorphic to $S^n$ and not diffeomorphic to $S^n$ with its usual smooth structure.
:::

## What is different?

@fig:exot-opening shows the situation as well as a picture of a low dimension can. We take one topological sphere with two grids. Each grid is good by itself, but a function that is smooth for one of them is not smooth for the other. An exotic sphere is a topological sphere with such a second atlas. The charts fit to each other smoothly. But they do not fit to the charts of the usual sphere, and no homeomorphism of the sphere to itself repairs this.

The picture can show only the first half. In the dimensions $1$, $2$ and $3$ each manifold that is homeomorphic to $S^n$ is also diffeomorphic to it. For $n = 1$ this follows from @prop:pou-one-manifolds and for $n = 2$ from @thm:hndl-surfaces. For $n = 3$ Moise proved that two homeomorphic 3-manifolds are also isomorphic as piecewise linear manifolds [@moise1977]. Theorems of Munkres and of Whitehead then give the diffeomorphism. So the first examples lie in dimensions where we cannot draw them.

The words need some care. If $\psi \colon \mathbb{R} \to \mathbb{R}$ is $\psi(x) = x^3$, then $\{\psi\}$ is an atlas of $\mathbb{R}$ that does not fit to the usual one. But $\psi$ is a diffeomorphism from this new line to the usual line. So the two atlases are different, and the two manifolds are diffeomorphic. For an exotic sphere we ask for more: no diffeomorphism at all may exist.

## How can we prove it?

To show that two manifolds are diffeomorphic, we write down one map. To show that they are not, we must exclude all maps at once. For this we need a number that depends only on the smooth manifold and that takes two different values.

The homology groups cannot help. They are the same for homeomorphic spaces, and so are the fundamental group and the cup product. The number must see derivatives. It comes from three steps.

1. Our manifold $M$ of dimension $7$ is the boundary of a compact manifold $W$ of dimension $8$, which we know well.
2. Suppose that $M$ is diffeomorphic to $S^7$. Then we can close $W$ with a disc $D^8$ and get a closed *smooth* manifold $N$. If $M$ is only homeomorphic to $S^7$, we get a topological manifold only.
3. A closed smooth manifold of dimension $8$ satisfies an equation between integers, the signature theorem @eq:cobd-l-genus. If $N$ does not satisfy it, then $M$ is not diffeomorphic to $S^7$.

So we look for an 8-manifold that could exist only as a topological manifold. @sec:exot-bundles and @sec:exot-reeb build candidates for $M$ and show that they are topological spheres. @sec:exot-invariant makes steps 2 and 3 precise, and it finds a number modulo $7$. A second construction in @sec:exot-plumbing starts from the matrix $E_8$. After this we look at all exotic spheres of one dimension. Together with the standard sphere they form a group (@sec:exot-group), and in many dimensions its order is known (@sec:exot-table).

::: check chk:exot-opening
1. Let $M$ be homeomorphic to $S^7$ by a map $g$. Show that $S^7$ has an atlas for which $g$ is a diffeomorphism. Why does this atlas consist of charts that are smooth functions of each other?
2. Which of the numbers $\chi(M)$, $\sigma(M)$ and the rank of $H_3(M)$ can distinguish an exotic sphere from $S^n$?
3. In step 2, why is $W \cup D^8$ still a topological manifold if $\partial W$ is only homeomorphic to $S^7$?
:::
