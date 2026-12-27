---
title: The link to algebraic geometry
---

## Fans and polytopes {#sec:delz-link-fans link=G39}

This section looks ahead to the planned volume G39, and no later section of this volume uses it. Algebraic geometers build the same manifolds from another object. For each face of a Delzant polytope $\Delta$ take the cone that the inward normals of the facets through this face span. These cones fit together to the *normal fan* of $\Delta$ (@fig:delz-fan). In the plane the fan consists of the origin, the rays of the $\nu_i$ and the sectors between neighbors.

::: figure fig:delz-fan {fig=g16-delz-fan width=0.95}
(a) A trapezoid with its four inward normals. (b) Its fan. Each corner of the trapezoid gives a sector between two rays. (c) A longer trapezoid with the same fan.
:::

From a fan one glues a complex manifold, the *toric variety* of the fan. For each vertex there is one copy of $\mathbb{C}^n$, and the coordinate changes are monomials with integer exponents. The two constructions compare as follows.

| | Delzant | Toric varieties |
| --- | --- | --- |
| Input | polytope $\Delta$ | fan |
| Group | $T^n$ | $(\mathbb{C} \setminus \{0\})^n$ |
| Construction | the level $Z$ divided by $N$ | an open subset of $\mathbb{C}^d$ divided by the complexification of $N$ |
| Charts | $B_v \subseteq \mathbb{C}^n$ with $\omega_0$ | $\mathbb{C}^n$ with its complex structure |
| Condition at a corner | the $\nu_i$ are a basis of $\mathbb{Z}^n$ | the same, for a smooth variety |
| Result | symplectic form, moment map | complex structure |

The fan contains the directions of the sides but not the numbers $c_i$. So it does not know the size of the polytope. The sizes are the areas of the spheres over the edges, and they are the data of the symplectic form.
