---
title: Partitions of unity, Sard and the Whitney embedding theorem
---

Three open arcs cover the circle $S^1$. On each arc we can put a smooth function that is positive inside the arc and $0$ outside it, and we can arrange that the three functions add up to $1$ at every point, as in @fig:pou-opening. Such a family is a smooth partition of unity. It lets us build an object on each arc, in a chart, and add the pieces into one object on the whole circle. The same works on every smooth manifold, with charts in place of arcs.

::: figure fig:pou-opening {fig=g4-pou-opening width=1.0}
(a) The circle $S^1$ covered by three open arcs $U_1$, $U_2$ and $U_3$, drawn at three radii. (b) A smooth partition of unity $\psi_1, \psi_2, \psi_3$ subordinate to the three arcs, drawn over the angle $\theta \in [0, 2\pi]$. The three graphs are stacked, so the top curve is $\psi_1 + \psi_2 + \psi_3 = 1$. Each $\psi_k$ is $0$ outside its arc.
:::

This chapter builds bump functions and smooth partitions of unity, and uses them to glue. The second tool is measure: Sard's theorem says that the critical values of a smooth map form a set of measure zero. With the two tools we embed each compact manifold of dimension $n$ in $\mathbb{R}^{2n+1}$, as Whitney did. This answers the question of Chapter 1 whether a manifold defined by charts is a subset of some $\mathbb{R}^N$ after all. Sard's theorem also gives transversality and the degree modulo $2$ of a map, and with it Brouwer's fixed point theorem.

## Goals

After this chapter you can:

- build smooth bump functions on $\mathbb{R}^n$ and on a manifold, and explain why no analytic function can do their job;
- prove that each smooth manifold has smooth partitions of unity, and use them for cut-off functions, extensions and exhaustion functions;
- define sets of measure zero in a manifold, prove that the image of a manifold of lower dimension has measure zero, and state and use Sard's theorem;
- embed a compact $n$-manifold in $\mathbb{R}^{2n+1}$ and immerse it in $\mathbb{R}^{2n}$, and embed $\mathbb{R}P^2$ in $\mathbb{R}^4$;
- decide whether a map is transverse to a submanifold, and use the preimage of a submanifold under a transverse map;
- compute the degree modulo $2$ of a map, and prove Brouwer's fixed point theorem with it;
- compute a partition of unity on $S^1$ and the degree of a map of $S^1$ with a program.

## Prerequisites

From Chapter 1 you need smooth manifolds, manifolds with boundary and the sphere $S^n$ (@def:smf-smooth-manifold, @def:smf-manifold-with-boundary, @thm:smf-sphere). From Chapter 2 you need smooth maps, the tangent space, the differential and the bump function at a point (@def:tgt-smooth-map, @def:tgt-tangent-space, @def:tgt-differential, @lem:tgt-bump), and the inverse function theorem on manifolds (@thm:tgt-inverse-function). From Chapter 3 you need [[immersion|immersions]], [[smooth-embedding|smooth embeddings]], [[embedded-submanifold|embedded submanifolds]] and [[regular-value-smooth-map|regular values]] (@def:sie-immersion, @def:sie-smooth-embedding, @def:sie-embedded-submanifold, @def:sie-regular-value), with the regular level set theorem (@thm:sie-regular-level-set). From G1 you need the [[function-support|support]] of a function (@def:ury-support), [[partition-of-unity|partitions of unity]] (@def:ury-partition-of-unity, @thm:metz-partition), [[proper-map|proper maps]] (@def:tcpt-proper) and [[homotopy|homotopies]] (@def:fsp-homotopy). From N2 and N3 you need [[measure-zero|measure zero]] (@rem:mult-measure-zero, @def:leb-measure-zero), Taylor's formula (@thm:taylor-higher-order-rn) and the mean value inequality (@thm:mean-value-inequality).
