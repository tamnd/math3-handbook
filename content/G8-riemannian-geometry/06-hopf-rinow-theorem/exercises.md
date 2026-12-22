---
title: Exercises
---

::: exercise exr:hori-ball {level=1}
Let $B$ be the open unit ball of $\mathbb{R}^n$ with the metric of $\mathbb{R}^n$. Is $B$ complete? Show by one example each how the conditions (b), (c) and (d) of @thm:hori-hopf-rinow fail.
:::

::: exercise exr:hori-closed-subset {level=1}
Let $N \subset \mathbb{R}^2$ be the graph of $y = \sin(1/x)$, $x > 0$, with the induced metric. Show that $N$ is complete, and that it is not closed in $\mathbb{R}^2$.
:::

::: exercise exr:hori-lattice {level=1}
Let $\Lambda \subset \mathbb{R}^2$ be the lattice of the vectors $(1, 0)$ and $(\frac12, 1)$. Find the lengths of the shortest loops of $\mathbb{R}^2/\Lambda$ in the classes of these two vectors and of their sum. What is the least length of a loop that is not in the trivial class?
:::

::: exercise exr:hori-two-planes {level=1}
Find infinitely many complete metrics on $\mathbb{R}^2$ such that no two of them are isometric.
:::

::: exercise exr:hori-bounded-distance {level=2}
Show that a complete connected manifold is compact exactly if its distance is bounded.
:::

::: exercise exr:hori-divergent {level=2}
Prove @prop:hori-divergent.
:::

::: exercise exr:hori-product {level=2}
Show that the product of two Riemannian manifolds that are not empty is complete exactly if both factors are.
:::

::: exercise exr:hori-larger {level=2}
Let $g$ and $g'$ be metrics on $M$ with $g(v, v) \ge g'(v, v)$ for all $v \in TM$. Show: if $g'$ is complete, then $g$ is complete.
:::

::: exercise exr:hori-killing {level=2}
Let $X$ be a Killing field on a complete manifold $M$. Show that $|X|$ is constant along each integral curve, and that the flow of $X$ is defined for all times.
:::

::: exercise exr:hori-isotropic {level=3}
Let $M$ be a connected isotropic Riemannian manifold (@def:rmet-homogeneous). Show that $M$ is complete, and then that it is homogeneous. (An isometry can reverse a geodesic at one of its points.)
:::

::: exercise exr:hori-no-conjugate {level=3}
Let $M$ be complete and simply connected. Let $p \in M$ be a point that has no conjugate point along any geodesic from $p$ (@def:jac-conjugate). Show that $\exp_p \colon T_pM \to M$ is a diffeomorphism, and that each geodesic of unit speed from $p$ is a ray. (Use @thm:jac-conjugate-critical and the metric $\exp_p^* g$ on $T_pM$.)
:::

::: exercise exr:hori-line {level=3}
Let $M$ be complete and connected, and let $K \subset M$ be compact. Suppose that $M \setminus K$ has two different components $U$ and $V$ that are not bounded. Show that $M$ contains a line.
:::

::: exercise exr:hori-deck {level=3}
Let $M$ be a compact connected Riemannian manifold, $\pi \colon \tilde{M} \to M$ its universal cover with the metric that makes $\pi$ a local isometry, and $\tau \ne 1$ a deck transformation.

1. Show that the function $z \mapsto d(z, \tau(z))$ on $\tilde{M}$ has a least value $\ell$, and that $\ell > 0$.
2. Let $z$ be a point where the value is $\ell$. Show that the geodesic $\gamma$ of unit speed with $\gamma(0) = z$ and $\gamma(\ell) = \tau(z)$ that is shortest between these points satisfies $\tau(\gamma(t)) = \gamma(t + \ell)$ for all $t$.
:::

::: exercise exr:hori-unit-balls {level=3}
Is there a connected Riemannian manifold that is not complete, and in which each closed ball of radius $1$ is compact?
:::

::: exercise exr:hori-every-metric {level=4 source=nomizuozeki1961}
Nomizu and Ozeki asked what it means for $M$ that all its metrics are complete [@nomizuozeki1961]. Show that for a connected manifold $M$ the following are equivalent: (i) $M$ is compact; (ii) each Riemannian metric on $M$ is complete; (iii) for each Riemannian metric on $M$ the distance is bounded.
:::

::: exercise exr:hori-ambrose {level=4 source=ambrose1956}
@thm:hori-covering is also named after Ambrose [@ambrose1956].

1. Let $D \subset \mathbb{R}^2$ be the open disc of radius $1$ around $0$, and let $F \colon D \to \mathbb{R}^2/\mathbb{Z}^2$ be the projection. Show that $F$ is a local isometry and onto. How many points lie over the images of $(0, 0)$ and $(\frac12, \frac12)$? Is $F$ a covering map?
2. Let $M$ be complete and not empty, $N$ connected, and $\dim M = \dim N$. Let $F \colon M \to N$ be a smooth map with $|dF v| \ge |v|$ for all $v \in TM$. Show that $N$ is complete and that $F$ is a covering map onto $N$.
:::

::: exercise exr:hori-bump {level=2 compute=true}
Take the torus with a bump of @ex:hori-bump. The package has its metric as `Bump(0.5)`.

1. Compute the shortest loops of the classes $(1, 0)$, $(0, 1)$ and $(1, 1)$ with `Shortest`, with $m = 6$ starts and $n = 12$ points.
2. Which other classes have the same shortest length as $(1, 1)$, by the symmetries of $g$?
3. Show without a program that for a bump of any height $H$ the shortest length of the class $(1, 1)$ is at most $2$.
:::

::: exercise exr:hori-lean {level=2 lean=true}
Let $X$ be a metric space in which each closed ball is compact. Prove in Lean that each closed and bounded set is compact, and that $X$ is complete.

```lean
example {X : Type*} [MetricSpace X]
    (h : ∀ (x : X) (r : ℝ), IsCompact (Metric.closedBall x r)) :
    (∀ s : Set X, IsClosed s → Bornology.IsBounded s → IsCompact s) ∧ CompleteSpace X := by
  sorry
```
:::
