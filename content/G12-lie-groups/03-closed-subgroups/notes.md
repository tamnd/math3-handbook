---
title: Notes
---

## History

Von Neumann proved in 1929 that a closed group of invertible matrices is an analytic manifold [@vonneumann1929]. Cartan's survey of 1930 has the theorem for closed subgroups of any Lie group [@cartan1930]. Chevalley's book of 1946 treats Lie groups as manifolds as a whole [@chevalley1946].

Stiefel studied systems of direction fields on manifolds in 1935 [@stiefel1935], and the manifolds of frames have his name. Hurewicz studied the homotopy groups of all dimensions in the same year [@hurewicz1935]. The sequence of @thm:gsub-exact-sequence is the end of a longer one for these groups. Steenrod wrote the first book on fiber bundles [@steenrod1951].

Montgomery and Samelson studied the groups that act transitively on spheres [@montgomerysamelson1943]. The problem of @exr:gsub-sphere-groups comes from there. Higham made the iteration of Newton for the polar factor fast, by a scaling of the matrices, and studied its stability [@higham1986].

## A theorem that we do not prove

A subgroup of a Lie group is a Lie subgroup if it is connected by arcs that are only continuous. Yamabe proved it in a note of two pages [@yamabe1950]. @exr:gsub-arcwise is the case of smooth arcs.

## Other books

[@lee2013, Chapters 7, 20 and 21] treats closed subgroups, quotients and orbits. [@broeckertomdieck1985, Chapter I] has homogeneous spaces of compact groups. [@hall2015] proves the closed subgroup theorem for groups of matrices, and [@knapp2023] goes far beyond this chapter.

Mathlib has `Subgroup.isOpen_of_mem_nhds` for open subgroups, and `QuotientGroup.instIsTopologicalGroup` for the topological group $G/N$ [@mathlib2026].
