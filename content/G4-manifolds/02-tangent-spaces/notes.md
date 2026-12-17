---
title: Notes
---

## History

Whitney's paper of 1936 defined a differentiable manifold by charts, and with it the smooth maps between manifolds and their rank [@whitney1936]. Tangent vectors there are still vectors of a surrounding $\mathbb{R}^N$, as in G3. Chevalley's book of 1946 on Lie groups replaced them with derivations: a tangent vector at $p$ is a linear map on the functions near $p$ that obeys the Leibniz rule [@chevalley1946]. This definition needs no surrounding space and no choice of chart, and it is the one of @sec:tgt-derivations. Chevalley worked with analytic functions; the smooth case needs the bump functions of @lem:tgt-bump and the lemma of Hadamard, which make derivations local.

The question of @ex:tgt-height and @prop:tgt-cube-root, whether one set can carry smooth structures that are not diffeomorphic, has a surprising answer in higher dimensions. Milnor found in 1956 smooth manifolds that are homeomorphic to $S^7$ but not diffeomorphic to it [@milnor1956] (@exr:tgt-milnor). Kervaire built in 1960 a closed $10$-manifold with no smooth structure at all [@kervaire1960] (@exr:tgt-kervaire). So the smooth structure of @def:smf-smooth-manifold is extra data on a topological manifold, and it is not always unique or present.

## Where it goes

Chapter 3 classifies smooth maps by the rank of their differentials: immersions, submersions and embeddings. It proves the constant rank theorem from the inverse function theorem of @sec:tgt-inverse, and finds submanifolds as level sets. Chapter 4 proves Sard's theorem: the critical values of a smooth map have measure zero. Chapter 5 takes a tangent vector at each point, a section of the tangent bundle, and integrates it to a flow. Chapter 6 defines vector bundles in general, with $TM$ and $T^*M$ as the first examples. Chapters 7 and 8 build tensors and differential forms from the cotangent space, and the covector $df$ becomes the first differential form. Chapter 10 shows that $d\theta$ on the circle is not $df$ for any smooth function $f$.

## Other books

[@lee2013, Chapter 2 and Chapter 3] is the closest source for this chapter, with derivations as tangent vectors and the tangent bundle by the chart lemma. [@lee2013, Chapter 11] treats covectors and the cotangent bundle. [@tu2011, Chapter 3] works the same ideas with more computations in charts, and starts from germs of functions instead of global functions. Its Section 17 treats covectors as differential $1$-forms.

Mathlib states the smoothness of a map between manifolds with `ContMDiff I I' n f`, smooth in charts given by the models with corners `I` and `I'`, and its pointwise form `ContMDiffAt` [@mathlib2026]. A diffeomorphism is a `Diffeomorph I I' M M' n`. The tangent space `TangentSpace I x` is defined as the model vector space itself, and the differential is `mfderiv I I' f x`, a continuous linear map between tangent spaces. The chain rule is `mfderiv_comp`, the tangent bundle is `TangentBundle I M`, and the global differential is `tangentMap I I' f`. Derivations at a point appear as `PointDerivation`, but they are not the main definition of the tangent space. A local diffeomorphism is `IsLocalDiffeomorph`.
