---
title: Notes
---

## History

E. H. Moore and H. L. Smith gave the first general theory of limits in 1922 [@moore1922]. Their limits run along a set of indices in which any two indices have a common successor. Their examples include the limit of a sequence, the limit of a function at a point and the Riemann integral. These Moore-Smith sequences are the nets of this chapter. The name net and the definition of a subnet that we use came later, with J. L. Kelley in 1950 [@kelley1950conv]. Kelley introduced universal nets, proved that each net has a universal subnet, and so gave nets the strength of ultrafilters.

Henri Cartan introduced filters and ultrafilters in two short notes of 1937 [@cartan1937]. Cartan was a member of the Bourbaki group, and Bourbaki made filters the language of limits in its General Topology, whose first chapters appeared in 1940. Richard Arens gave the space of @exr:fil-arens in 1950 [@arens1950], in a note on the limits of sequences.

## Where it goes

Chapter 9 proves the Tychonoff theorem with ultrafilters: an ultrafilter on a product of compact spaces has images on the factors that converge (@prop:fil-image-ultrafilter, @exr:fil-product-convergence), and so it converges. The same chapter builds $\beta \mathbb{N}$ as the space of the ultrafilters on $\mathbb{N}$. Chapter 11 defines Cauchy filters and complete uniform spaces, where filters take the place of Cauchy sequences. In F9, forcing builds new models of set theory from generic filters on a partial order.

## Other books

[@engelking1989, Section 1.6] treats nets and filters side by side and gives the history. [@munkres2000, Chapter 3] develops nets in a set of supplementary exercises. In Mathlib each limit is a statement about filters [@mathlib2026]. The type of filters is `Filter`, with `Filter.NeBot` for the filters without $\emptyset$, and `Filter.Tendsto`, `nhds`, `Filter.map`, `Filter.atTop` and `nhdsWithin` are the names of @sec:fil-filters. A cluster point of a filter is `ClusterPt`, and a cluster point of a function along a filter, as a net, is `MapClusterPt`. Ultrafilters are `Ultrafilter`, with the image `Ultrafilter.map` and the extension `Ultrafilter.of` of a filter to an ultrafilter. Sequential spaces are `SequentialSpace`, with `IsSeqClosed` for sequentially closed sets, and each `FirstCountableTopology` is an instance of it. @thm:fil-compact-ultrafilters is `isCompact_iff_ultrafilter_le_nhds`, and part 3 of @thm:fil-closure-filters for sequences is `tendsto_nhds_unique`.
