---
title: Singular and nonsingular cubics
---

@sec:cubc-intersection found points where the gradient vanishes, so that every line through them meets the curve twice. The chord-and-tangent rule fails at such a point. This section finds these points, and tells when a cubic $y^2 = f(x)$ has none.

## Singular points

::: definition def:cubc-singular (Singular point)
Let $C : F = 0$ be a projective plane curve over $K$. A point $R$ of $C$ over a field containing $K$ is a **singular point** of $C$ if $F_X(R) = F_Y(R) = F_Z(R) = 0$. The curve $C$ is a **nonsingular curve** if it has no singular point over an algebraic closure $\overline{K}$ of $K$.
:::

The condition does not depend on the coordinates of $R$, since each partial derivative is homogeneous. At a nonsingular point $R$ the curve has the single tangent line $\nabla F(R) \cdot X = 0$. The definition asks about $\overline{K}$ because a singular point might have coordinates outside $K$. In the chart two derivatives are enough.

::: theorem thm:cubc-singular-test (The gradient test in the chart)
Let $C : F = 0$ be a curve of degree $d$ and $f(x, y) = F(x, y, 1)$. A point $(a, b)$ of the chart is a singular point of $C$ if and only if $f(a, b) = f_x(a, b) = f_y(a, b) = 0$. If $(a, b)$ is a nonsingular point of $C$, its tangent line is $f_x(a, b)(x - a) + f_y(a, b)(y - b) = 0$.
:::

The proof uses Euler's identity of @lem:cubc-taylor to recover $F_Z$ (@exr:cubc-singular-test-proof). The second claim is the tangent of calculus, with slope $-f_x/f_y$ when $f_y \neq 0$.

::: example ex:cubc-singular-e1 (The first curve over small fields)
Let $f = y^2 - x^3 + 2$, so $f_x = -3x^2$ and $f_y = 2y$. Over $\mathbb{Q}$, $f_y = 0$ forces $y = 0$ and $f_x = 0$ forces $x = 0$, but $f(0, 0) = 2 \neq 0$. The point $O$ is nonsingular by @ex:cubc-o-flex. So the curve is nonsingular over $\mathbb{Q}$, and over $\mathbb{F}_p$ for $p \geq 5$ by the same argument.

Over $\mathbb{F}_3$ the derivative $f_x$ is 0 everywhere, $f_y = 0$ gives $y = 0$, and $x^3 = 2$ gives $x = 2$. So $(2, 0)$ is singular. Over $\mathbb{F}_2$, $f_y$ is 0 everywhere, and $f_x = x^2 = 0$ and $f = 0$ give the singular point $(0, 0)$. The discriminant $-108 = -2^2 \cdot 3^3$ of $x^3 - 2$ explains these two primes (@prop:cubc-weierstrass-smooth).
:::

## The node and the cusp

Move a singular point $R$ of a plane cubic to the origin. By the gradient test, $f$ has no constant and no linear terms, so $f = f_2 + f_3$ with $f_i$ homogeneous of degree $i$. A line $y = mx$ gives $f(x, mx) = x^2(f_2(1, m) + x f_3(1, m))$, so it meets $C$ at $R$ at least three times when $f_2(1, m) = 0$, and exactly twice otherwise.

::: definition def:cubc-node-cusp (Node and cusp)
Let $R$ be a singular point of a plane cubic $C$, moved to the origin, with $f = f_2 + f_3$ as above and $f_2 \neq 0$. Then $R$ is a **node** if $f_2$ is a product of two linear forms over $\overline{K}$ that are not proportional. It is a **cusp** if $f_2$ is a constant times the square of a linear form. The linear factors of $f_2$ give the tangent lines at $R$.
:::

If $f_2 = 0$, then $C$ is three lines through $R$. Otherwise $f_2$ factors over $\overline{K}$, so $R$ is a node or a cusp.

::: proposition prop:cubc-node-cusp (The node and the cusp)
Let $K$ be a field with $2 \neq 0$.

1. The curve $y^2 = x^3 + x^2$ has a node at $(0, 0)$, with tangent lines $y = x$ and $y = -x$, and no other singular point. The map $t \mapsto (t^2 - 1, t^3 - t)$ sends $K$ onto the affine points of the curve over $K$. It sends $1$ and $-1$ to $(0, 0)$ and is one to one on the other values of $t$.
2. The curve $y^2 = x^3$ has a cusp at $(0, 0)$, with the tangent line $y = 0$, and no other singular point. The map $t \mapsto (t^2, t^3)$ is a bijection from $K$ onto the affine points of the curve over $K$.
:::

::: proof
We prove part 2; part 1 is @exr:cubc-node-param. Let $f = y^2 - x^3$, so $f_x = -3x^2$ and $f_y = 2y$. At a singular point $f_y = 0$ gives $y = 0$, and then $f = 0$ gives $x = 0$. So $(0, 0)$ is the only singular point in the chart, and $O$ is nonsingular. Here $f_2 = y^2$, the square of $y$, so the origin is a cusp with the tangent $y = 0$.

The point $(t^2, t^3)$ lies on the curve. If $(x, y) \neq (0, 0)$ lies on it, then $x \neq 0$. Put $t = y/x$. Then $t^2 = x^3/x^2 = x$ and $t^3 = tx = y$, and $t = t^3/t^2$ is the only such $t$. Only $t = 0$ goes to $(0, 0)$.
:::

