---
title: Vector bundles
---

Stand a copy of the real line upright at each point of a circle. The lines fill a cylinder, panel (a) of @fig:vbd-opening. Now let the lines turn slowly as we go round, so that after one turn each line has turned upside down. They fill a Möbius band, panel (b). Near each point the two pictures look alike: a short arc of the circle with a line over each point, that is, a strip. The difference is global. On the cylinder the line at height $1$ runs once round without meeting the circle. On the band each curve that runs once round and meets each line once must cross the circle, as the curve in panel (b) does.

::: figure fig:vbd-opening {fig=g4-vbd-opening width=1.0}
(a) The cylinder $S^1 \times \mathbb{R}$ as a family of lines over the circle, with the section at height $1$, which has no zero. (b) The Möbius band, in which the line turns over once as we go round, with a section that crosses the zero section, the circle in the middle.
:::

A vector bundle over a manifold $M$ is such a family. It has a vector space $E_p$ for each point $p$, put together into one manifold $E$ that looks like a product $U \times \mathbb{R}^k$ over small open sets $U$. The tangent bundle of Chapter 2 is the first example, with $E_p = T_pM$. The cotangent bundle is another, and so is the family of the normal lines of a surface in $\mathbb{R}^3$. Over $\mathbb{R}P^n$ there is a bundle whose fibre over a line is the line itself.

Two local products are glued by invertible matrices, the transition functions, and these obey a rule on triple overlaps, the cocycle condition. Conversely, each family of matrices that obeys the rule glues a bundle. A bundle is trivial when it is a product $M \times \mathbb{R}^k$ globally. This happens exactly when there are $k$ sections that are a basis at each point. The tangent bundles of $S^1$, $T^2$ and $S^3$ are trivial, and the tangent bundle of $S^2$ is not. The proof in this chapter reads a number from the transition function of $TS^2$ along the equator: the matrix turns twice as we go round once.

## Goals

After this chapter you can:

- define a smooth vector bundle by local trivializations, and recognise $TM$, $T^*M$, the Möbius band and the tautological bundles as examples;
- compute transition functions, check the cocycle condition, and build a bundle from a cocycle;
- decide whether a bundle is trivial with a global frame, and prove that $TS^1$, $TT^2$ and $TS^3$ are trivial;
- form subbundles, Whitney sums, duals, tensor products, Hom bundles and pullbacks, and compute their transition functions;
- describe the normal bundle of a submanifold of $\mathbb{R}^n$, and prove the tubular neighbourhood theorem for compact submanifolds;
- build bundles over $S^2$ by clutching, and prove with the winding number of the clutching map that $TS^2$ is not trivial;
- classify the line bundles over the circle;
- check the cocycle condition and compute a clutching degree with a program.

## Prerequisites

From Chapter 1 you need smooth manifolds and the chart lemma (@def:smf-smooth-manifold, @thm:smf-chart-lemma), the stereographic charts of $S^2$ (@prop:smf-stereographic-transition), the projective spaces and the Grassmannians (@def:smf-real-projective-space, @def:smf-grassmannian). From Chapter 2 you need smooth maps and diffeomorphisms (@def:tgt-smooth-map, @def:tgt-diffeomorphism), the change of components @eq:tgt-change-components, the tangent and cotangent bundles (@def:tgt-tangent-bundle, @def:tgt-cotangent-bundle) and the inverse function theorem (@thm:tgt-inverse-function). From Chapter 3 you need embedded submanifolds and their tangent spaces (@def:sie-embedded-submanifold, @prop:sie-tangent-subspace) and regular level sets (@thm:sie-regular-level-set). From Chapter 4 you need partitions of unity (@thm:pou-partition-exists), and from Chapter 5 vector fields (@def:vff-vector-field) and the fields of $\mathbb{R}^N$ that are tangent to a submanifold (@prop:vff-restriction). From A2 you need [[dual-space|dual spaces]] and [[tensor-product|tensor products]], from G1 the Möbius band as a quotient space (@fig:spq-mobius), and from N2 the [[winding-number|winding number]] of a closed curve about a point.
