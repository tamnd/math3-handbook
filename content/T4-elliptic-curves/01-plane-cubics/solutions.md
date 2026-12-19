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
The nine points $[x : y : 1]$ with $x, y \in \{0, 1, 2\}$, the three points $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[2 : 1 : 0]$, and $[1 : 0 : 0]$: thirteen points, which is $(3^3 - 1)/(3 - 1)$. A line is a subspace of dimension 2 of $\mathbb{F}_3^3$, with $3^2 - 1 = 8$ nonzero vectors, two on each point, so it has 4 points. The lines correspond to the nonzero $(a, b, c)$ up to a factor, so there are 13 of them.
:::

::: solution exr:cubc-node-check
No. With $f = y^2 - x^3 - 3x^2$, $f_x = -3x(x + 2)$ and $f_y = 2y$. A singular point has $y = 0$ and $x \in \{0, -2\}$, and $f(-2, 0) = -4 \neq 0$, while $f(0, 0) = 0$. The point $O$ is nonsingular (@ex:cubc-o-flex). So $(0, 0)$ is the only singular point. There $f_2 = y^2 - 3x^2 = (y - \sqrt 3 x)(y + \sqrt 3 x)$, two factors that are not proportional, so it is a node with the tangent lines $y = \pm\sqrt 3 x$. They are not defined over $\mathbb{Q}$, but the node is. The line $y = tx$ gives $t^2x^2 = x^3 + 3x^2$, so $x = t^2 - 3$ and $y = t^3 - 3t$.
:::

::: solution exr:cubc-homogenize
Multiply each monomial by a power of $Z$ to reach degree 3: $F = Y^2Z + YZ^2 - X^3 + XZ^2$. At $Z = 0$, $F = -X^3$, so the only point at infinity is $O = [0 : 1 : 0]$. The gradient is
$$ \nabla F = (-3X^2 + Z^2,\ 2YZ + Z^2,\ Y^2 + 2YZ + 2XZ) , $$
which is $(0, 0, 1)$ at $O$. So $O$ is nonsingular with the tangent line $Z = 0$. With $p = (0, 1, 0)$ and $q = (1, 0, 0)$ we get $F(sp + tq) = F(t, s, 0) = -t^3$, so $I_O(C, T) = 3$ and $O$ is a flex.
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
The point $O$ is a flex by @ex:cubc-o-flex. At an affine point with $y_0 = 0$ the tangent is vertical and meets the curve at $O$ too, so it is not a flex. Let $y_0 \neq 0$ and $m = f'(x_0)/(2y_0)$, the slope of the tangent. Put $g(x) = f(x) - (y_0 + m(x - x_0))^2$. Then $g(x_0) = 0$ and $g'(x_0) = f'(x_0) - 2my_0 = 0$, and $g''(x_0) = f''(x_0) - 2m^2$. The point is a flex exactly when $x_0$ is at least a triple root of $g$, that is when $f''(x_0) = 2m^2 = f'(x_0)^2/(2f(x_0))$, or
$$ 2f(x_0)f''(x_0) = f'(x_0)^2 . $$
For $f = x^3 + 1$ this is $12x(x^3 + 1) = 9x^4$, so $3x(x^3 + 4) = 0$. The root $x = 0$ gives $(0, 1)$ and $(0, -1)$. The three roots of $x^3 = -4$ give $y^2 = -3$, so $y = \pm\sqrt{-3}$, six points. With $O$ there are nine flexes. The rational ones are $O$, $(0, 1)$ and $(0, -1)$.
:::

::: solution exr:cubc-node-param
Let $f = y^2 - x^3 - x^2$, so $f_x = -x(3x + 2)$ and $f_y = 2y$. A singular point has $y = 0$ and $x^2(x + 1) = 0$ and $x(3x + 2) = 0$. The value $x = -1$ fails the last equation, since $-1 \cdot (-1) = 1$. So $(0, 0)$ is the only singular point in the chart, and $O$ is nonsingular. Here $f_2 = y^2 - x^2 = (y - x)(y + x)$, and the factors are not proportional since $2 \neq 0$. So the origin is a node with the tangent lines $y = \pm x$.

