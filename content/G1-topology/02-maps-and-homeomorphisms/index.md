---
title: Continuous maps and homeomorphisms
---

In N3 a map between metric spaces is continuous when points near $x$ go to points near $f(x)$. Chapter 5 of N3 proves that this holds exactly when the preimage of each open set is open (@thm:mcont-open-preimage). The second form uses only the open sets. So it makes sense in each topological space, and this chapter takes it as the definition, as in @fig:tmap-opening.

::: figure fig:tmap-opening {fig=g1-tmap-opening width=1}
The map $f(x, y) = x^2 + y^2$ from the plane to $\mathbb{R}$. The preimage of the open interval $V = (1, 2.25)$ is the shaded open ring. Each point $p$ of the ring has a disc $B$ inside the ring, and $f(B)$ is an interval inside $V$.
:::

The chapter first proves that the definition has the same forms as in N3: with closed sets, with neighbourhoods at each point, and with a basis. It then builds continuous maps from smaller ones, by composition, by restriction and by pasting maps on closed pieces. Two spaces are the same for topology when a homeomorphism joins them, and the chapter finds homeomorphisms between the circle without a point and the line, and between the line and an interval. It also finds a continuous bijection whose inverse is not continuous.

Open maps and closed maps send open or closed sets to sets of the same kind. A family of maps gives a coarsest topology on the domain, or a finest topology on the target, that makes all the maps continuous. Chapter 3 builds subspaces, products and quotients in this way. The chapter ends with sequences: continuous maps keep limits, but in general the converse fails.

## Goals

After this chapter you can:

- prove that a map between topological spaces is continuous, with open sets, closed sets, neighbourhoods, a basis or a subbasis;
- build continuous maps by composition, restriction and pasting;
- prove that two spaces are homeomorphic in simple cases, and find maps that are continuous bijections and not homeomorphisms;
- decide whether a map is open or closed;
- describe the initial and the final topology of a family of maps, and use their universal properties;
- tell why limits of sequences do not decide continuity in a general space.

## Prerequisites

From Chapter 1 you need topologies, closed sets, the closure, neighbourhoods, convergent sequences, bases, subbases and the comparison of topologies (@def:tsp-topology, @def:tsp-closed, @def:tsp-closure, @def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-basis, @def:tsp-subbasis, @prop:tsp-subbasis-generates, @def:tsp-finer, @prop:tsp-cocountable-sequences). From N3 you need continuous maps and homeomorphisms of metric spaces (@def:mcont-continuous, @thm:mcont-open-preimage, @def:mcont-homeomorphism, @prop:mcont-sequential), and the connected subsets of $\mathbb{R}$ for two exercises.
