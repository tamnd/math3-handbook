---
title: Solutions
---

## Check yourself

::: answer chk:cubc-examples
1. With $t = 3$, $x = (1 - 9)/(1 + 9) = -4/5$ and $y = 3(-4/5 + 1) = 3/5$. The point is $(-4/5, 3/5)$.
2. The line is $y = x + 1$, and $x^3 + 1 - (x + 1)^2 = x^3 - x^2 - 2x = x(x - 2)(x + 1)$. The third point is $(-1, 0)$.
3. The three roots of $x^3 + (a - m^2)x^2 + \cdots$ add up to $m^2 - a$, so $x_3 = m^2 - a - x_1 - x_2$.
:::

::: answer chk:cubc-projective
1. $[2 : 4 : 6] = [1 : 2 : 3] = [1/3 : 2/3 : 1]$, by the factors 2 and 3. The point $[-1 : -2 : 3]$ is different: a factor $-1$ would make the last coordinate $-3$.
2. Here $a = 2$ and $b = -3$, so the point at infinity is $[b : -a : 0] = [-3 : -2 : 0] = [3 : 2 : 0]$. The lines $X - Y = 0$ and $X - Y + Z = 0$ meet where $Z = 0$ and $X = Y$, at $[1 : 1 : 0]$.
3. $Y^2Z = X^3 - XZ^2$. At $Z = 0$ it says $X^3 = 0$, so the only point at infinity is $O = [0 : 1 : 0]$.
:::

::: answer chk:cubc-intersection
1. $x^3 - x = x(x - 1)(x + 1)$ has three simple roots, so the multiplicity is 1 at each of $(0, 0)$, $(1, 0)$ and $(-1, 0)$. The total is 3, and the line meets the curve at no point at infinity.
2. $F = Y^2Z - X^3 - Z^3$ has $\nabla F = (-3X^2, 2YZ, Y^2 - 3Z^2)$, which is $(-12, 6, 6)$ at $(2, 3, 1)$. The tangent is $-12X + 6Y + 6Z = 0$, that is $y = 2x - 1$.
3. With $f = y^2 + y - x^3 + x$, $f_x = 1$ and $f_y = 1$ at $(0, 0)$, so the tangent is $y = -x$. Substituting gives $x^2 - x - x^3 + x = x^2(1 - x)$. The multiplicity at $(0, 0)$ is 2, so it is not a flex, and the tangent meets the curve again at $(1, -1)$.
:::

::: answer chk:cubc-singular
1. Here $f(x) = x^3 - 3x + 2 = (x - 1)^2(x + 2)$. A singular point has $y = 0$ and $f(x) = f'(x) = 0$, so it is $(1, 0)$. With $x = 1 + u$ the equation becomes $y^2 = u^3 + 3u^2$, so $f_2 = y^2 - 3u^2 = (y - \sqrt 3 u)(y + \sqrt 3 u)$. The point is a node, with the tangent lines $y = \pm\sqrt 3 (x - 1)$.
2. $\Delta(x^3 - x) = 4$. For odd $p$ it is not 0 in $\mathbb{F}_p$, so the curve is nonsingular by @prop:cubc-weierstrass-smooth. For $p = 2$ it is singular, at $(1, 0)$, by @pit:cubc-char-two. So only $p = 2$.
3. Over $\mathbb{F}_2$, $f_y = 2y = 0$ and $f_x = -3x^2 = x^2$, so $x = 0$. Then $f = y^2 - 1 = 0$ gives $y = 1$. The point $(0, 1)$ is singular.
:::

::: answer chk:cubc-chord-tangent
1. The slope is $(3 - 1)/(2 - 0) = 1$, so $x_3 = 1 - 0 - 2 = -1$ and $y_3 = 1 + 1 \cdot (-1 - 0) = 0$. So $(0, 1) * (2, 3) = (-1, 0)$, and $(0, 1) + (2, 3) = (-1, 0)$, its own reflection.
2. The tangent at $(0, 0)$ is vertical, since $y = 0$ there, so $(0, 0) + (0, 0) = O$. The line through $(1, 0)$ and $(-1, 0)$ is $y = 0$, with third point $(0, 0)$. So $(1, 0) + (-1, 0) = O * (0, 0) = (0, 0)$.
3. The line meets the curve at least twice at $P$ and at least once at $Q$. That is three points with multiplicity, all of them, so the third point after $P$ and $Q$ is $P$.
:::

