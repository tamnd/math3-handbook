---
title: Summary
---

- If $f$ and $\partial f$ are transverse to $Z$, then $f^{-1}(Z)$ is a submanifold with boundary, with the codimension of $Z$, and its boundary lies in $\partial X$. Almost every member of a transverse family is transverse (@thm:trnv-preimage-boundary, @thm:trnv-parametric).
- A submanifold of $\mathbb{R}^K$ has a neighbourhood with a smooth retraction. So continuous maps are homotopic to smooth ones near them, relative to a closed set where they are smooth (@lem:trnv-retraction, @thm:trnv-whitney-approximation, @cor:trnv-smooth-homotopy).
- Each smooth map is homotopic to a transverse map near it. The homotopy can be constant near a closed set where the map is good already (@thm:trnv-homotopy, @thm:trnv-extension).
- Let a submanifold be a closed subset. If its codimension is at least 2, it does not disconnect a connected manifold, and if it is at least 3, it does not change the fundamental group (@prop:trnv-complement).
- In dimension at least 5 a map of a compact surface can be turned into an embedding, with the map near the boundary fixed (@prop:trnv-discs).
- On a compact manifold the immersions, submersions, embeddings, diffeomorphisms and the maps transverse to a closed $Z$ are open sets in the $C^1$ topology (@thm:trnv-stability). If the codimension of $Z$ is $\dim M$, the number of preimages of $Z$ stays the same along a homotopy of transverse maps (@cor:trnv-constant-count).
- A small change makes the $r$-jet of a map transverse to countably many submanifolds of $J^r(M, N)$ (@thm:trnv-jet).
- The matrices of rank $i$ have codimension $(m - i)(n - i)$. So maps with $n \geq 2m$ are immersions in general, functions have only critical points with an invertible Hessian, and maps of surfaces have folds and cusps (@prop:trnv-rank, @cor:trnv-generic, @def:trnv-fold-cusp).
- Interval arithmetic certifies the number of crossings of two curves, and of all pairs near them (@alg:trnv-crossings, @alg:trnv-certificate).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f \pitchfork Z$ | the map $f$ is transverse to the submanifold $Z$ | @sec:trnv-opening |
| $\partial f$ | the restriction of $f$ to the boundary of its domain | @sec:trnv-opening |
| $\nu_Z$ | the normal bundle of $Z$ in a manifold | @sec:trnv-approximation |
| $D_c\nu_Z$ | the normal vectors of length less than $c$ | @sec:trnv-approximation |
| $d_r(f, g)$ | the distance of two maps with their derivatives up to the order $r$ | @sec:trnv-stability |
| $J^r(M, N)$ | the manifold of the $r$-jets of maps from $M$ to $N$ | @sec:trnv-jets |
| $j^r f$ | the $r$-jet of $f$, a map from $M$ to the manifold of jets | @sec:trnv-jets |
| $L_i(M, N)$ | the 1-jets of rank $i$ | @sec:trnv-generic |
| $S(f)$ | the curve of the points of rank $1$ of a map of surfaces | @sec:trnv-generic |
