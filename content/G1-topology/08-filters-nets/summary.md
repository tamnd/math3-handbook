---
title: Summary
---

- In the cocountable line and in $[0, \omega_1]$, sequences do not find the closure: $\omega_1$ is in the closure of $[0, \omega_1)$, and no sequence of countable ordinals converges to it (@prop:fil-omega-one). In a sequential space the sequentially closed sets are closed (@def:fil-sequential-space), and each first countable space is sequential (@prop:fil-first-countable-sequential).
- A net is a function on a directed set (@def:fil-directed-set, @def:fil-net). It converges to $x$ when it is eventually in each neighbourhood of $x$ (@def:fil-net-limit). Nets find the closure, test continuity and test the Hausdorff property in each space (@thm:fil-closure-nets, @thm:fil-continuity-nets, @thm:fil-hausdorff-nets).
- A subnet takes its indices from a new directed set (@def:fil-subnet). A point is a cluster point of a net exactly when a subnet converges to it (@def:fil-cluster-point, @thm:fil-cluster-subnet).
- A filter base generates a filter (@def:fil-filter-base). The neighbourhoods of $x$ form the neighbourhood filter $\mathcal{N}(x)$ (@def:fil-neighbourhood-filter), and a filter converges to $x$ when it contains $\mathcal{N}(x)$ (@def:fil-filter-limit). A cluster point of a filter is a limit of a finer filter (@lem:fil-cluster-finer). Filters find the closure, test continuity and test the Hausdorff property with no choice (@thm:fil-closure-filters).
- A net gives its filter of tails, and a filter gives its net. The two have the same limits and cluster points (@thm:fil-nets-filters). Mathlib uses filters for all limits, with `Filter.Tendsto` and `nhds`.
- An ultrafilter converges to each of its cluster points (@lem:fil-ultra-cluster), and its image under a map is an ultrafilter (@prop:fil-image-ultrafilter). Universal nets match ultrafilters (@def:fil-universal-net).
- A space is compact exactly when each ultrafilter on it converges (@thm:fil-compact-ultrafilters), and exactly when each net in it has a convergent subnet (@thm:fil-compact-nets).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{N}(x)$ | the neighbourhood filter of a point $x$ | @sec:fil-filters |
