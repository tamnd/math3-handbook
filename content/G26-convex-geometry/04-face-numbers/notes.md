---
title: Notes
---

## History

Bruggesser and Mani proved that the boundary of a polytope is shellable. Their proof moves from a point near the center of a facet to infinity and back from the other direction, as in @thm:fltc-line-shelling [@kalai2017, Theorem 19.5.5]. Barvinok states that Balinski proved @thm:fltc-balinski in 1961, and he gives the algorithm of @thm:fltc-kalai to G. Kalai [@barvinok2010, Sections 26 and 27]. The Handbook gives the theorem that simple polytopes are determined by their graphs to Blind and Mani-Levitska, with a simple proof by Kalai [@kalai2017, Theorem 19.5.29].

The Handbook calls the Dehn-Sommerville equations for polytopes classical. It says that McMullen first proved the upper bound theorem for polytopes and that Stanley extended it to spheres [@billerabjorner2017, comments to Section 17.3].

The Handbook states a more general upper bound theorem, due to Novik [@billerabjorner2017, Theorem 17.3.2 and the comments to Section 17.3]. There a *homology manifold* of dimension $d - 1$ is a connected pure simplicial complex of that dimension in which the link of each nonempty face has the Betti numbers of a sphere of the same dimension. The number $\beta_i$ is the reduced Betti number over $\mathbb{Q}$, and $\chi(\Delta) = f_0 - f_1 + \dots + (-1)^{d-1} f_{d-1}$. Let $\Delta$ be such a complex with $n$ vertices. Suppose that $d$ is even, or that $d = 2k + 1$ and either $\chi(\Delta) = 2$ or $\beta_k \le 2 \beta_{k-1} + 2 \sum_{i=0}^{k-3} \beta_i$. Then $f_j(\Delta) \le f_j(C(n, d))$ for $1 \le j \le d - 1$. This is not proved here.

Nothing like @thm:fltc-steinitz holds in dimension $4$. Richter-Gebert's universality theorem says that for each basic primary semialgebraic set $S$ defined over $\mathbb{Z}$ there is a polytope of dimension $4$ whose realization space is stably equivalent to $S$ [@henkrichtergebertziegler2017, Theorem 15.1.4]. In particular, some polytopes of dimension $4$ cannot be realized with rational vertex coordinates. This is not proved here.

## Where it goes

Chapter 7 uses @cor:fltc-facet-graph. The volume Graph Theory (D3) treats planar graphs, the setting of @thm:fltc-steinitz. The volume Algebraic Topology (G5) treats the Euler characteristic, of which @thm:fltc-euler is a case. The volume Convex Analysis (C17) returns to paths on polytopes and the Hirsch conjecture. The volume Combinatorial Hodge Theory (X11) treats the methods behind the proofs of the g-theorem.

Mathlib [@mathlib2026] has `Matrix.det_vandermonde`, graded orders as `GradeOrder` and connected graphs as `SimpleGraph.Connected`. For a cone that contains the origin it has the faces as `PointedCone.IsFaceOf` and the face lattice as `PointedCone.Face`. It has no faces of polytopes, so this chapter has no Lean ties beyond @exr:fltc-lean-h-to-f.
