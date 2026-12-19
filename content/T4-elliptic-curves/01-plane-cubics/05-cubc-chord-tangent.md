---
title: The chord-and-tangent rule
---

On a nonsingular cubic every line through two points has a well defined third point, and every point has a tangent. This gives an operation on the points of the curve. Over $\mathbb{Q}$ it never leaves the rational points. With the point $O$ it becomes an addition, which Chapter 2 proves to be a group law.

## The third point

A cubic that contains a line has a line through two of its points with no third point. Nonsingular cubics are free of this.

::: lemma lem:cubc-no-line (A nonsingular cubic contains no line)
Let $C : F = 0$ be a nonsingular plane cubic over $K$. Then no line is contained in $C$, and $F$ has no factor of degree 1 over $\overline{K}$.
:::

::: proof
Suppose the line $\ell = 0$ is contained in $C$, with $\ell$ linear over $\overline{K}$. After a change of coordinates $\ell = Z$. Write $F = Z\, G + F(X, Y, 0)$. The binary cubic $F(X, Y, 0)$ vanishes at every point $[x : y : 0]$ with $x, y \in \overline{K}$, and $\overline{K}$ is infinite, so $F(X, Y, 0) = 0$ and $F = ZG$ with $G$ of degree 2. The line $Z = 0$ meets the conic $G = 0$ in some point $R$ over $\overline{K}$: either the line lies in the conic, or @thm:cubc-line-cubic gives two points. At $R$ the product rule gives $\nabla F(R) = G(R)\nabla Z + Z(R)\nabla G(R) = 0$, so $R$ is a singular point of $C$.
:::

Let $C$ be a nonsingular cubic, and let $P$ and $Q$ be points of $C$ over $\overline{K}$. Let $L$ be the line through $P$ and $Q$ if $P \neq Q$, and the tangent line at $P$ if $P = Q$. By the lemma, $L$ is not contained in $C$. By @thm:cubc-line-cubic, $L$ meets $C$ in three points counted with multiplicity, and $P$ and $Q$ use up two of them. If $P = Q$, the tangent meets $C$ at least twice at $P$, so this also holds.

::: definition def:cubc-chord-tangent (The chord-and-tangent rule)
Let $C$ be a nonsingular plane cubic and $L$ the line through the points $P$ and $Q$ of $C$, or the tangent line at $P$ if $P = Q$. List the points in which $L$ meets $C$ over $\overline{K}$, each as often as its intersection multiplicity, as $P$, $Q$, $R$. The point $P * Q$ is the third point $R$. If $C$ is a Weierstrass cubic with its point $O = [0 : 1 : 0]$, then
$$ P + Q = O * (P * Q) . $$
The construction of $P * Q$ and $P + Q$ is the **chord-and-tangent rule**.
:::

In words: if the line meets $C$ in three distinct points, $P * Q$ is the one that is neither $P$ nor $Q$. If the line is tangent at $P$ and $Q \neq P$, then $P * Q = P$. If $P = Q$ is a flex, then $P * P = P$. The operation is symmetric, $P * Q = Q * P$, and $P * (P * Q) = Q$, since the same line passes through all three points.

## Rational points stay rational

::: theorem thm:cubc-rational-third (The third point is rational)
Let $C$ be a nonsingular plane cubic over $K$, and let $P$ and $Q$ be points of $C$ with coordinates in $K$. Then $P * Q$ has coordinates in $K$. If $C$ is a Weierstrass cubic, then $P + Q$ has coordinates in $K$ too.
:::

The proof is @exr:cubc-rational-third-proof. Its idea is the one of @sec:cubc-examples: the line through $P$ and $Q$, or the tangent at $P$, has an equation over $K$. Restricted to it, $F$ becomes a binary cubic over $K$ with two known roots in $\mathbb{P}^1(K)$. Dividing by the two linear factors leaves a linear factor over $K$, whose root is the third point.

So for $K = \mathbb{Q}$ the chord-and-tangent rule is an operation on $C(\mathbb{Q})$. This is why the method of Diophantus and Bachet produces new rational points, and why the tangent of @prop:cubc-fermat-tangent has a rational third point.

## The formulas for Weierstrass cubics

Let $C : y^2 = x^3 + ax + b$ with $-4a^3 - 27b^2 \neq 0$, and let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be affine points of $C$.

The point $O$ comes first. By @ex:cubc-weierstrass-infinity the line through $O$ and an affine point $(x_0, y_0)$ is the vertical line $x = x_0$. It meets $C$ also at $(x_0, -y_0)$. So
$$ O * (x_0, y_0) = (x_0, -y_0) , $$
the reflection in the $x$-axis. If $y_0 = 0$ the vertical line is the tangent at $(x_0, 0)$, and $O * (x_0, 0) = (x_0, 0)$. By @ex:cubc-o-flex, $O$ is a flex, so $O * O = O$.