The parameter $t = y/x$ is the slope of the line through the singular point. @fig:cubc-node-cusp shows the two curves.

::: figure fig:cubc-node-cusp {fig=t4-cubc-node-cusp width=0.9}
Left: the node $y^2 = x^3 + x^2$, with its tangent lines $y = x$ and $y = -x$ at the origin. The loop lies over $-1 \leq x \leq 0$. Right: the cusp $y^2 = x^3$, with its single tangent line $y = 0$ at the origin.
:::

## Weierstrass cubics

For the Weierstrass cubics of this book the test reduces to the discriminant of A5 (@def:cgal-discriminant), the number $\Delta(f) = a^4\delta^2$ for a cubic $f$ with leading coefficient $a$. It is 0 exactly when $f$ has a multiple root.

::: proposition prop:cubc-weierstrass-smooth (Weierstrass cubics)
Let $K$ be a field with $2 \neq 0$ and let $f \in K[x]$ be a cubic with leading coefficient 1. The curve $y^2 = f(x)$ is nonsingular if and only if $f$ has no multiple root in $\overline{K}$, that is, if and only if $\Delta(f) \neq 0$. For $f = x^3 + ax + b$,
$$ \Delta(f) = -4a^3 - 27b^2 . $$
:::

The proof is @exr:cubc-weierstrass-smooth-proof, using @thm:sepn-multiple-root of A5; the formula is @prop:cgal-cubic-formula. The running curves give the following numbers.

| curve | $f(x)$ | $\Delta(f)$ |
|---|---|---|
| $y^2 = x^3 - 2$ | $x^3 - 2$ | $-108$ |
| $y^2 = x^3 + 1$ | $x^3 + 1$ | $-27$ |
| $y^2 = x^3 - x$ | $x^3 - x$ | $4$ |
| $y^2 + y = x^3 - x$ | $x^3 - x + 1/4$ | $37/16$ |

The fourth curve is $(y + 1/2)^2 = x^3 - x + 1/4$. The four curves are nonsingular over $\mathbb{Q}$. A prime $p \geq 3$ not dividing the numerator of $\Delta$ keeps the curve nonsingular over $\mathbb{F}_p$. The second curve is singular over $\mathbb{F}_3$, at $(2, 0)$, and the fourth over $\mathbb{F}_{37}$.

::: pitfall pit:cubc-char-two (Characteristic 2)
Over a field with $2 = 0$ every curve $y^2 = f(x)$ is singular. There $f_y = 0$, so take $x_0$ in $\overline{\mathbb{F}_2}$ with $f'(x_0) = 0$ and $y_0$ the square root of $f(x_0)$. The third curve is singular over $\mathbb{F}_2$ at $(1, 0)$. The terms $a_1xy$ and $a_3y$ of the general Weierstrass equation avoid this. The fourth curve $y^2 + y = x^3 - x$ has $f_y = 2y + 1 = 1$ over $\mathbb{F}_2$, so it is nonsingular there.
:::

## Finding singular points over a finite field

Over $\mathbb{F}_p$ the singular points with coordinates in $\mathbb{F}_p$ can be found by trying every point, as in @alg:cubc-proj.

::: algorithm alg:cubc-singular (Singular points by the gradient)
1. given a homogeneous cubic $F$ and a prime $p$
2. for each point $[x : y : z]$ of $\mathbb{P}^2(\mathbb{F}_p)$, listed as in @alg:cubc-proj
3. | if $F$, $F_X$, $F_Y$ and $F_Z$ all vanish at $(x, y, z)$ in $\mathbb{F}_p$, output $[x : y : z]$
:::

The derivatives are computed formally:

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

The test of the package finds $[2 : 0 : 1]$ on the first curve over $\mathbb{F}_3$, $[1 : 0 : 1]$ on the third over $\mathbb{F}_2$, and none on the fourth over $\mathbb{F}_2$. For $y^2 = f(x)$ and $p$ odd no point is missed, since a multiple root of a cubic over $\mathbb{F}_p$ lies in $\mathbb{F}_p$ (@exr:cubc-weierstrass-smooth-proof).

The discriminant also gives the shape of the real points. With three real roots $\Delta(f) > 0$. With one real root $\alpha$ and roots $\beta$, $\bar\beta$, the factor $(\beta - \bar\beta)^2$ is negative and the rest positive, so $\Delta(f) < 0$. The real curve lives where $f(x) \geq 0$: a half-line with one real root, and $[\alpha_1, \alpha_2] \cup [\alpha_3, \infty)$ with three. So it has one piece, or an oval and an unbounded piece (@fig:cubc-shapes).

::: figure fig:cubc-shapes {fig=t4-cubc-shapes width=1}
The real points of the four running curves. The first two, with $\Delta < 0$, have one piece. The third and fourth, with $\Delta > 0$, have an oval and an unbounded piece. The fourth is drawn as $(y + 1/2)^2 = x^3 - x + 1/4$, symmetric about the line $y = -1/2$.
:::

::: check chk:cubc-singular
1. Find the singular points of $y^2 = x^3 - 3x + 2$ over $\mathbb{Q}$, and say whether each is a node or a cusp.
2. For which primes $p$ is $y^2 = x^3 - x$ singular over $\mathbb{F}_p$?
3. Does the cubic $y^2 = x^3 + 1$ have a singular point over $\mathbb{F}_2$? Find it with the gradient test.
:::