::: answer chk:cubc-rational
1. $t = y/x = 6/3 = 2$. For $t = 3$ the point is $(9 - 1, 27 - 3) = (8, 24)$; check $24^2 = 576 = 512 + 64$.
2. $(-3)^3 - 36 \cdot (-3) = -27 + 108 = 81 = 9^2$. The three numbers are $(9 - 36)/9 = -3$, $-36/9 = -4$ and $45/9 = 5$. The triangle with sides 3, 4, 5 has area 6.
3. Write $\varphi = g/h$. For each value $c$, the equation $\varphi(t) = c$ says $g(t) - ch(t) = 0$, a nonzero polynomial, with at most $\max(\deg g, \deg h)$ roots. So each value is taken at finitely many $t$. The rationals $t$ that are not roots of $h$ are infinite in number, so they give infinitely many values.
:::

::: answer chk:cubc-link-g2
1. The points are $[1 : 1 : 0]$, $[1 : 0 : 1]$ and $[0 : 1 : 1]$. In $\mathbb{F}_2^3$, $(1, 1, 0) + (1, 0, 1) = (0, 1, 1)$.
2. $Y^3 - XZ^2$ becomes $s^3t^3 - s^2t^4 = s^2t^3(s - t)$, of degree 6. The root $s = 0$ has multiplicity 2 and gives $[0 : 0 : 1]$. The root $t = 0$ has multiplicity 3 and gives $[1 : 0 : 0]$. The root $s = t$ gives $[1 : 1 : 1]$. The total is $2 + 3 + 1 = 6$.
:::

## Exercises

::: solution exr:cubc-third-point
The slope is $(1 - 0)/(0 - (-1)) = 1$, so $x_3 = 1 - (-1) - 0 = 2$ and $y_3 = 0 + 1 \cdot (2 + 1) = 3$. The third point is $(2, 3)$, and $3^2 = 9 = 2^3 + 1$. The sum is its reflection, $(-1, 0) + (0, 1) = (2, -3)$.
:::

::: solution exr:cubc-p2-f3
The nine points $[x : y : 1]$, the points $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[2 : 1 : 0]$ and $[1 : 0 : 0]$: thirteen points. A line has $3^2 - 1 = 8$ nonzero vectors, two on each point, so 4 points. The lines are the nonzero $(a, b, c)$ up to a factor, so there are 13.
:::

::: solution exr:cubc-node-check
No. With $f = y^2 - x^3 - 3x^2$, $f_x = -3x(x + 2)$ and $f_y = 2y$. A singular point has $y = 0$ and $x \in \{0, -2\}$, and $f(-2, 0) = -4 \neq 0$. So $(0, 0)$ is the only one, and $f_2 = y^2 - 3x^2 = (y - \sqrt 3 x)(y + \sqrt 3 x)$ makes it a node with the tangents $y = \pm\sqrt 3 x$, not defined over $\mathbb{Q}$. The line $y = tx$ gives $t^2x^2 = x^3 + 3x^2$, so $x = t^2 - 3$ and $y = t^3 - 3t$.
:::

::: solution exr:cubc-homogenize
Multiply each monomial by a power of $Z$ to reach degree 3: $F = Y^2Z + YZ^2 - X^3 + XZ^2$. At $Z = 0$, $F = -X^3$, so the only point at infinity is $O = [0 : 1 : 0]$. The gradient is $\nabla F = (-3X^2 + Z^2,\ 2YZ + Z^2,\ Y^2 + 2YZ + 2XZ)$, which is $(0, 0, 1)$ at $O$. So $O$ is nonsingular with the tangent line $Z = 0$. With $p = (0, 1, 0)$ and $q = (1, 0, 0)$ we get $F(sp + tq) = F(t, s, 0) = -t^3$, so $I_O(C, T) = 3$ and $O$ is a flex.
:::

::: solution exr:cubc-lean-point
The lemma turns the goal into $5^2 + 0 \cdot 3 \cdot 5 + 0 \cdot 5 = 3^3 + 0 \cdot 3^2 + 0 \cdot 3 + (-2)$, and `norm_num` checks $25 = 25$.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic

/-- The curve y^2 = x^3 - 2 over ℚ, with a₆ = -2. -/
def E : WeierstrassCurve ℚ := ⟨0, 0, 0, 0, -2⟩

example : E.toAffine.Equation 3 5 := by
  rw [WeierstrassCurve.Affine.equation_iff]
  simp only [E]
  norm_num
