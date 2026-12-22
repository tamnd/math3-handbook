---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field.

::: exercise exr:bzt-parabola-circle {level=1}
Find all common points of the conics $yz = x^2$ and $x^2 + y^2 = z^2$ with their intersection numbers, in every characteristic.
:::

::: exercise exr:bzt-contact {level=1}
Let $1 \le m < n$. Compute $i_0(y, y - x^n)$ and $i_0(y - x^m, y - x^n)$.
:::

::: exercise exr:bzt-quartics {level=1}
Two quartics have no common component. How many different common points can they have at least, and at most? Give an example with exactly $4$ common points.
:::

::: exercise exr:bzt-veronese {level=1}
Let $V \subset \mathbb{P}^5$ be the Veronese surface, the image of $\mathbb{P}^2$ under the monomials of degree $2$. Show that $P_V(m) = (2m + 1)(m + 1)$, and find $\deg V$.
:::

::: exercise exr:bzt-two-cusps {level=2}
Compute $i_0(y^2 - x^3, y^3 - x^2)$. Then find all other common points of the two projective cubics, with their numbers, in every characteristic.
:::

::: exercise exr:bzt-one-double-point {level=2}
Let $\operatorname{char} k \ne 2$, and let $F$ be a curve of degree $d \ge 3$ with exactly one singular point $p$.

1. Prove that $F$ is irreducible if $p$ is a node or a cusp.
2. Show by examples that this is false for $d = 2$, and for a tacnode with $d = 3$.
:::

::: exercise exr:bzt-quartic-three {level=2}
1. Show without @prop:bzt-singular-bound that an irreducible quartic has at most three singular points. Use a conic through five points.
2. Let $\operatorname{char} k \ne 2$. Show that $x^2y^2 + y^2z^2 + z^2x^2$ is irreducible, and find its singular points.
:::

::: exercise exr:bzt-tangent-conic {level=2}
1. Let $\operatorname{char} k \ne 2, 3$. Show that the conic $yz = x^2$ and the cubic $y^3 + z^3 = 2x^3$ meet in three points, each with the number $2$.
2. Let $F$ be a smooth cubic in any characteristic, and let the conic $Q$ meet $F$ in three different points $p_1, p_2, p_3$, each with the number $2$. The tangent line of $F$ at $p_i$ meets $F$ in $p_i$ and in a further point $r_i$, with $r_i = p_i$ for a flex. Prove that some line meets $F$ exactly in $r_1, r_2, r_3$, counted with multiplicity.
:::

::: exercise exr:bzt-reducible-bound {level=2}
Let $F$ be a curve of degree $d$ without repeated factors, and let $c$ be the number of its components. Prove
$$ \sum_{p} \tfrac{1}{2}m_p(m_p - 1) \le \tfrac{1}{2}(d - 1)(d - 2) + c - 1 , \qquad m_p = m_p(F) . $$
For which curves is the left side equal to $\frac{1}{2}d(d - 1)$?
:::

::: exercise exr:bzt-multiplicities {level=3}
This exercise proves @prop:bzt-multiplicities. Let $f, g \in P = k[x, y]$ have the multiplicities $m, n \ge 1$ at the origin, with lowest parts $f_m$ and $g_n$. Let $M = (x, y) \subset P$ and $I = (f, g)$.

1. Show that this sequence is exact, and that the last space has dimension at least $mn$:
$$ P/M^n \times P/M^m \xrightarrow{\ (a, b) \,\mapsto\, af + bg\ } P/M^{m + n} \longrightarrow P/(I + M^{m + n}) \longrightarrow 0 . $$
2. Show that the first map is injective if and only if $f_m$ and $g_n$ have no common factor. Deduce that $i_0(f, g) > mn$ if there is a common tangent.
3. Let there be no common tangent. Show that every form of degree $t \ge m + n - 1$ is $af_m + bg_n$ with forms $a, b$ or $0$. Deduce that $M^{m + n - 1}\mathcal{O} \subseteq I\mathcal{O}$ for the local ring $\mathcal{O}$ at the origin, and that $i_0(f, g) = mn$.
:::

::: exercise exr:bzt-residual {level=3}
Two curves $F$ and $G$ of degree $n$ meet in $n^2$ different points. Exactly $mn$ of them lie on an irreducible curve $E$ of degree $m$, where $1 \le m < n$. Prove that the other $n(n - m)$ points lie on a curve of degree $n - m$.
:::

