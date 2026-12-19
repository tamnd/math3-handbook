---
title: Singular and nonsingular cubics
---

At most points of a curve there is one tangent line. @sec:cubc-intersection found the exception: a point where the gradient vanishes, so that every line through it meets the curve twice there. A cubic with such a point behaves like a line or a conic, and the chord-and-tangent rule fails at that point. This section finds these points, and tells when a cubic $y^2 = f(x)$ has none.

## Singular points

::: definition def:cubc-singular (Singular point)
Let $C : F = 0$ be a projective plane curve over $K$. A point $R$ of $C$ over a field containing $K$ is a **singular point** of $C$ if
$$ F_X(R) = F_Y(R) = F_Z(R) = 0 . $$
The curve $C$ is a **nonsingular curve** if it has no singular point over an algebraic closure $\overline{K}$ of $K$.
:::

The condition does not depend on the coordinates of $R$, because each partial derivative is homogeneous of degree $d - 1$. A point that is not singular is a nonsingular point. At a nonsingular point $R$ the curve has the single tangent line $\nabla F(R) \cdot X = 0$ of @sec:cubc-intersection.

Three equations in a plane of dimension 2 are one too many for a typical point, so a typical curve is nonsingular. The definition asks about $\overline{K}$ because the coordinates of a singular point might lie outside $K$. For the Weierstrass cubics of this book they do not (@exr:cubc-weierstrass-smooth-proof).

The definition uses three partial derivatives, but in the chart two are enough.

::: theorem thm:cubc-singular-test (The gradient test in the chart)
Let $C : F = 0$ be a curve of degree $d$ and $f(x, y) = F(x, y, 1)$. A point $(a, b)$ of the chart is a singular point of $C$ if and only if
$$ f(a, b) = f_x(a, b) = f_y(a, b) = 0 . $$
If $(a, b)$ is a nonsingular point of $C$, its tangent line is
$$ f_x(a, b)(x - a) + f_y(a, b)(y - b) = 0 . $$
:::

The proof uses Euler's identity of @lem:cubc-taylor to recover $F_Z$ from $F_X$ and $F_Y$ (@exr:cubc-singular-test-proof). The second claim gives the tangent of calculus, $y - b = m(x - a)$ with $m = -f_x/f_y$ when $f_y \neq 0$.

::: example ex:cubc-singular-e1 (The first curve over small fields)
Let $f = y^2 - x^3 + 2$, so $f_x = -3x^2$ and $f_y = 2y$. Over $\mathbb{Q}$, $f_y = 0$ forces $y = 0$ and $f_x = 0$ forces $x = 0$, but $f(0, 0) = 2 \neq 0$. The point $O$ is nonsingular by @ex:cubc-o-flex. So the curve is nonsingular over $\mathbb{Q}$, and over $\mathbb{F}_p$ for $p \geq 5$ by the same argument.

Over $\mathbb{F}_3$ the derivative $f_x = -3x^2$ is 0 everywhere. Then $f_y = 0$ gives $y = 0$, and $x^3 = 2$ gives $x = 2$, since $2^3 = 8 = 2$ in $\mathbb{F}_3$. So $(2, 0)$ is singular. Over $\mathbb{F}_2$ the derivative $f_y = 2y$ is 0 everywhere, $f_x = x^2$ gives $x = 0$, and then $f = y^2$ gives $y = 0$. So $(0, 0)$ is singular. The discriminant $-108 = -2^2 \cdot 3^3$ of $x^3 - 2$ has exactly the prime factors 2 and 3, and @prop:cubc-weierstrass-smooth explains this.
:::

## The node and the cusp

Move a singular point $R = (a, b)$ of a plane cubic to the origin by the substitution $x \mapsto x + a$, $y \mapsto y + b$. By the gradient test, the new polynomial $f$ has no constant term and no linear terms, so $f = f_2 + f_3$ with $f_2$ and $f_3$ homogeneous of degrees 2 and 3 in $x$ and $y$. The part $f_2$ decides the shape near $R$. A line $y = mx$ through $R$ gives $f(x, mx) = x^2(f_2(1, m) + x f_3(1, m))$, so it meets $C$ at $R$ at least three times when $f_2(1, m) = 0$, and exactly twice otherwise.

::: definition def:cubc-node-cusp (Node and cusp)
Let $R$ be a singular point of a plane cubic $C$, moved to the origin, so that $f = f_2 + f_3$ as above with $f_2 \neq 0$. Then $R$ is a **node** if $f_2$ is a product of two linear forms over $\overline{K}$ that are not proportional, and $R$ is a **cusp** if $f_2$ is a nonzero constant times the square of a linear form. The lines on which the linear factors of $f_2$ vanish are the tangent lines at $R$.
:::