Now the affine cases.

1. If $x_1 = x_2$ and $y_1 = -y_2$, the line through $P$ and $Q$ is vertical, or for $P = Q$ with $y_1 = 0$ the tangent is vertical. Then $P * Q = O$ and $P + Q = O * O = O$.
2. Otherwise let $\lambda$ be the slope of the line: $\lambda = (y_2 - y_1)/(x_2 - x_1)$ if $x_1 \neq x_2$, and $\lambda = (3x_1^2 + a)/(2y_1)$ if $P = Q$. Then
$$ x_3 = \lambda^2 - x_1 - x_2 , \qquad y_3 = y_1 + \lambda(x_3 - x_1) , $$
and $P * Q = (x_3, y_3)$ and $P + Q = (x_3, -y_3)$.

In case 2 the line is $y = \lambda x + \nu$ with $\nu = y_1 - \lambda x_1$. The cubic $x^3 + ax + b - (\lambda x + \nu)^2$ has the leading terms $x^3 - \lambda^2x^2$, so its three roots add up to $\lambda^2$, as in @sec:cubc-examples. The slope of the tangent is $-f_x/f_y$ with $f = y^2 - x^3 - ax - b$, by @thm:cubc-singular-test. In case 1 with $P = Q$ the gradient is $(-(3x_1^2 + a), 0)$, so the tangent is vertical.

Every affine point $P$ has $P + O = O * (P * O) = O * (O * P) = P$, so $O$ acts as a zero. The point $-P = O * P$ satisfies $P + (-P) = O * (P * (O * P)) = O * O = O$.

For the general Weierstrass equation
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 $$
the same argument gives $x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$ and $y_3 = y_1 + \lambda(x_3 - x_1)$. The vertical line through $(x_0, y_0)$ meets the curve again at $(x_0, -y_0 - a_1x_0 - a_3)$, since the two roots $y$ of the equation add up to $-a_1x_0 - a_3$. So $O * (x_0, y_0) = (x_0, -y_0 - a_1x_0 - a_3)$. The slope of the tangent is again $-f_x/f_y$.

::: example ex:cubc-e4-multiples (Multiples on the fourth curve)
Let $P = (0, 0)$ on $y^2 + y = x^3 - x$, with $f = y^2 + y - x^3 + x$. At $P$, $f_x = 1$ and $f_y = 1$, so the tangent is $y = -x$ with $\lambda = -1$. Here $a_1 = a_2 = 0$, so $x_3 = \lambda^2 - x_1 - x_2 = 1$, and $y_3 = 0 + (-1)(1 - 0) = -1$. So $P * P = (1, -1)$ and
$$ 2P = O * (1, -1) = (1, -(-1) - 1) = (1, 0) , $$
by the reflection $(x_0, y_0) \mapsto (x_0, -y_0 - 1)$ of this curve, which has $a_1 = 0$ and $a_3 = 1$.
The chord through $P = (0, 0)$ and $2P = (1, 0)$ is $y = 0$, which meets the curve where $x^3 - x = 0$. So $P * 2P = (-1, 0)$ and $3P = O * (-1, 0) = (-1, -1)$. @exr:cubc-e4-multiples continues to $4P = (2, -3)$ and $5P = (1/4, -5/8)$.
:::

@fig:cubc-chord-tangent shows the rule on $y^2 = x^3 + 17$. The points $P = (-2, 3)$ and $Q = (-1, 4)$ lie on the line $y = x + 5$, with $\lambda = 1$. So $x_3 = 1 + 2 + 1 = 4$ and $y_3 = 3 + 1 \cdot (4 + 2) = 9$. Check: $4^3 + 17 = 81 = 9^2$. So $P * Q = (4, 9)$ and $P + Q = (4, -9)$.

::: figure fig:cubc-chord-tangent {fig=t4-cubc-chord-tangent width=0.8}
The chord-and-tangent rule on $y^2 = x^3 + 17$. The line through $P = (-2, 3)$ and $Q = (-1, 4)$ meets the curve again at $P * Q = (4, 9)$. The vertical line through $P * Q$, which passes through $O$, meets it at $P + Q = (4, -9)$.
:::

## Computing the third point

The formulas need the slope, and they treat the tangent as a separate case. The package computes the third point another way, with one rule for chords and tangents and without solving for a slope.