::: exercise exr:bzt-segre {level=3}
Let $\Sigma_{a, b} \subset \mathbb{P}^{(a + 1)(b + 1) - 1}$ be the Segre variety, the image of $\mathbb{P}^a \times \mathbb{P}^b$. Find its Hilbert polynomial, and show that $\deg \Sigma_{1, n} = n + 1$. What is $\deg \Sigma_{a, b}$?
:::

::: exercise exr:bzt-flex-line {level=3}
Let $p$ and $q$ be two different flexes of a smooth cubic $F$, in any characteristic. Prove that the line through $p$ and $q$ meets $F$ in a third point, different from $p$ and $q$, and that it is a flex too.
:::

::: exercise exr:bzt-dual-degree {level=3}
Let $\operatorname{char} k = 0$, and let $F$ be a smooth curve of degree $d \ge 2$. Prove that its dual curve has degree $d(d - 1)$. *Hint:* for $a \in \mathbb{P}^2$ the tangent lines through $a$ belong to the zeros of $F_a = a_0F_x + a_1F_y + a_2F_z$. Use @exr:tspc-biduality to exclude lines that are tangent at two points.
:::

::: exercise exr:bzt-plucker {level=4 source=brieskornknorrer1986}
Let $\operatorname{char} k = 0$, and let $F$ be an irreducible curve of degree $d \ge 2$. Its singular points are $\delta$ nodes and $\kappa$ cusps. These are the formulas of Plücker.

1. Prove that the dual curve has degree $d(d - 1) - 2\delta - 3\kappa$.
2. Suppose that each tangent line at a node $p$ has the number $3$ with $F$ at $p$. Prove that the flexes, counted as in @cor:bzt-flexes, are $3d(d - 2) - 6\delta - 8\kappa$ in number.
3. Let $C$ be a smooth quartic such that no line has a contact of order $4$. You may use that the singular points of $C^*$ are one node for each line that is tangent at two points, and one cusp for the tangent line of each flex. Prove that there are exactly $28$ lines that are tangent at two points.
:::

::: exercise exr:bzt-cayley-bacharach {level=4 source=eisenbudgreenharris1996}
Let the curves $F$ and $G$ of degrees $d, e$ meet in a set $\Gamma$ of exactly $de$ different points, and let $s = d + e - 3 \ge 0$.

1. Prove that every form of degree $s$ that vanishes at all points of $\Gamma$ but one also vanishes at the last.
2. Let $\Gamma = \Gamma' \cup \Gamma''$ with disjoint sets, and $0 \le h \le s$. Prove that two numbers are equal. The first is the dimension of the space of the forms of degree $h$ that vanish on $\Gamma'$, modulo those that vanish on $\Gamma$. The second is $|\Gamma''|$ minus the number of independent conditions that $\Gamma''$ imposes on the forms of degree $s - h$.
3. Deduce @thm:bzt-cayley-bacharach.
:::

::: exercise exr:bzt-compute {level=2 compute=true}
Take many random pairs of cubics $y^2z + c(x, y)$ over $\mathbb{F}_{101}$, where $c$ is a form of degree $3$ with a nonzero coefficient of $x^3$. All these curves have a cusp at $[0 : 0 : 1]$ with the tangent $y = 0$. Compute the intersection numbers there with @alg:bzt-number. Which values occur, and which is the most frequent one? Prove what you see.
:::

::: exercise exr:bzt-lean {level=2 lean=true}
Prove in Lean that the resultant of two polynomials over a field is $0$ exactly when they have a common factor of positive degree. One of them must be different from $0$.

```lean
import Mathlib.RingTheory.Polynomial.Resultant.Basic

open Polynomial

example {k : Type*} [Field k] {f g : k[X]} (hf : f ≠ 0) :
    f.resultant g = 0 ↔ ∃ h : k[X], 0 < h.degree ∧ h ∣ f ∧ h ∣ g := by
  sorry
```
:::

## Talk about it

- Explain to a friend why two circles never meet in four real points, and where the other two points are.
- Discuss with your group: which of the four corrections of @sec:bzt-opening would you give up first, and what would the theorem say then?
- Teach the main idea in your own words: how does one graded ring know the sum of all intersection numbers?
- Project: write a program that draws two random cubics and a third cubic through eight of their common points. Watch the ninth point.
