---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:blw-two-charts {level=1}
Find the strict transform of $xy = x^3 + y^3$ at the origin in both charts. Which branch do you see in which chart?
:::

::: exercise exr:blw-cone-point {level=1}
Find the tangent cone of the surface $x^2 + y^2 = z^2 + z^3$ in $\mathbb{A}^3$ at the origin. What happens in characteristic $2$?
:::

::: exercise exr:blw-seven {level=1}
How many blow-ups make the curve $y^2 = x^7$ smooth over the origin? Find $\delta$, and compare it with the ring $k[t^2, t^7]$.
:::

::: exercise exr:blw-line-class {level=1}
Let $p_1, p_2, p_3$ be three different points on a line $L \subseteq \mathbb{P}^2$, let $p_4$ be a point outside $L$, and let $M$ be the line through $p_1$ and $p_4$. Blow up the four points. Find the classes of the strict transforms of $L$ and $M$, their self-intersection numbers and their product. What does the product say about the two curves?
:::

::: exercise exr:blw-ordinary {level=2}
Let $p$ be a point of multiplicity $m \ge 2$ on a plane curve without repeated factors. Prove that $p$ is an ordinary $m$-fold point exactly when the strict transform has $m$ different points over $p$. Show that these points are then smooth, that $E$ is not tangent to the curve there, and that $\delta(p) = m(m - 1)/2$.
:::

::: exercise exr:blw-near-34 {level=2}
Let $f = y^3 - x^4$.

1. Find the multiplicities of $f$ at the origin and at its infinitely near points on the curve, and $\delta$. Compare with $k[t^3, t^4]$.
2. Compute the intersection numbers at the origin of $f$ with $y = 0$, with $x = 0$ and with $y^2 = x^3$, with @thm:blw-noether.
:::

::: exercise exr:blw-not-affine {level=2}
Let $B$ be the blow-up of $\mathbb{A}^2$ at the origin. Prove that $B$ is not affine. Then prove that every regular function on $B$ is $f \circ \sigma$ with a polynomial $f \in k[x, y]$.
:::

::: exercise exr:blw-a6 {level=2}
1. Let $\operatorname{char} k = 0$. Prove that an irreducible quartic with a point of type $A_6$ is rational, and that it has no other singular point.
2. Let $\operatorname{char} k \ne 2$. By @exr:pcrv-parabola the quartic $(yz - x^2)^2 = xy^3$ has a point of type $A_6$ at $[0 : 0 : 1]$. Find the multiplicities of its infinitely near points on the curve by blowing up. Then show that $[c^2 : c^4 : 1 + c^3]$ with $c \in k$ are points of this quartic. How do you find $c$ from the point?
:::

::: exercise exr:blw-conics {level=2}
Let $\kappa$ be the quadratic Cremona transformation. Prove that $\kappa$ carries the irreducible conics through the three points $p_1, p_2, p_3$ of @prop:blw-cremona to the lines that contain none of these points. What are the images of the irreducible conics that contain $p_1$ and $p_2$, but not $p_3$? Compare with @exr:mrat-cremona-line.
:::

::: exercise exr:blw-quadric {level=3}
Prove @prop:blw-quadric.
:::

::: exercise exr:blw-cone-resolved {level=3}
Let $F \in k[x, y, z]$ be a smooth form of degree $d \ge 1$, and let $X = V(F) \subseteq \mathbb{A}^3$. Prove that the blow-up of $X$ at $0$ is smooth, and that $E$ is isomorphic to the curve $V(F) \subseteq \mathbb{P}^2$. For which $d$ is $X$ smooth at $0$?
:::

::: exercise exr:blw-hyperelliptic {level=3}
Let $\operatorname{char} k = 0$, and let $f \in k[x]$ have degree $5$ or $6$ and only simple roots. Find the geometric genus of the projective curve given by $y^2 = f(x)$ with @thm:blw-genus. Compare with @ex:cdiv-double-covering.
:::

