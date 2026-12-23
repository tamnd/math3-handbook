---
title: Sard's theorem
---

Can a function climb if its derivative is zero? On an interval it cannot. But let the derivative be zero only at the points of a set $A$ that is full of holes. The function of @fig:msrd-opening rises from $0$ to $1$. Its derivative is continuous, and it is $0$ at each point of the set $C$ under the graph. On $C$ the function takes uncountably many values.

::: figure fig:msrd-opening {fig=g9-msrd-opening width=0.95}
A function $g$ of class $C^1$ and a set $C$ of length $0$. The derivative $g'$ is $0$ at each point of $C$, and $g$ climbs in the gaps of $C$. The values of $g$ on $C$ form the middle thirds Cantor set $K$ on the vertical axis.
:::

How large can the set of such values be? On the line it has length $0$. On the plane there is a function of class $C^1$ whose derivative is $0$ on a set with a whole interval of values. A function of class $C^2$ cannot do this.

G4 proved Sard's theorem for smooth maps. This chapter finds the exact number of derivatives that the theorem needs. Then it uses the smooth theorem in two ways. The preimage of a regular value is a manifold with boundary when the domain has a boundary. And each manifold, compact or not, is a closed subset of a Euclidean space. The rest of the book uses both results.

## Goals

After this chapter you can:

- find the critical points and the critical values of a map, by hand and by machine;
- say how many derivatives Sard's theorem needs for a map from dimension $m$ to dimension $n$, and prove it;
- cut a set into pieces along which all functions that vanish on it are flat;
- construct a function of class $C^1$ whose critical values contain an interval;
- decide when a level set or a sublevel set is a manifold with boundary;
- embed a manifold that is not compact in $\mathbb{R}^{2n+1}$ as a closed set.

## Prerequisites

From G4 you need regular values and level sets (@def:sie-regular-value, @thm:sie-regular-level-set), manifolds with boundary (@def:smf-manifold-with-boundary), and Chapter 4: measure zero, [[sard-theorem|Sard's theorem]] for smooth maps, [[bump-function|bump functions]] and [[exhaustion-function|exhaustion functions]]. From N2 you need the inverse and the implicit function theorem for maps of class $C^k$ (@thm:inverse-function, @rem:inv-ck, @thm:implicit-function). The middle thirds [[cantor-set|Cantor set]] is in N3, Section 4.7. You can read @sec:msrd-boundary and @sec:msrd-whitney without @sec:msrd-small-sets to @sec:msrd-sharp.