::: algorithm alg:cubc-third (The third point of a line with a cubic)
1. given a cubic $f(x, y)$ over $\mathbb{Q}$ and affine points $P$, $Q$ on it
2. if $P \neq Q$, put $d = Q - P$; otherwise put $d = (-f_y(P), f_x(P))$, and stop with an error if $d = 0$
3. compute $g(t) = f(P + td)$ at $t = 0, 1, 2, 3$
4. find the coefficients $c_3$ and $c_2$ of $t^3$ and $t^2$ in $g$ from the differences of these four values
5. if $c_3 = 0$, the third point is the point $[d_1 : d_2 : 0]$ at infinity
6. otherwise put $t_3 = -c_2/c_3 - 1$ for a chord and $t_3 = -c_2/c_3$ for a tangent
7. return $P + t_3 d$
:::

The roots of $g$ are 0 and 1 for a chord, and 0 twice for a tangent. The third root is the sum $-c_2/c_3$ of the roots minus the known ones. The values come exactly from `math/big.Rat`:

```go file=examples/T4/cubic/cubic.go region=third
// Third returns the third point P * Q in which the line through the affine
// points P and Q of the curve f = 0 meets the curve; for P = Q the line is
// the tangent at P. It restricts f to the line P + t d, where d = Q - P for
// a chord and d = (-f_y(P), f_x(P)) for a tangent, so that g(t) = f(P + t d)
// is a cubic with the known roots 0 and 1, or 0 twice. The sum of the three
// roots is -c2/c3, where c2 and c3 are the coefficients of t^2 and t^3.
func Third(f Cubic, P, Q Point) (Point, error) {
    if P.IsInf() || Q.IsInf() {
        return Point{}, ErrInfinite
    }
    for _, R := range []Point{P, Q} {
        if v, _, _ := f.at(R.X, R.Y); v.Sign() != 0 {
            return Point{}, ErrOnCurve
        }
    }
    tangent := P.Equal(Q)
    var dx, dy *big.Rat
    if tangent {
        _, fx, fy := f.at(P.X, P.Y)
        if fx.Sign() == 0 && fy.Sign() == 0 {
            return Point{}, ErrSingular
        }
        dx, dy = new(big.Rat).Neg(fy), fx // the tangent f_x(x - a) + f_y(y - b) = 0
    } else {
        dx, dy = new(big.Rat).Sub(Q.X, P.X), new(big.Rat).Sub(Q.Y, P.Y)
    }
    var g [4]*big.Rat // g(0), g(1), g(2), g(3)
    for t := range 4 {
        x := new(big.Rat).Add(P.X, new(big.Rat).Mul(rat(int64(t)), dx))
        y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(rat(int64(t)), dy))
        g[t], _, _ = f.at(x, y)
    }
    // finite differences: 6 c3 = g(3) - 3g(2) + 3g(1) - g(0), 2 c2 + 6 c3 = g(2) - 2g(1) + g(0)
    d3 := new(big.Rat).Sub(g[3], new(big.Rat).Mul(rat(3), g[2]))
    d3.Add(d3, new(big.Rat).Mul(rat(3), g[1])).Sub(d3, g[0])
    d2 := new(big.Rat).Sub(g[2], new(big.Rat).Mul(rat(2), g[1]))
    d2.Add(d2, g[0])
    c3 := new(big.Rat).Quo(d3, rat(6))
    c2 := new(big.Rat).Quo(new(big.Rat).Sub(d2, d3), rat(2))
    if c3.Sign() == 0 {
        if c2.Sign() == 0 {
            return Point{}, ErrLine // g has the roots 0, 1 or 0, 0 and degree < 2
        }
        return Point{dx, dy, rat(0)}, nil // the third point is at infinity
    }
    t3 := new(big.Rat).Neg(new(big.Rat).Quo(c2, c3)) // the sum of the roots
    if !tangent {
        t3.Sub(t3, rat(1))
    }
    x := new(big.Rat).Add(P.X, new(big.Rat).Mul(t3, dx))
    y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(t3, dy))
    return Affine(x, y), nil
}
```

The tests check the tangent at $(3, 5)$ on the first curve, which gives $(129/100, 383/1000)$, and the point $(4, 9)$ of the figure. The function `Add` of the package composes `Third` with the reflection $O * R$, and `Multiples` lists $P, 2P, \ldots, nP$.

The operation $+$ is commutative, and $O$ is a zero. It is also associative, $(P + Q) + R = P + (Q + R)$. That is the theorem of Chapter 2, and its proof rests on the nine points in which two cubics meet.

::: check chk:cubc-chord-tangent
1. On $y^2 = x^3 + 1$, find $(0, 1) * (2, 3)$ and $(0, 1) + (2, 3)$.
2. On $y^2 = x^3 - x$, find $(0, 0) + (0, 0)$ and $(1, 0) + (-1, 0)$.
3. Show that $P * Q = P$ when the line through $P$ and $Q \neq P$ is tangent to the curve at $P$.
:::