The point $(t^2 - 1, t^3 - t)$ lies on the curve: $(t^3 - t)^2 = t^2(t^2 - 1)^2 = (t^2 - 1)^2\bigl((t^2 - 1) + 1\bigr)$. Let $(x, y) \neq (0, 0)$ be on the curve. Then $x \neq 0$, since $x = 0$ forces $y = 0$. Put $t = y/x$. Then $t^2 = y^2/x^2 = x + 1$, so $x = t^2 - 1$ and $y = tx = t^3 - t$. The value $t = \pm 1$ gives $(0, 0)$. Any other $t$ gives $x \neq 0$, and then $t = y/x$ is fixed by the point, so the map is one to one on $K \setminus \{1, -1\}$.
:::

::: solution exr:cubc-pq-count
The nonzero vectors of $\mathbb{F}_q^3$ are $q^3 - 1$ in number, and each point is the set of $q - 1$ nonzero multiples of one of them. So there are $(q^3 - 1)/(q - 1) = q^2 + q + 1$ points. A line is given by a nonzero $(a, b, c)$ up to a factor, so there are as many lines. A line is a subspace of dimension 2, with $q^2 - 1$ nonzero vectors, so it has $(q^2 - 1)/(q - 1) = q + 1$ points. The lines through $[p]$ are the $(a, b, c)$ with $ap_1 + bp_2 + cp_3 = 0$, a subspace of dimension 2, so there are $q + 1$ of them.
:::

::: solution exr:cubc-e4-multiples
For $P + 3P$ with $3P = (-1, -1)$ the slope is $(-1 - 0)/(-1 - 0) = 1$, so $x_3 = 1 - 0 + 1 = 2$ and $y_3 = 0 + 1 \cdot 2 = 2$. The reflection $(x, y) \mapsto (x, -y - 1)$ gives $4P = (2, -3)$; check $9 - 3 = 6 = 8 - 2$. For $P + 4P$ the slope is $-3/2$, so $x_3 = 9/4 - 2 = 1/4$ and $y_3 = (-3/2)(1/4) = -3/8$. So $5P = (1/4, 3/8 - 1) = (1/4, -5/8)$. For $2P + 2P$ with $2P = (1, 0)$ the slope of the tangent is $(3x^2 - 1)/(2y + 1) = 2$, so $x_3 = 4 - 2 = 2$ and $y_3 = 0 + 2(2 - 1) = 2$. Again $2P + 2P = (2, -3) = 4P$, as the associativity of Chapter 2 predicts.
:::

::: solution exr:cubc-chord-sequence
A program:

```go
E := cubic.Curve{A6: 17}
pts, err := E.Multiples(cubic.AffineInt(-2, 1, 3, 1), 10)
if err != nil {
    panic(err)
}
for n, P := range pts {
    fmt.Println(n+1, P, len(P.X.Denom().String()))
}
```

The first coordinates are $-2$, $8$, $19/25$, $752/529$, $174598/32761$, $-4471631/3027600$, $12870778678/76545001$, $-3705032916448/1556248765009$, $15080161077203059/1146705139411225$ and
$$ x(10P) = \frac{2621479238320017368}{21550466484219504001} . $$
The numbers of digits of the denominators are 1, 1, 2, 3, 5, 7, 8, 13, 16, 20. The growth is about quadratic: the digits are close to $n^2/5$. The denominators are the squares of 1, 1, 5, 23, 181, 1740, 8749, 1247497, 33863035 and 4642247999. Later chapters explain both facts with the height of a point. The test `TestChordSequence` of the package checks these digits and $x(10P)$.
:::

::: solution exr:cubc-singular-test-proof
For a monomial $X^iY^jZ^k$, differentiating in $X$ and then putting $Z = 1$ gives $ix^{i - 1}y^j$, the derivative in $x$ of $x^iy^j$. By linearity $F_X(x, y, 1) = f_x(x, y)$, and in the same way $F_Y(x, y, 1) = f_y(x, y)$. Also $F(a, b, 1) = f(a, b)$. Euler's identity of @lem:cubc-taylor at $p = (a, b, 1)$ gives
$$ aF_X(p) + bF_Y(p) + F_Z(p) = d\,F(p) . $$
If $f(a, b) = f_x(a, b) = f_y(a, b) = 0$, the identity gives $F_Z(p) = 0$, so $(a, b)$ is singular. The converse is clear from $F_X(p) = f_x(a, b)$, $F_Y(p) = f_y(a, b)$ and $F(p) = f(a, b)$. At a nonsingular point the tangent is $F_X(p)X + F_Y(p)Y + F_Z(p)Z = 0$ with $F_Z(p) = -aF_X(p) - bF_Y(p)$. That is $f_x(a, b)(X - aZ) + f_y(a, b)(Y - bZ) = 0$, which is the stated line in the chart $Z = 1$.
:::