If $f_2 = 0$, then $f = f_3$ is a product of three linear forms over $\overline{K}$, and $C$ is three lines through $R$. A quadratic form in two variables over $\overline{K}$ factors into two linear forms, so every singular point of a cubic that is not three lines is a node or a cusp.

::: proposition prop:cubc-node-cusp (The node and the cusp)
Let $K$ be a field with $2 \neq 0$.

1. The curve $y^2 = x^3 + x^2$ has a node at $(0, 0)$, with tangent lines $y = x$ and $y = -x$, and no other singular point. The map $t \mapsto (t^2 - 1, t^3 - t)$ sends $K$ onto the affine points of the curve over $K$. It sends $1$ and $-1$ to $(0, 0)$ and is one to one on the other values of $t$.
2. The curve $y^2 = x^3$ has a cusp at $(0, 0)$, with the tangent line $y = 0$, and no other singular point. The map $t \mapsto (t^2, t^3)$ is a bijection from $K$ onto the affine points of the curve over $K$.
:::

::: proof
We prove part 2; part 1 is @exr:cubc-node-param. Let $f = y^2 - x^3$, so $f_x = -3x^2$ and $f_y = 2y$. At a singular point $f_y = 0$ gives $y = 0$, and then $f = 0$ gives $x = 0$. So $(0, 0)$ is the only singular point in the chart, and $O$ is nonsingular. Here $f_2 = y^2$, the square of $y$, so the origin is a cusp with the tangent $y = 0$.

The point $(t^2, t^3)$ lies on the curve, since $(t^3)^2 = (t^2)^3$. If $(x, y) \neq (0, 0)$ lies on the curve, then $x \neq 0$, because $x = 0$ forces $y = 0$. Put $t = y/x$. Then $t^2 = y^2/x^2 = x^3/x^2 = x$ and $t^3 = tx = y$. So $(x, y)$ is the image of $y/x$, and of no other $t$, since $t = t^3/t^2$ for $t \neq 0$. Only $t = 0$ goes to $(0, 0)$.
:::

The parameter $t = y/x$ is the slope of the line through the singular point. @fig:cubc-node-cusp shows the two curves. On the node the curve crosses itself with two tangent directions. On the cusp it comes to a point.

::: figure fig:cubc-node-cusp {fig=t4-cubc-node-cusp width=0.9}
Left: the node $y^2 = x^3 + x^2$, with its tangent lines $y = x$ and $y = -x$ at the origin. The loop lies over $-1 \leq x \leq 0$. Right: the cusp $y^2 = x^3$, with its single tangent line $y = 0$ at the origin.
:::

## Weierstrass cubics

For the Weierstrass cubics of this book the test reduces to the discriminant of A5 (@def:cgal-discriminant), the number $\Delta(f) = a^4\delta^2$ for a cubic $f$ with leading coefficient $a$. It is 0 exactly when $f$ has a multiple root.

::: proposition prop:cubc-weierstrass-smooth (Weierstrass cubics)
Let $K$ be a field with $2 \neq 0$ and let $f \in K[x]$ be a cubic with leading coefficient 1. The curve $y^2 = f(x)$ is nonsingular if and only if $f$ has no multiple root in $\overline{K}$, that is, if and only if $\Delta(f) \neq 0$. For $f = x^3 + ax + b$,
$$ \Delta(f) = -4a^3 - 27b^2 . $$
:::

The proof is @exr:cubc-weierstrass-smooth-proof. It uses the gradient test with $f_y = 2y$, and @thm:sepn-multiple-root of A5: a root of $f$ is multiple exactly when it is a root of $f'$. The formula for $x^3 + ax + b$ is the one of @prop:cgal-cubic-formula.

The running curves give the following numbers.

| curve | $f(x)$ | $\Delta(f)$ |
|---|---|---|
| $y^2 = x^3 - 2$ | $x^3 - 2$ | $-108$ |
| $y^2 = x^3 + 1$ | $x^3 + 1$ | $-27$ |
| $y^2 = x^3 - x$ | $x^3 - x$ | $4$ |
| $y^2 + y = x^3 - x$ | $x^3 - x + 1/4$ | $37/16$ |

