---
title: Exercises
---

::: exercise exr:cubc-third-point {level=1}
The points $(-1, 0)$ and $(0, 1)$ lie on $y^2 = x^3 + 1$. Find the third point in which the line through them meets the curve, and the sum $(-1, 0) + (0, 1)$ by the chord-and-tangent rule.
:::

::: exercise exr:cubc-p2-f3 {level=1}
List the points of $\mathbb{P}^2(\mathbb{F}_3)$, each with its last nonzero coordinate equal to 1, and count them. How many points lie on each line, and how many lines are there?
:::

::: exercise exr:cubc-node-check {level=1}
Is the cubic $y^2 = x^3 + 3x^2$ nonsingular? Find its singular points, say whether each is a node or a cusp, and find the tangent lines there. Then parametrize the curve by the lines $y = tx$.
:::

::: exercise exr:cubc-homogenize {level=1}
Write the homogeneous form $F$ of the fourth curve $y^2 + y = x^3 - x$. Find its points at infinity, compute $\nabla F$ at each of them, and show that $O$ is a flex with the tangent line $Z = 0$.
:::

::: exercise exr:cubc-lean-point {level=1 lean=true}
In Mathlib a Weierstrass curve over a ring is a structure `WeierstrassCurve` with the five coefficients $a_1, a_2, a_3, a_4, a_6$, and `WeierstrassCurve.Affine.Equation` says that a point satisfies its equation. Prove in Lean that $(3, 5)$ lies on $y^2 = x^3 - 2$. The lemma `WeierstrassCurve.Affine.equation_iff` turns the equation into the polynomial identity, and `norm_num` checks it.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic

/-- The curve y^2 = x^3 - 2 over ℚ, with a₆ = -2. -/
def E : WeierstrassCurve ℚ := ⟨0, 0, 0, 0, -2⟩

example : E.toAffine.Equation 3 5 := by
  sorry