::: solution exr:cubc-rational-third-proof
Let $P = [p]$ with $p \in K^3$. If $P \neq Q$, take $Q = [q]$ with $q \in K^3$. If $P = Q$, the gradient $\nabla F(p)$ lies in $K^3$ and is not 0, since $C$ is nonsingular. The vectors $v$ with $\nabla F(p) \cdot v = 0$ form a subspace of $K^3$ of dimension 2 that contains $p$, and we take $q$ in it not proportional to $p$. In both cases the line $L$ consists of the points $[sp + tq]$, and $G(s, t) = F(sp + tq)$ has its coefficients in $K$. It is not 0 by @lem:cubc-no-line, so it is homogeneous of degree 3.

The point $P$ is $[s : t] = [1 : 0]$, so $t$ divides $G$. If $P \neq Q$, then $Q = [0 : 1]$, and $s$ divides $G$ too, so $G = st\,(\alpha s + \beta t)$. If $P = Q$, the line is tangent, so $t^2$ divides $G$ and $G = t^2(\alpha s + \beta t)$. In both cases $\alpha, \beta \in K$, since dividing by $st$ or $t^2$ keeps the coefficients in $K$, and they are not both 0. The remaining factor vanishes at $[s : t] = [\beta : -\alpha]$, so $P * Q = [\beta p - \alpha q]$ has coordinates in $K$. For a Weierstrass cubic $O = [0 : 1 : 0]$ has coordinates in $K$, so $P + Q = O * (P * Q)$ does too.
:::

::: solution exr:cubc-weierstrass-smooth-proof
The homogeneous form is $F = Y^2Z - Z^3f(X/Z)$, and at $O$ its gradient is $(0, 0, 1)$ (@ex:cubc-o-flex). So $O$ is nonsingular, and the singular points lie in the chart. With $h = y^2 - f(x)$, $h_x = -f'(x)$ and $h_y = 2y$. By @thm:cubc-singular-test a point $(a, b)$ over $\overline{K}$ is singular exactly when $2b = 0$, $f(a) = b^2$ and $f'(a) = 0$. Since $2 \neq 0$ this means $b = 0$, $f(a) = 0$ and $f'(a) = 0$, and by @thm:sepn-multiple-root that is: $a$ is a multiple root of $f$. So the curve is nonsingular exactly when $f$ has no multiple root, which by @def:cgal-discriminant is $\Delta(f) \neq 0$. The formula for $x^3 + ax + b$ is in @prop:cgal-cubic-formula.

Now let $f$ be a monic cubic over $\mathbb{F}_p$, $p$ odd, with a multiple root $\alpha$. If $f = (x - \alpha)^3$, compare the coefficients of $x^2$: $-3\alpha \in \mathbb{F}_p$. For $p \neq 3$ this gives $\alpha \in \mathbb{F}_p$. For $p = 3$, $f = x^3 - \alpha^3$ with $c = \alpha^3 \in \mathbb{F}_3$, and $c^3 = c$, so $\alpha^3 = c^3$ and $\alpha = c$, since cubing is one to one in characteristic 3. Otherwise $f = (x - \alpha)^2(x - \beta)$ with $\beta \neq \alpha$, and $f' = (x - \alpha)(3x - \alpha - 2\beta)$. Its second factor does not vanish at $\alpha$, since $2\alpha - 2\beta \neq 0$, and $f'(\beta) = (\beta - \alpha)^2 \neq 0$. So the greatest common divisor of $f$ and $f'$ is $x - \alpha$. It is computed by Euclid's algorithm in $\mathbb{F}_p[x]$, so $\alpha \in \mathbb{F}_p$.
:::