::: exercise exr:blw-dual-cubic {level=3}
Let $\operatorname{char} k = 0$, let $C = V(F)$ be a smooth cubic, and let $C^*$ be its dual curve (@def:tspc-dual). Prove that $C \to C^*$, $p \mapsto T_pC$ is a resolution of $C^*$, and that the singular points of $C^*$ are nine cusps. By @exr:bzt-dual-degree the degree of $C^*$ is $6$. Prove this again with the resolution. Check the genus formula. *Hint:* near a point $p$ the curve is $v = au^2 + bu^3 + \cdots$ in suitable affine coordinates.
:::

::: exercise exr:blw-total {level=3}
Let $p$ be a smooth point of a surface $S$, and let $f \in \mathcal{O}_{S, p}$ lie in $\mathfrak{m}_p^m$ but not in $\mathfrak{m}_p^{m + 1}$. Prove that near each point $q \in E$ we have $f \circ \sigma = e^mf'$, where $e$ is an equation of $E$ and $f'$ is a regular function that does not vanish on all of $E$. So the total transform contains $E$ with multiplicity $m$. Then show for the blow-up of points of $\mathbb{P}^2$ that the product of the class of a total transform with the class of $E_i$ is $0$.
:::

::: exercise exr:blw-noether-ordinary {level=4 source=noether1871}
Let $\operatorname{char} k = 0$. Prove that finitely many quadratic Cremona transformations, each in suitable coordinates, carry a given irreducible plane curve to a curve that has only ordinary multiple points. *Hint:* let $p$ be a multiple point that is not ordinary. Put $p$ at $[0 : 0 : 1]$, and choose the coordinate lines as general as possible. Then study the sum of $\delta$ over the points that are not ordinary.
:::

::: exercise exr:blw-double-points {level=4 source=duval1934}
Let $\operatorname{char} k \ne 2$. We blow up the singular points of a surface in $\mathbb{A}^3$ until it is smooth, and draw a diagram: a dot for each exceptional curve, and an edge if two of them meet.

1. For the surface $xy = z^{n + 1}$ with $n \ge 1$ prove that the diagram is a chain of $n$ dots, and that all exceptional curves are isomorphic to $\mathbb{P}^1$.
2. For the surface $x^2 + yz(y + z) = 0$ prove that the diagram has four dots, one of them joined to the other three.
:::

::: exercise exr:blw-compute {level=2 compute=true}
Let $\operatorname{char} k = 0$. Compute the geometric genus of the curves $y^a = x^b + 1$ for $1 \le a, b \le 7$ with @alg:blw-genus. Compare the result with the formula of Riemann and Hurwitz (@thm:cdiv-hurwitz) for the function $x$, and find a formula in $a$, $b$ and $\gcd(a, b)$.
:::

::: exercise exr:blw-lean {level=2 lean=true}
Prove in Lean the two steps of the computation for the node: the division by $x^2$ in the first chart, and the equation for the slope at a point with $x \ne 0$.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

example {R : Type*} [CommRing R] (x s : R) :
    (x * s) ^ 2 - x ^ 3 - x ^ 2 = x ^ 2 * (s ^ 2 - x - 1) := by
  sorry

example {k : Type*} [Field k] {x y : k} (hx : x ≠ 0) :
    y ^ 2 = x ^ 3 + x ^ 2 ↔ (y / x) ^ 2 = x + 1 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why two curves with different tangent lines at a point have no common point on $E$ after the blow-up.
- Discuss with your group: a cusp and a smooth point look alike after one blow-up. Where has the information about the cusp gone?
- Teach the main idea in your own words: how do the multiplicities of the infinitely near points give both an intersection number and a genus?
- Project: draw the real curve $y^2 = x^3 + tx^2$ and its strict transform for several values of $t$. Describe what happens near $E$ when $t$ passes through $0$.
