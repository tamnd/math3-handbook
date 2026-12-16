---
title: "Link: open sets of $\\mathbb{R}^n$"
---

This section links the chapter to the open sets of $\mathbb{R}^n$ in N2. The later chapters do not depend on it.

## Open sets of $\mathbb{R}^n$ {#sec:tsp-link-n2 link=N2}

N2 calls a set $U \subseteq \mathbb{R}^n$ [[open-set|open]] when each of its points is the centre of a ball inside $U$ (@def:open-set). By @prop:top-unions-intersections, unions and finite intersections of these sets are open, and $\emptyset$ and $\mathbb{R}^n$ are open. So they form a topology on $\mathbb{R}^n$, the standard topology, and the balls are a basis of it.

The other notions of N2 agree with this chapter. The [[closed-set|closed sets]] of @def:closed-set are the complements of open sets. The [[interior]] of @def:interior is the union of the open sets inside a set, and the [[closure]] of @def:closure is the intersection of the closed sets around it, as @prop:top-interior-closure shows. So a theorem of this chapter about a topological space holds for $\mathbb{R}^n$ with the meanings of N2.

N2 also uses the balls of the max norm, which are open cubes. Each Euclidean ball about a point contains a cube about it, and each cube contains a ball. By @prop:tsp-finer-bases the two bases generate the same topology. For $n = 2$ the cubes are the products $(a, b) \times (c, d)$ of open intervals.

::: check chk:tsp-link-n2
1. Is the set $\{(x, y) : x > 0\}$ open in the standard topology of $\mathbb{R}^2$? Find a basis set about $(1, 5)$ inside it.
2. Do the balls of radius less than $1$ also form a basis of the standard topology of $\mathbb{R}^n$?
:::
