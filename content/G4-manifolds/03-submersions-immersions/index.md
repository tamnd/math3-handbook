---
title: Submersions, immersions and embeddings
---

A smooth map can fail to be a diffeomorphism in many ways. The curve of @fig:sie-opening (a) has a velocity that never vanishes, but it runs through one point twice. The line of panel (b) winds around a torus and never closes, so it comes back near each of its points again and again. The circles of panel (c) are the fibres of a map from the sphere $S^3$ to the sphere $S^2$, and each two of them are linked. All three maps have differentials of the largest possible rank, and still they behave in different ways.

::: figure fig:sie-opening {fig=g4-sie-opening width=1.0}
(a) The figure eight $\beta(t) = (\sin 2t, \sin t)$ for $-\pi < t < \pi$. Both ends of the interval run into the point $\beta(0)$. (b) The line $t \mapsto (t, \sqrt{2}\,t)$ on the torus, drawn in the unit square with opposite sides glued, for $0 \le t \le 10$. (c) Six fibres of the Hopf map $S^3 \to S^2$ after a stereographic projection of $S^3$ to $\mathbb{R}^3$, with the unit circle and the vertical axis, which are two more fibres.
:::

This chapter sorts smooth maps by the rank of their differentials. An immersion has an injective differential at each point, and a submersion has a surjective one. The rank theorem says that a map of constant rank looks like a linear projection in suitable charts. From it come the two ways to find submanifolds: as images of embeddings, and as level sets of regular values. The second way shows that the spheres, the orthogonal groups and the special linear groups are manifolds, with no charts written down. The chapter ends with the immersed submanifolds, such as the line of panel (b), and their place among the smooth maps.

## Goals

After this chapter you can:

- compute the rank of a smooth map in charts, and find its critical points;
- state the rank theorem, and write the local forms of immersions and submersions;
- decide whether an injective immersion is an embedding, with properness or compactness;
- show that a subset is an embedded submanifold, by slice charts, by graphs or by regular level sets;
- compute the dimension and the tangent spaces of $O(n)$, $SO(3)$, $SL(n, \mathbb{R})$ and $O(2, 1)$;
- use local sections of submersions, and show that the Hopf map is a submersion with circles as fibres;
- tell embedded and immersed submanifolds apart, and know when a map into a submanifold is smooth;
- compute the rank of a differential with singular values, and the fibres of the Hopf map, with a program.

## Prerequisites

From Chapter 2 you need smooth maps and differentials (@def:tgt-smooth-map, @def:tgt-differential), the chain rule (@thm:tgt-chain-rule), the matrix of a differential in charts (@prop:tgt-jacobian) and the inverse function theorem for manifolds (@thm:tgt-inverse-function). From Chapter 1 you need the spheres, the torus and $SO(3)$ as manifolds (@thm:smf-sphere, @ex:smf-torus, @thm:smf-so3). From N2 you need the inverse function theorem (@thm:inverse-function), the [[regular-value|regular values]] of maps between open sets (@def:regular-value) and the tangent space of a level set (@prop:tangent-space-kernel). From G1 you need [[top-embedding|embeddings]] (@def:tmap-embedding) and [[proper-map|proper maps]] (@def:tcpt-proper). From A1 you need the [[rank-of-map|rank]] of a linear map (@def:rank-of-map).