```
:::

::: exercise exr:cubc-tangent-17 {level=2}
The point $(-1, 4)$ lies on $y^2 = x^3 + 17$. Find the tangent line there, the third point in which it meets the curve, and $2 \cdot (-1, 4)$.
:::

::: exercise exr:cubc-flexes-e2 {level=2}
Find the flexes of $y^2 = x^3 + 1$ over $\mathbb{C}$. Which of them are rational? (At an affine point $(x_0, y_0)$ with $y_0 \neq 0$, restrict to the tangent line $y = y_0 + m(x - x_0)$ and look at the second derivative of $f(x) - (y_0 + m(x - x_0))^2$ at $x_0$, where $f = x^3 + 1$.)
:::

::: exercise exr:cubc-node-param {level=2}
Prove part 1 of @prop:cubc-node-cusp: the curve $y^2 = x^3 + x^2$ over a field with $2 \neq 0$ has a node at $(0, 0)$ with tangent lines $y = \pm x$ and no other singular point, and $t \mapsto (t^2 - 1, t^3 - t)$ maps $K$ onto its affine points, one to one except that $\pm 1$ both go to $(0, 0)$.
:::

::: exercise exr:cubc-pq-count {level=2}
Let $q$ be a prime power. Show that $\mathbb{P}^2(\mathbb{F}_q)$ has $q^2 + q + 1$ points and $q^2 + q + 1$ lines, that each line has $q + 1$ points, and that each point lies on $q + 1$ lines.
:::

::: exercise exr:cubc-e4-multiples {level=2}
Let $P = (0, 0)$ on $y^2 + y = x^3 - x$. Continue @ex:cubc-e4-multiples: compute $4P = P + 3P$ and $5P = P + 4P$. Then compute $2P + 2P$ and compare it with $4P$.
:::

::: exercise exr:cubc-chord-sequence {level=2 compute=true}
Use `Multiples` from the package `examples/T4/cubic` to compute $P, 2P, \ldots, 10P$ for $P = (-2, 3)$ on $y^2 = x^3 + 17$, with exact rationals. Print the number of decimal digits of the denominator of the $x$-coordinate of each point. How fast does it grow? Check that each denominator is a perfect square.
:::

::: exercise exr:cubc-singular-test-proof {level=3}
Prove @thm:cubc-singular-test. (Show first that $F_X(x, y, 1) = f_x(x, y)$ and $F_Y(x, y, 1) = f_y(x, y)$, and then use Euler's identity of @lem:cubc-taylor to find $F_Z(a, b, 1)$.)
:::

::: exercise exr:cubc-rational-third-proof {level=3}
Prove @thm:cubc-rational-third. (Choose $p$, $q \in K^3$ spanning the line, or the tangent line when $P = Q$, so that $P = [p]$, and look at the factors of $G(s, t) = F(sp + tq)$ in $K[s, t]$.)
:::

::: exercise exr:cubc-weierstrass-smooth-proof {level=3}
Prove @prop:cubc-weierstrass-smooth. Then show that a multiple root of a cubic $f$ over $\mathbb{F}_p$, with $p$ odd, lies in $\mathbb{F}_p$, so that a singular point of $y^2 = f(x)$ over $\overline{\mathbb{F}_p}$ has coordinates in $\mathbb{F}_p$.
:::

::: exercise exr:cubc-bezout-conic-param {level=3}
Let $K$ be a field with $2 \neq 0$, $S$ a symmetric invertible $3 \times 3$ matrix, $G(v) = v^{\mathsf T}Sv$, $[p_0]$ a point of the conic $Q : G = 0$, and $W$ a plane not containing $p_0$. Prove the claims made about the map $\varphi$ of @sec:cubc-intersection.

1. No line is contained in $Q$.
2. $\varphi(s, t)$ lies on $Q$, and it is not 0 for $(s, t) \neq (0, 0)$.
3. $[s : t] \mapsto [\varphi(s, t)]$ is a bijection from $\mathbb{P}^1(K)$ onto the points of $Q$ over $K$.
:::

::: exercise exr:cubc-nine-flexes {level=3}
Let $C : F = 0$ be a nonsingular plane cubic over $\mathbb{C}$, and let $H = \det(\partial^2F/\partial X_i\partial X_j)$ be its Hessian, a homogeneous polynomial of degree 3 or 0.

1. Let $R = [0 : 0 : 1]$ be a point of $C$ with the tangent line $Y = 0$, so that $F(x, y, 1) = y + ax^2 + bxy + cy^2 + (\text{terms of degree } 3)$. Show that $R$ is a flex if and only if $a = 0$, if and only if $H(R) = 0$.
2. A projective change of coordinates $F \mapsto F \circ A$ changes $H$ into $(\det A)^2 \, H \circ A$. Deduce that a point of $C$ is a flex if and only if $H$ vanishes there.
3. Use Bézout's theorem (@rem:cubc-bezout) to show that $C$ has at most nine flexes.
:::

::: exercise exr:cubc-newton {level=4 source=newton1704}
Newton's *Enumeratio linearum tertii ordinis* of 1704 sorts the real cubic curves into 72 species [@newton1704]. One of his classes is the divergent parabolas $y^2 = ax^3 + bx^2 + cx + d$ with $a \neq 0$, and he says that they have five shapes.

1. Take $a = 1$. Sort the cubics $f = x^3 + bx^2 + cx + d$ by their real roots: three distinct, one simple and two complex, a double root below or above a simple one, a triple root. Sketch $y^2 = f(x)$ in each case.
2. Say in each case whether the curve is nonsingular, and if not, whether it has a node or a cusp. Which of Newton's five shapes has a singular point that is an isolated real point, and why is it a node in the sense of @def:cubc-node-cusp?
:::

::: exercise exr:cubc-fermat-tangent {level=4 source=weil1984}
Fermat's tangent method on $y^2 = x^3 - 2$, as Weil tells it [@weil1984, Chapter II], produces from one rational point another.

1. Show that the tangent at a rational point $(x, y)$ with $y \neq 0$ of $y^2 = x^3 + c$ meets the curve again at a point with first coordinate
$$ x' = \frac{x^4 - 8cx}{4y^2} . $$
2. For $c = -2$, start from $(3, 5)$ and apply the formula twice. Check the values $129/100$ and $2\,340\,922\,881/58\,675\,600$ of @sec:cubc-examples.
3. Let $v(r)$ be the exponent of 2 in a nonzero rational $r$. Show that if $v(x) = -2k$ with $k \geq 1$, then $v(y) = -3k$ and $v(x') = -2k - 2$. Deduce that the tangent method, repeated from $(3, 5)$, gives infinitely many rational points.
:::
