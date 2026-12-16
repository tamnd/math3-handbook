---
title: The Urysohn lemma and the Tietze extension theorem
---

On a metric space a formula gives a continuous function that is $0$ on one closed set and $1$ on another. A normal space has no distance, but it still has such functions. @fig:ury-opening shows one, built on a grid of pixels by the method of this chapter: the shade goes from white on the disc $A$ to the darkest tint round the set $B$.

::: figure fig:ury-opening {fig=g1-ury-opening width=0.95}
A function $f$ with $f = 0$ on a disc $A$ and $f = 1$ on a set $B$ made of a small disc and a ring, from the program of @alg:ury-dyadic at depth $3$. Each pixel has the shade of its value $k/8$, from white for $0$ to the darkest tint for $1$. The set $B$ is grey. Two neighbouring pixels differ by at most $1/8$.
:::

The Urysohn lemma says that in a normal space two disjoint closed sets have such a function. It turns the separation of sets by open sets into separation by functions, and so it brings real analysis into general topology. Three results follow from it in this chapter. The Tietze theorem extends continuous real functions from a closed set to the whole space. Partitions of unity cut a function into pieces that live on the sets of a finite open cover, and they put each compact manifold into some $\mathbb{R}^N$. The completely regular spaces, where points and closed sets have separating functions, are exactly the subspaces of the cubes $[0, 1]^J$.

## Goals

After this chapter you can:

- build a continuous function from a nested family of open sets indexed by the dyadic rationals;
- prove the Urysohn lemma and its converse;
- extend bounded and unbounded continuous functions from closed sets of a normal space;
- build a partition of unity for a finite open cover of a normal space, and use it to embed a compact manifold in $\mathbb{R}^N$;
- place a space in the order metrizable, normal, completely regular, regular, Hausdorff, with an example at each step.

## Prerequisites

From N3 you need the function $d(x, A)/(d(x, A) + d(x, B))$ of a metric space and the proof of the Tietze theorem for metric spaces (@prop:mcont-urysohn, @exr:mcont-tietze). From F3 you need the cardinal $\mathfrak{c}$ for one exercise (@prop:crd-continuum). From Chapters 1 to 6 you need closures, continuity at a point, the subbasis test, the pasting lemma, embeddings, products, compact Hausdorff spaces and normal spaces (@def:tsp-closure, @def:tmap-continuous-at, @prop:tmap-subbasis-test, @thm:tmap-pasting, @def:tmap-embedding, @def:spq-product, @thm:tcpt-homeomorphism, @def:sax-normal, @prop:sax-regular-nbhd).