For the fourth curve complete the square: $y^2 + y = (y + 1/2)^2 - 1/4$, so the curve is $(y + 1/2)^2 = x^3 - x + 1/4$. The four discriminants are nonzero, so the four curves are nonsingular over $\mathbb{Q}$. A prime $p \geq 3$ that does not divide the numerator of $\Delta$ keeps the curve nonsingular over $\mathbb{F}_p$, by the same proposition over $\mathbb{F}_p$. So the second curve is singular over $\mathbb{F}_3$, at $(2, 0)$, and the fourth over $\mathbb{F}_{37}$.

::: pitfall pit:cubc-char-two (Characteristic 2)
Over a field with $2 = 0$ every curve $y^2 = f(x)$ is singular, whatever $f$ is. There $f_y = 2y = 0$, and the singular points are the points of the curve where $f'(x) = 0$. Over $\overline{\mathbb{F}_2}$ such a point always exists: take $x_0$ with $f'(x_0) = 0$ and then the square root $y_0$ of $f(x_0)$, which exists since squaring is onto in characteristic 2. The third curve is singular over $\mathbb{F}_2$ at $(1, 0)$. The terms $a_1xy$ and $a_3y$ of the general Weierstrass equation avoid this. The fourth curve $y^2 + y = x^3 - x$ has $f_y = 2y + 1 = 1$ over $\mathbb{F}_2$, so it is nonsingular there.
:::

## Finding singular points over a finite field

Over $\mathbb{F}_p$ the singular points with coordinates in $\mathbb{F}_p$ can be found by trying every point of the plane, as in @alg:cubc-proj.

::: algorithm alg:cubc-singular (Singular points by the gradient)
1. given a homogeneous cubic $F$ and a prime $p$
2. for each point $[x : y : z]$ of $\mathbb{P}^2(\mathbb{F}_p)$, listed as in @alg:cubc-proj
3. | if $F$, $F_X$, $F_Y$ and $F_Z$ all vanish at $(x, y, z)$ in $\mathbb{F}_p$, output $[x : y : z]$
:::

The partial derivatives are computed formally, monomial by monomial:

```go file=examples/T4/cubic/cubic.go region=singular
// SingularPoints returns the points of the curve f = 0 over F_p at which
// the three partial derivatives vanish as well. It sees only the points
// with coordinates in F_p, not those over an extension of F_p.
func SingularPoints(f Cubic, p int64) []ProjPoint {
    var out []ProjPoint
    for _, q := range CurvePoints(f, p) {
        if f.Grad(q.X, q.Y, q.Z, p) == [3]int64{} {
            out = append(out, q)
        }
    }
    return out
}
```

The test of the package finds $[2 : 0 : 1]$ on the first curve over $\mathbb{F}_3$, $[1 : 0 : 1]$ on the third curve over $\mathbb{F}_2$, and no singular point on the fourth curve over $\mathbb{F}_2$. A singular point over an extension of $\mathbb{F}_p$ is not found this way, but by @prop:cubc-weierstrass-smooth such a point of $y^2 = f(x)$ has $y = 0$ and $x$ a multiple root of $f$. A multiple root of a cubic over $\mathbb{F}_p$ lies in $\mathbb{F}_p$ (@exr:cubc-weierstrass-smooth-proof).

The shape of the real points also follows the discriminant. If $f$ is real with three real roots, then $\Delta(f) > 0$. If $f$ has one real root $\alpha$ and two complex roots $\beta$, $\bar\beta$, then $(\alpha - \beta)(\alpha - \bar\beta) = |\alpha - \beta|^2 > 0$ and $(\beta - \bar\beta)^2 < 0$, so $\Delta(f) < 0$. The real curve $y^2 = f(x)$ lives where $f(x) \geq 0$. With one real root this is a half-line, and the curve has one piece. With three roots $\alpha_1 < \alpha_2 < \alpha_3$ it is $[\alpha_1, \alpha_2]$ together with $[\alpha_3, \infty)$, and the curve has an oval and an unbounded piece (@fig:cubc-shapes).

::: figure fig:cubc-shapes {fig=t4-cubc-shapes width=1}
The real points of the four running curves. The first two, with $\Delta < 0$, have one piece. The third and fourth, with $\Delta > 0$, have an oval and an unbounded piece. The fourth is drawn as $(y + 1/2)^2 = x^3 - x + 1/4$, symmetric about the line $y = -1/2$.
:::

::: check chk:cubc-singular
1. Find the singular points of $y^2 = x^3 - 3x + 2$ over $\mathbb{Q}$, and say whether each is a node or a cusp.
2. For which primes $p$ is $y^2 = x^3 - x$ singular over $\mathbb{F}_p$?
3. Does the cubic $y^2 = x^3 + 1$ have a singular point over $\mathbb{F}_2$? Find it with the gradient test.
:::