::: solution exr:cubc-bezout-conic-param
Let $B(u, v) = u^{\mathsf T}Sv$, so $G(u + v) = G(u) + 2B(u, v) + G(v)$.

1. Suppose $G$ vanishes on a subspace $U$ of dimension 2. Then $2B(u, v) = 0$ for $u, v \in U$, and $B = 0$ on $U$ since $2 \neq 0$. So for each $u \in U$ the vector $Su$ lies in the set of $w$ with $w^{\mathsf T}v = 0$ for all $v \in U$, a subspace of dimension 1. But $S$ is invertible and maps $U$ onto a subspace of dimension 2. This is a contradiction.
2. Put $a = G(v)$ and $b = -2B(p_0, v)$. Then $G(ap_0 + bv) = 2abB(p_0, v) + b^2G(v) = b\,(2aB(p_0, v) + bG(v)) = b\,(2G(v)B(p_0, v) - 2B(p_0, v)G(v)) = 0$. If $b \neq 0$, then $\varphi = ap_0 + bv \neq 0$, since $v \in W$ is not a multiple of $p_0$. If $b = 0$, then $\varphi = G(v)p_0$, and $G(v) \neq 0$: otherwise $G(\alpha p_0 + \beta v) = 2\alpha\beta B(p_0, v) + \beta^2G(v) = 0$ for all $\alpha$, $\beta$, and the line through $[p_0]$ and $[v]$ would lie in $Q$, against part 1.
3. The proof of part 2 shows that $[\varphi(v)] = [p_0]$ exactly when $B(p_0, v) = 0$. The linear form $B(p_0, \cdot)$ is not 0 on $W$: it vanishes at $p_0$, since $G(p_0) = 0$, and if it vanished on $W$ too it would vanish on $K^3$, so $Sp_0 = 0$. So exactly one point $[v]$ of $W$ goes to $[p_0]$. Let $R \neq [p_0]$ be a point of $Q$. The plane spanned by $p_0$ and $R$ meets $W$ in a subspace of dimension 1, spanned by some $v$, since $p_0 \notin W$. The line through $[p_0]$ and $[v]$ contains $R$. On this line $G(ap_0 + bv) = b(2aB(p_0, v) + bG(v))$ has the root $[1 : 0]$ for $[p_0]$ and one more root, which is $[\varphi(v)]$, and it must be $R$. If also $[\varphi(v')] = R$ with $v' \in W$, the line through $[p_0]$ and $[v']$ contains $R$, so it is the same line, and it meets $W$ only in $[v]$. So the map is a bijection.
:::

::: solution exr:cubc-nine-flexes
1. On the line $Y = 0$ take $p = (0, 0, 1)$ and $q = (1, 0, 0)$. Then $F(t, 0, s) = a\,st^2 + et^3$ for the coefficient $e$ of $X^3$ in $F_3$, so $I_R(C, T) \geq 3$ exactly when $a = 0$; the line is not in $C$ by @lem:cubc-no-line. For $H$ write $F = YZ^2 + (aX^2 + bXY + cY^2)Z + F_3(X, Y)$. At $(0, 0, 1)$ the second derivatives are $F_{XX} = 2a$, $F_{XY} = b$, $F_{YY} = 2c$, $F_{XZ} = 0$, $F_{YZ} = 2$ and $F_{ZZ} = 0$, so
$$ H(R) = \det\begin{pmatrix} 2a & b & 0 \\ b & 2c & 2 \\ 0 & 2 & 0 \end{pmatrix} = -8a . $$
2. The chain rule for polynomials gives $\operatorname{Hess}(F \circ A)(v) = A^{\mathsf T}\operatorname{Hess}(F)(Av)A$, and taking determinants gives the formula. Flexes and intersection multiplicities are kept by an invertible change of coordinates. A projective change of coordinates moves any point of $C$ to $[0 : 0 : 1]$ and its tangent line to $Y = 0$. Then the equation has the form of part 1, since $f(0, 0) = 0$ and the linear part of $f$ is a multiple of $y$, which we scale to $y$. So $R$ is a flex exactly when $H(R) = 0$, for every point $R$ of $C$.
3. First, not every point of $C$ is a flex. In the coordinates of part 1, $f_y(0, 0) = 1$, so near the origin the complex points of $C$ form a graph $y = \phi(x)$ of a function given by a power series. At a point $(x_0, \phi(x_0))$ the tangent is $y = \ell(x)$, and $f(x, \ell(x))$ vanishes at $x_0$ to the same order as $\ell(x) - \phi(x)$, which is at least 3 exactly when $\phi''(x_0) = 0$. If every point were a flex, $\phi'' = 0$ near 0, so $\phi$ is linear there, and infinitely many points of $C$ lie on one line. By @thm:cubc-line-cubic the line is contained in $C$, against @lem:cubc-no-line.

So $H$ is not 0 and does not vanish on all of $C$. The cubic $F$ is irreducible, since a factorization of a cubic has a factor of degree 1, excluded by @lem:cubc-no-line. So $C$ and the curve $H = 0$ have no common component. By Bézout's theorem they meet in 9 points counted with multiplicity, so at most 9 points of $C$ are flexes. The curve $y^2 = x^3 + 1$ has exactly nine (@exr:cubc-flexes-e2).
:::

::: solution exr:cubc-newton
1. Three distinct real roots $\alpha_1 < \alpha_2 < \alpha_3$: the curve is an oval over $[\alpha_1, \alpha_2]$ and an unbounded branch over $[\alpha_3, \infty)$, as $y^2 = x^3 - x$. One real root: one unbounded branch, as $y^2 = x^3 + 1$. A double root $\alpha$ above a simple root $\gamma$, $f = (x - \alpha)^2(x - \gamma)$ with $\gamma < \alpha$: a loop over $[\gamma, \alpha]$ that crosses itself at $(\alpha, 0)$, as the node $y^2 = x^3 + x^2$. A double root $\alpha$ below a simple root $\gamma$: near $\alpha$, $f < 0$ except at $\alpha$, so $(\alpha, 0)$ is an isolated point, and an unbounded branch lies over $[\gamma, \infty)$, as $y^2 = x^2(x - 1)$. A triple root: the cusp $y^2 = (x - \alpha)^3$. These are Newton's five divergent parabolas: with an oval, pure, nodated, punctate and cuspidate.
2. The first two are nonsingular by @prop:cubc-weierstrass-smooth, and the last three are singular at $(\alpha, 0)$. The nodated one has a node with two real tangents. The punctate one has the isolated point. With $u = x - \alpha$ near it, $f_2 = y^2 - (\alpha - \gamma)u^2$ with $\alpha - \gamma < 0$, which is $(y - iku)(y + iku)$ with $k = \sqrt{\gamma - \alpha}$. The two factors are not proportional over $\mathbb{C}$, so the point is a node with two complex tangent lines. The cuspidate one has $f_2 = y^2$, a cusp.
:::

::: solution exr:cubc-fermat-tangent
1. The slope of the tangent is $\lambda = 3x^2/(2y)$, and $x' = \lambda^2 - 2x$ by @sec:cubc-chord-tangent. Using $y^2 = x^3 + c$,
$$ x' = \frac{9x^4 - 8xy^2}{4y^2} = \frac{9x^4 - 8x^4 - 8cx}{4y^2} = \frac{x^4 - 8cx}{4y^2} . $$
2. For $(3, 5)$: $x' = (81 + 48)/100 = 129/100$. For $(129/100, 383/1000)$: $x^4 + 16x = 276\,922\,881/10^8 + 2064/100 = 2\,340\,922\,881/10^8$ and $4y^2 = 586\,756/10^6$, so $x' = 2\,340\,922\,881/58\,675\,600$.
3. Since $v(x^3) = -6k < 1 = v(-2)$, $v(y^2) = v(x^3 - 2) = -6k$ and $v(y) = -3k$. In the numerator $v(x^4) = -8k < 4 - 2k = v(16x)$, so $v(x^4 + 16x) = -8k$. The denominator has $v(4y^2) = 2 - 6k$. So $v(x') = -8k - 2 + 6k = -2k - 2$. Starting from $x = 129/100$, with $k = 1$, the exponents are $-2, -4, -6, \ldots$, all different, so the points are all different. Each new point has $y \neq 0$, so the tangent can be taken again. The curve $y^2 = x^3 - 2$ has infinitely many rational points.
:::
