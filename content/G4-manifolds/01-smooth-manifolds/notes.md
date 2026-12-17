---
title: Notes
---

## History

Riemann's lecture of 1854, published in 1868, gave the word manifold its meaning in geometry [@riemann1868]. He builds an $n$-fold extended manifold step by step from manifolds of fewer dimensions, and he reduces a position to $n$ numbers. He has no topology and no conditions on the changes of coordinates (@exr:smf-riemann). Poincaré's Analysis situs of 1895 describes manifolds in a Euclidean space in two ways: by equations and inequalities, and by pieces given by parameters that fit together where they overlap [@poincare1895]. The second way is close to an atlas, but the pieces live in a surrounding space.

Two questions had to be settled before charts could carry dimension. Brouwer proved in 1911 that an open set of $\mathbb{R}^n$ and one of $\mathbb{R}^m$ are not homeomorphic when $m \ne n$ [@brouwer1911b], so the dimension of a manifold is well defined. Weyl's book of 1913 on Riemann surfaces gave the first definition of a manifold by neighbourhoods mapped one to one onto discs, with no surrounding space [@weyl1913]. Whitney's paper of 1936 gave the definition of this chapter for each class $C^r$ and each dimension, with the separation condition $(\gamma)$, and proved that each such manifold is a submanifold of a Euclidean space [@whitney1936] (@exr:smf-whitney). The Grassmannian appears in his footnotes as an example.

## Where it goes

Chapter 2 defines smooth maps between manifolds and the tangent space at a point. It shows that the line with the chart $t \mapsto t^3$ is diffeomorphic to $\mathbb{R}$, and it proves the invariance of the boundary with the inverse function theorem. Chapter 3 finds manifolds as level sets of smooth maps, and obtains $S^n$ and the orthogonal group $O(n)$ in this way. Chapter 4 proves Whitney's embedding theorem for compact manifolds, and Sard's theorem. Chapter 9 decides which of the manifolds of this chapter are orientable, from the signs of the Jacobian determinants of the transition maps, and proves Stokes's theorem on manifolds with boundary. Chapter 12 makes $SO(3)$ a Lie group. G5 proves the invariance of dimension and of the boundary for topological manifolds.

## Other books

[@lee2013, Chapter 1] is the closest source for this chapter. It has the smooth manifold chart lemma, the Grassmannians and manifolds with boundary. [@tu2011, Chapter 2] is slower, with many computations in charts and with the real projective space as a quotient.

Mathlib builds manifolds in two layers [@mathlib2026]. A `ChartedSpace H M` is a space $M$ with an atlas `atlas H M` of charts into a model space $H$, and `chartAt H p` is a chosen chart at $p$, with `mem_chart_source` and `chart_mem_atlas`. A `ModelWithCorners` embeds $H$ into a vector space, and `IsManifold I n M` says that the transition maps are of class $C^n$, through the groupoid `contDiffGroupoid`. The maximal atlas is `StructureGroupoid.maximalAtlas`, and `ChartedSpaceCore.toChartedSpace` plays the part of the chart lemma. The sphere has the instance `EuclideanSpace.instIsManifoldSphere`, with the stereographic charts `stereographic'`. Products have `prodChartedSpace` and `IsManifold.prod`. Boundaries use `EuclideanHalfSpace`, `modelWithCornersEuclideanHalfSpace`, `ModelWithCorners.boundary` and `ModelWithCorners.IsInteriorPoint`. Mathlib allows corners from the start, so the square of the pitfall in @sec:smf-boundary is a manifold with corners there. Projective spaces are `Projectivization` and Grassmannians are `Module.Grassmannian`, as types of subspaces.
