---
title: The formulas
---

The third point of a line comes from the sum of the roots of a cubic, so the coordinates of $P + Q$ use only the four field operations.

## The short form

Let $P_1 = (x_1, y_1)$ and $P_2 = (x_2, y_2)$ lie on $y^2 = x^3 + ax + b$, with $P_2 \neq -P_1$. Then the line through them is $y = \lambda x + \nu$ with
$$ \lambda = \frac{y_2 - y_1}{x_2 - x_1} \quad (x_1 \neq x_2), \qquad \lambda = \frac{3x_1^2 + a}{2y_1} \quad (P_1 = P_2) , $$
the second by implicit differentiation, and $\nu = y_1 - \lambda x_1$. Put the line into the equation. The cubic $x^3 + ax + b - (\lambda x + \nu)^2 = x^3 - \lambda^2 x^2 + \dots$ has the roots $x_1$, $x_2$ and the $x$-coordinate $x_3$ of the third point, and their sum is $\lambda^2$. The third point is $(x_3, \lambda x_3 + \nu)$, and the sum is its reflection:
$$ x_3 = \lambda^2 - x_1 - x_2 , \qquad y_3 = -(\lambda x_3 + \nu) = \lambda(x_1 - x_3) - y_1 . $$ {#eq:glaw-short-add}
When $P_1 = P_2$ the root $x_1$ is double, and $x_3 = \lambda^2 - 2x_1$.

::: example ex:glaw-three-p (The point 3P on the curve y^2 = x^3 - 2)
On $y^2 = x^3 - 2$, let $P = (3, 5)$ and $2P = (129/100, -383/1000)$, as in the opening of the chapter. The chord through them has slope
$$ \lambda = \frac{-383/1000 - 5}{129/100 - 3} = \frac{-5383/1000}{-171/100} = \frac{5383}{1710} , $$
and $\nu = 5 - 3\lambda = -2533/570$. Then @eq:glaw-short-add gives
$$ 3P = \left( \frac{164323}{29241}, \ -\frac{66234835}{5000211} \right) . $$
The denominators are $29241 = 171^2$ and $5000211 = 171^3$. The numerators grow fast, and Chapter 4 measures this growth with the height.
:::

## The long form

In characteristic 2 the curve $y^2 = x^3 + ax + b$ is always singular, and in characteristic 2 or 3 we need more terms. The long form, which @sec:glaw-weierstrass studies, is
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 . $$ {#eq:glaw-long}
With $x$ of weight 2 and $y$ of weight 3, the coefficient $a_i$ has weight $i$. The curve of conductor 37, $y^2 + y = x^3 - x$, has $a_3 = 1$, $a_4 = -1$ and the other coefficients 0.

The group law is defined as before, and the lines through $O$ are again the vertical lines. A vertical line $x = x_1$ meets the curve at the two roots of $y^2 + (a_1x_1 + a_3)y - (x_1^3 + a_2x_1^2 + a_4x_1 + a_6)$. Their sum is $-a_1x_1 - a_3$, so the reflection becomes $(x, y) \mapsto (x, -y - a_1x - a_3)$.

::: proposition prop:glaw-formulas (The addition formulas)
Let $E$ be the nonsingular curve @eq:glaw-long over $K$, and let $P_1 = (x_1, y_1)$ and $P_2 = (x_2, y_2)$ be points of $E(K)$.

1. $-P_1 = (x_1, -y_1 - a_1x_1 - a_3)$.
2. If $x_1 = x_2$ and $y_1 + y_2 + a_1x_2 + a_3 = 0$, then $P_1 + P_2 = O$.
3. Otherwise put
$$ \lambda = \frac{y_2 - y_1}{x_2 - x_1} , \quad \nu = \frac{y_1x_2 - y_2x_1}{x_2 - x_1} \quad \text{if } x_1 \neq x_2 , $$
$$ \lambda = \frac{3x_1^2 + 2a_2x_1 + a_4 - a_1y_1}{2y_1 + a_1x_1 + a_3} , \quad \nu = \frac{-x_1^3 + a_4x_1 + 2a_6 - a_3y_1}{2y_1 + a_1x_1 + a_3} \quad \text{if } x_1 = x_2 . $$
Then $P_1 + P_2 = (x_3, y_3)$ with
$$ x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2 , \qquad y_3 = -(\lambda + a_1)x_3 - \nu - a_3 . $$
:::

::: proof
Part 1 is the computation above, and part 2 follows from it.

For part 3 with $x_1 \neq x_2$, the line $y = \lambda x + \nu$ passes through $P_1$ and $P_2$. If $x_1 = x_2$, then $P_2 = P_1$ by part 2, and $2y_1 + a_1x_1 + a_3 \neq 0$. With $F$ the difference of the two sides of @eq:glaw-long, the tangent at $P_1$ has the slope $-F_x/F_y$, which is the $\lambda$ of the statement. The equation of the curve turns $y_1 - \lambda x_1$ into the $\nu$ of the statement.

In both cases put $y = \lambda x + \nu$ into $F$. The result is $-x^3 + (\lambda^2 + a_1\lambda - a_2)x^2 + \dots$, with roots $x_1$, $x_2$ and $x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$, and $P_1 * P_2 = (x_3, \lambda x_3 + \nu)$. By part 1 its reflection is $(x_3, -\lambda x_3 - \nu - a_1x_3 - a_3)$, which is $P_1 + P_2$.
:::

For $a_1 = a_2 = a_3 = 0$, $a_4 = a$ and $a_6 = b$, the proposition gives back @eq:glaw-short-add.

::: example ex:glaw-37a-multiples (The first multiples on the curve of conductor 37)
On $y^2 + y = x^3 - x$ let $P = (0, 0)$. The tangent at $P$ has $\lambda = -1$ and $\nu = 0$, so $x_3 = 1$ and $y_3 = 1 - 0 - 1 = 0$, and $2P = (1, 0)$. The chord through $P$ and $2P$ is $y = 0$, so $x_3 = -1$ and $y_3 = -1$, and $3P = (-1, -1)$. @exr:glaw-37a-multiples continues to $6P = (6, 14)$.
:::

Over $\mathbb{F}_2$ the curve $y^2 + y = x^3$ is nonsingular, and its points $O$, $(0, 0)$, $(0, 1)$ form a cyclic group of order 3.

## The algorithm

The proposition is an algorithm with one inverse in $K$.

::: algorithm alg:glaw-add (Addition on the long form)
Input: the coefficients $a_1, \dots, a_6$ and two points $P_1, P_2$ of $E(K)$.
1. if $P_1 = O$: return $P_2$; if $P_2 = O$: return $P_1$
2. if $x_1 = x_2$ and $y_2 = -y_1 - a_1x_1 - a_3$: return $O$
3. if $x_1 = x_2$: $\lambda, \nu \gets$ the tangent values of @prop:glaw-formulas
4. else: $\lambda, \nu \gets$ the chord values
5. $x_3 \gets \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$
6. $y_3 \gets -(\lambda + a_1)x_3 - \nu - a_3$
7. return $(x_3, y_3)$
:::

The package `ellcurve` runs it over $\mathbb{Q}$ with exact fractions and over $\mathbb{F}_p$. Over $\mathbb{Z}/n\mathbb{Z}$ with $n$ composite the inverse can fail and reveal a factor of $n$, which Chapter 7 turns into Lenstra's method.

```go file=examples/T4/ellcurve/ellcurve.go region=add
var num, den, nu E // the line through P and Q is y = (num x + nu)/den
if f.Equal(P.X, Q.X) {
    if f.Equal(Q.Y, c.Neg(P).Y) {
        return c.O(), nil // Q = -P: the line is vertical
    }
    // Q = P: the tangent, of slope (3x^2 + 2a2 x + a4 - a1 y)/(2y + a1 x + a3)
    x, y := P.X, P.Y
    xx := f.Mul(x, x)
    num = f.Add(f.Mul(f.Int(3), xx), f.Mul(f.Int(2), f.Mul(c.A2, x)))
    num = f.Sub(f.Add(num, c.A4), f.Mul(c.A1, y))
    den = f.Add(f.Add(f.Mul(f.Int(2), y), f.Mul(c.A1, x)), c.A3)
    nu = f.Add(f.Neg(f.Mul(xx, x)), f.Mul(c.A4, x))
    nu = f.Sub(f.Add(nu, f.Mul(f.Int(2), c.A6)), f.Mul(c.A3, y))
} else {
    // the chord, of slope (y2 - y1)/(x2 - x1)
    num = f.Sub(Q.Y, P.Y)
    den = f.Sub(Q.X, P.X)
    nu = f.Sub(f.Mul(P.Y, Q.X), f.Mul(Q.Y, P.X))
}
inv, err := f.Inv(den)
if err != nil {
    return c.O(), err
}
lam := f.Mul(num, inv)
nu = f.Mul(nu, inv)
// x3 = lam^2 + a1 lam - a2 - x1 - x2 and y3 = -(lam + a1) x3 - nu - a3
x3 := f.Sub(f.Add(f.Mul(lam, lam), f.Mul(c.A1, lam)), f.Add(c.A2, f.Add(P.X, Q.X)))
y3 := f.Sub(f.Neg(f.Mul(f.Add(lam, c.A1), x3)), f.Add(nu, c.A3))
```

The method `Mul` finds $nP$ in about $2\log_2 n$ steps by repeated doubling.

## The same rule over the complex numbers

N5 met the group law as the addition of a torus. The map $z \mapsto (\wp(z), \wp'(z))$ sends $\mathbb{C}/\Lambda$ onto $y^2 = 4x^3 - g_2x - g_3$ (@prop:ell-torus-curve). The substitution $y = 2Y$ gives a short form, and a slope $m$ becomes $\lambda = m/2$. So @eq:glaw-short-add says
$$ x_3 = \frac{m^2}{4} - x_1 - x_2 , \qquad m = \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)} , $$
for $x_1 = \wp(z)$ and $x_2 = \wp(w)$ with $\wp(z) \neq \wp(w)$. By @thm:ell-addition, $x_3 = \wp(z + w)$. The sign of $y$ agrees too: the third point of the line is $\Phi(-z - w)$, and its reflection is $\Phi(z + w)$ since $\wp'$ is odd. So the map carries $z + w$ to the sum of the points (@eq:ell-group-law).

::: check chk:glaw-formulas
1. On $y^2 = x^3 + 1$, use @eq:glaw-short-add to add $(2, 3)$ and $(-1, 0)$.
2. On $y^2 + y = x^3 - x$, find $-(1, 0)$ and $-(-1, -1)$.
3. On the long form, when does a point $(x_1, y_1)$ have order 2?
:::
