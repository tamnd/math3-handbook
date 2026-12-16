---
title: Notes
---

## History

N3 tells how the present definition of a connected set appeared. N. J. Lennes gave it in 1911, for sets of the plane, in terms of separated sets [@lennes1911], and @exr:tcon-lennes compares his form with ours. Felix Hausdorff put connectedness into the first book on general topology in 1914 [@hausdorff1914]. There he defined the components of a set as its largest connected subsets, and he also defined quasi-components, with clopen sets in place of connected sets. So the pair of @prop:tcon-quasi is as old as the subject.

Bronisław Knaster and Kazimierz Kuratowski studied components and cut points in a long paper of 1921 [@knasterkuratowski1921]. Their examples, among them connected sets that fall into points when one point is removed, showed how far a connected space can be from an interval. The comb space and the topologist's sine curve are tame examples of the same kind. The fact that components and quasi-components agree in a compact Hausdorff space is due to Šura-Bura, and [@engelking1989, Theorem 6.1.23] gives it in the form of @exr:tcon-sura-bura.

## Where it goes

Chapter 5 adds compactness, and with it the case of @exr:tcon-compact-quasi. Chapter 12 asks when a space of maps is path-connected, which is the question whether two maps can be joined by a path of maps. That question is the start of homotopy theory: G5 defines the fundamental group by loops and their deformations, and it tells $\mathbb{R}^2$ from $\mathbb{R}^3$, which connectedness cannot do. In complex analysis, N5 works on domains, the open connected sets of the plane, where @thm:tcon-open-path-connected gives paths for integrals.

## Other books

[@munkres2000, Chapter 3] treats connected and path-connected spaces, components, path components and local connectedness, with the comb space and the topologist's sine curve in its exercises. [@engelking1989, Chapter 6] treats connectedness in depth, with quasi-components, hereditarily disconnected spaces and continua. Mathlib calls a space connected when it is `ConnectedSpace`, and a set when `IsConnected` holds. Images and products are `IsConnected.image` and `isConnected_univ_pi`. The component of a point is `connectedComponent`, and `connectedComponent_subset_iInter_isClopen` puts it inside the quasi-component. Path-connected spaces are `PathConnectedSpace`, path components are `pathComponent`, and the local properties are `LocallyConnectedSpace` and `LocallyPathConnectedSpace` [@mathlib2026].