```
:::

::: solution exr:cubc-tangent-17
The slope is $3x^2/(2y) = 3/8$ at $(-1, 4)$, so the tangent is $y = 4 + 3(x + 1)/8$. Then $x_3 = 9/64 + 2 = 137/64$ and
$$ y_3 = 4 + \frac 38\left(\frac{137}{64} + 1\right) = 4 + \frac{603}{512} = \frac{2651}{512} . $$
Check: $(2651/512)^2 = 7\,027\,801/262\,144$ and $(137/64)^3 + 17 = 2\,571\,353/262\,144 + 4\,456\,448/262\,144$, the same. So $2 \cdot (-1, 4) = (137/64, -2651/512)$.
:::

::: solution exr:cubc-flexes-e2
The point $O$ is a flex, and a point with $y_0 = 0$ is not, since its vertical tangent meets $O$. Let $y_0 \neq 0$ and $m = f'(x_0)/(2y_0)$. Then $g(x) = f(x) - (y_0 + m(x - x_0))^2$ has $g(x_0) = g'(x_0) = 0$ and $g''(x_0) = f''(x_0) - 2m^2$. So the point is a flex exactly when $2f(x_0)f''(x_0) = f'(x_0)^2$. For $f = x^3 + 1$ this is $12x(x^3 + 1) = 9x^4$, so $3x(x^3 + 4) = 0$. The root $x = 0$ gives $(0, 1)$ and $(0, -1)$. The three roots of $x^3 = -4$ give $y^2 = -3$, so $y = \pm\sqrt{-3}$, six points. With $O$ there are nine flexes. The rational ones are $O$, $(0, 1)$ and $(0, -1)$.
:::

::: solution exr:cubc-node-param
With $f = y^2 - x^3 - x^2$, a singular point has $y = 0$, $x^2(x + 1) = 0$ and $x(3x + 2) = 0$, so it is $(0, 0)$. There $f_2 = y^2 - x^2 = (y - x)(y + x)$, with factors not proportional since $2 \neq 0$: a node with tangents $y = \pm x$. The point $(t^2 - 1, t^3 - t)$ lies on the curve, since $(t^3 - t)^2 = (t^2 - 1)^2t^2$. For $(x, y) \neq (0, 0)$ on the curve, $x \neq 0$, and $t = y/x$ has $t^2 = x + 1$, so $x = t^2 - 1$ and $y = t^3 - t$. The values $t = \pm 1$ give $(0, 0)$, and any other $t$ is fixed by its point as $y/x$.
:::

::: solution exr:cubc-pq-count
The nonzero vectors of $\mathbb{F}_q^3$ are $q^3 - 1$ in number, and each point is the set of $q - 1$ nonzero multiples of one of them. So there are $(q^3 - 1)/(q - 1) = q^2 + q + 1$ points. A line is given by a nonzero $(a, b, c)$ up to a factor, so there are as many lines. A line is a subspace of dimension 2, with $q^2 - 1$ nonzero vectors, so it has $(q^2 - 1)/(q - 1) = q + 1$ points. Dually, $q + 1$ lines pass through each point.
:::

::: solution exr:cubc-e4-multiples
For $P + 3P$ with $3P = (-1, -1)$ the slope is $(-1 - 0)/(-1 - 0) = 1$, so $x_3 = 1 - 0 + 1 = 2$ and $y_3 = 0 + 1 \cdot 2 = 2$. The reflection $(x, y) \mapsto (x, -y - 1)$ gives $4P = (2, -3)$; check $9 - 3 = 6 = 8 - 2$. For $P + 4P$ the slope is $-3/2$, so $x_3 = 9/4 - 2 = 1/4$ and $y_3 = (-3/2)(1/4) = -3/8$. So $5P = (1/4, 3/8 - 1) = (1/4, -5/8)$. For $2P + 2P$ the tangent at $(1, 0)$ has slope $(3x^2 - 1)/(2y + 1) = 2$, giving $(2, 2)$ and again $4P = (2, -3)$.
:::

::: solution exr:cubc-chord-sequence
Call `Multiples` of the package on $(-2, 3)$ with $n = 10$. The first coordinates are $-2$, $8$, $19/25$, $752/529$, $174598/32761$, $-4471631/3027600$, $12870778678/76545001$, $-3705032916448/1556248765009$, $15080161077203059/1146705139411225$ and
$$ x(10P) = \frac{2621479238320017368}{21550466484219504001} . $$
The numbers of digits of the denominators are 1, 1, 2, 3, 5, 7, 8, 13, 16, 20. The growth is about quadratic, and the denominators are squares. Chapter 4 explains both with the height of a point. The test `TestChordSequence` checks these digits and $x(10P)$.
:::

::: solution exr:cubc-singular-test-proof
For a monomial $X^iY^jZ^k$, differentiating in $X$ and then putting $Z = 1$ gives $ix^{i - 1}y^j$, the derivative in $x$ of $x^iy^j$. By linearity $F_X(x, y, 1) = f_x(x, y)$, and in the same way $F_Y(x, y, 1) = f_y(x, y)$. Also $F(a, b, 1) = f(a, b)$. Euler's identity of @lem:cubc-taylor at $p = (a, b, 1)$ gives $aF_X(p) + bF_Y(p) + F_Z(p) = d\,F(p)$. So $f = f_x = f_y = 0$ at $(a, b)$ gives $F_Z(p) = 0$, and the converse is clear. At a nonsingular point $F_Z(p) = -aF_X(p) - bF_Y(p)$, so the tangent is $f_x(a, b)(X - aZ) + f_y(a, b)(Y - bZ) = 0$.
:::

::: solution exr:cubc-rational-third-proof
Let $P = [p]$ with $p \in K^3$. If $P \neq Q$, take $Q = [q]$ with $q \in K^3$. If $P = Q$, take $q \in K^3$ not proportional to $p$ with $\nabla F(p) \cdot q = 0$, possible since $\nabla F(p) \in K^3$ is not 0. Then $G(s, t) = F(sp + tq)$ has coefficients in $K$, and is a nonzero cubic form by @lem:cubc-no-line. If $P \neq Q$, then $G = st\,(\alpha s + \beta t)$; if $P = Q$, then $G = t^2(\alpha s + \beta t)$. Dividing keeps the coefficients in $K$, so $\alpha, \beta \in K$, not both 0. The remaining factor vanishes at $[s : t] = [\beta : -\alpha]$, so $P * Q = [\beta p - \alpha q]$ has coordinates in $K$. For a Weierstrass cubic $O = [0 : 1 : 0]$ has coordinates in $K$, so $P + Q = O * (P * Q)$ does too.
:::

::: solution exr:cubc-weierstrass-smooth-proof
The point $O$ is nonsingular (@ex:cubc-o-flex). By @thm:cubc-singular-test with $h = y^2 - f(x)$, a point $(a, b)$ is singular exactly when $2b = 0$, $f(a) = b^2$ and $f'(a) = 0$. Since $2 \neq 0$ this says $b = 0$ and $a$ is a multiple root of $f$ (@thm:sepn-multiple-root), excluded exactly when $\Delta(f) \neq 0$.

Now let $f$ over $\mathbb{F}_p$, $p$ odd, have a multiple root $\alpha$. If $f = (x - \alpha)^3$ and $p \neq 3$, then $-3\alpha \in \mathbb{F}_p$ gives $\alpha \in \mathbb{F}_p$. For $p = 3$, $\alpha^3 = c \in \mathbb{F}_3$ and $c^3 = c$, so $\alpha = c$, since cubing is one to one. Otherwise $f = (x - \alpha)^2(x - \beta)$ with $\beta \neq \alpha$, and $\gcd(f, f') = x - \alpha$, computed by Euclid's algorithm in $\mathbb{F}_p[x]$, so $\alpha \in \mathbb{F}_p$.
:::

::: solution exr:cubc-bezout-conic-param
Let $B(u, v) = u^{\mathsf T}Sv$, so $G(u + v) = G(u) + 2B(u, v) + G(v)$.

1. If $G = 0$ on a plane $U$, then $B = 0$ on $U$, since $2 \neq 0$. So $S$ maps $U$ into the vectors orthogonal to $U$, of dimension 1, against $S$ invertible.
2. Put $a = G(v)$ and $b = -2B(p_0, v)$. Then $G(ap_0 + bv) = 2abB(p_0, v) + b^2G(v) = b\,(2aB(p_0, v) + bG(v)) = b\,(2G(v)B(p_0, v) - 2B(p_0, v)G(v)) = 0$. If $b \neq 0$, then $\varphi \neq 0$, since $v \notin Kp_0$. If $b = 0$ and $G(v) = 0$, the line through $[p_0]$ and $[v]$ would lie in $Q$, against part 1.
3. $[\varphi(v)] = [p_0]$ exactly when $B(p_0, v) = 0$, which happens at one point $[v]$ of $W$, since $Sp_0 \neq 0$. A point $R \neq [p_0]$ of $Q$ lies on exactly one line through $[p_0]$, which meets $W$ in one point $[v]$. The two roots of $b(2aB(p_0, v) + bG(v))$ on that line are $[p_0]$ and $[\varphi(v)]$, so $[\varphi(v)] = R$, and the map is a bijection.
:::

::: solution exr:cubc-nine-flexes
1. On the line $Y = 0$ take $p = (0, 0, 1)$ and $q = (1, 0, 0)$. Then $F(t, 0, s) = a\,st^2 + et^3$ for the coefficient $e$ of $X^3$ in $F_3$, so $I_R(C, T) \geq 3$ exactly when $a = 0$; the line is not in $C$ by @lem:cubc-no-line. For $H$ write $F = YZ^2 + (aX^2 + bXY + cY^2)Z + F_3(X, Y)$. At $(0, 0, 1)$ the second derivatives are $F_{XX} = 2a$, $F_{XY} = b$, $F_{YY} = 2c$, $F_{XZ} = 0$, $F_{YZ} = 2$ and $F_{ZZ} = 0$, so
$$ H(R) = \det\begin{pmatrix} 2a & b & 0 \\ b & 2c & 2 \\ 0 & 2 & 0 \end{pmatrix} = -8a . $$
2. The chain rule for polynomials gives $\operatorname{Hess}(F \circ A)(v) = A^{\mathsf T}\operatorname{Hess}(F)(Av)A$, and taking determinants gives the formula. A change of coordinates keeps flexes and moves any point of $C$ to $[0 : 0 : 1]$ with tangent $Y = 0$, the form of part 1. So $R$ is a flex exactly when $H(R) = 0$.
3. Near the origin of part 1, $f_y = 1$, so the complex points of $C$ form a graph $y = \phi(x)$ of a power series, and a point is a flex exactly when $\phi'' = 0$ there. If every point were a flex, $\phi$ would be linear, and a line would lie in $C$, against @lem:cubc-no-line. So $H$ does not vanish on all of $C$, and $F$ is irreducible by the same lemma. By Bézout's theorem $C$ and $H = 0$ meet in 9 points counted with multiplicity, so $C$ has at most 9 flexes. The curve $y^2 = x^3 + 1$ has exactly nine (@exr:cubc-flexes-e2).
:::

::: solution exr:cubc-newton
1. Three real roots: an oval and an unbounded branch, as $y^2 = x^3 - x$. One real root: one branch, as $y^2 = x^3 + 1$. A double root $\alpha$ above a simple root $\gamma$: a loop crossing itself at $(\alpha, 0)$, as $y^2 = x^3 + x^2$. A double root below a simple root: an isolated point $(\alpha, 0)$ and a branch, as $y^2 = x^2(x - 1)$. A triple root: the cusp $y^2 = (x - \alpha)^3$. These are Newton's five divergent parabolas: with an oval, pure, nodated, punctate and cuspidate.
2. The first two are nonsingular (@prop:cubc-weierstrass-smooth), the last three singular at $(\alpha, 0)$. The nodated one has a node with real tangents. The punctate one has $f_2 = y^2 + ku^2$ with $u = x - \alpha$ and $k = \gamma - \alpha > 0$: a node with two complex tangents. The cuspidate one has $f_2 = y^2$, a cusp.
:::

::: solution exr:cubc-fermat-tangent
1. The slope of the tangent is $\lambda = 3x^2/(2y)$, and $x' = \lambda^2 - 2x$ by @sec:cubc-chord-tangent. Using $y^2 = x^3 + c$,
$$ x' = \frac{9x^4 - 8xy^2}{4y^2} = \frac{9x^4 - 8x^4 - 8cx}{4y^2} = \frac{x^4 - 8cx}{4y^2} . $$
2. For $(3, 5)$: $x' = (81 + 48)/100 = 129/100$. For $(129/100, 383/1000)$: $x^4 + 16x = 276\,922\,881/10^8 + 2064/100 = 2\,340\,922\,881/10^8$ and $4y^2 = 586\,756/10^6$, so $x' = 2\,340\,922\,881/58\,675\,600$.
3. Since $v(x^3) = -6k < 1 = v(-2)$, $v(y^2) = v(x^3 - 2) = -6k$ and $v(y) = -3k$. In the numerator $v(x^4) = -8k < 4 - 2k = v(16x)$, so $v(x^4 + 16x) = -8k$. The denominator has $v(4y^2) = 2 - 6k$. So $v(x') = -8k - 2 + 6k = -2k - 2$. Starting from $x = 129/100$, with $k = 1$, the exponents are $-2, -4, -6, \ldots$, all different, so the points are all different. Each has $y \neq 0$, so the tangent can be taken again, and $y^2 = x^3 - 2$ has infinitely many rational points.
:::
