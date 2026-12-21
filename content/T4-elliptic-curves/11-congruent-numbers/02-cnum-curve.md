---
title: Triangles and points
---

Chapter 5 sent a triangle of area $n$ to a point of the curve $y^2 = x^3 - n^2x$ (@sec:tdsc-examples). This section gives the map back, and so turns the question "is $n$ congruent?" into the question "is the rank of this curve positive?".

::: definition def:cnum-curve (The congruent number curve)
Let $n \geq 1$ be an integer. The **congruent number curve** of $n$ is
$$ E_n : y^2 = x^3 - n^2x = (x + n)\,x\,(x - n) . $$
:::

Here $a = -n^2$ and $b = 0$, so $4a^3 + 27b^2 = -4n^6 \neq 0$ and $E_n$ is an elliptic curve over $\mathbb{Q}$, with $j = 1728$. Its points of order 2 are $T_1 = (0, 0)$, $T_2 = (n, 0)$ and $T_3 = (-n, 0)$, as in Chapter 3 (@prop:tors-order-two). For a rational $k \neq 0$, the scaling $(x, y) \mapsto (k^2x, k^3y)$ is an admissible change of variables (@def:glaw-change) from $E_n$ to $y^2 = x^3 - n^2k^4x$. So it is an isomorphism of groups $E_n(\mathbb{Q}) \cong E_{nk^2}(\mathbb{Q})$ for integers $k$, which matches the scaling of triangles in @sec:cnum-problem.

## The bijection

Let $\mathcal{T}_n$ be the set of triples $(a, b, c) \in \mathbb{Q}^3$ with $a^2 + b^2 = c^2$ and $ab = 2n$. Signs are allowed. So a triangle of area $n$ with legs $a \neq b$ gives eight triples: $(\pm a, \pm b, \pm c)$ with legs of one sign, and the same with the legs swapped.

::: theorem thm:cnum-triangles-points (Triangles and points)
Let $n \geq 1$ be an integer. The map
$$ (a, b, c) \mapsto (x, y) = \left( \frac{nb}{c - a}, \ \frac{2n^2}{c - a} \right) $$ {#eq:cnum-to-point}
is a bijection from $\mathcal{T}_n$ onto the set of points $(x, y) \in E_n(\mathbb{Q})$ with $y \neq 0$. Its inverse is
$$ (x, y) \mapsto (a, b, c) = \left( \frac{x^2 - n^2}{y}, \ \frac{2nx}{y}, \ \frac{x^2 + n^2}{y} \right) . $$ {#eq:cnum-to-triangle}
The triple is positive exactly when $y > 0$ and $x > n$. Moreover the point $2(x, y)$ has $x$-coordinate $c^2/4$.
:::

::: proof
The map is defined. Since $ab = 2n \neq 0$, we have $b \neq 0$, so $c^2 - a^2 = b^2 \neq 0$ and $c \neq a$. Put $x$ and $y$ as in @eq:cnum-to-point. Since $b^2 = (c - a)(c + a)$,
$$ x^2 - n^2 = n^2 \, \frac{b^2 - (c - a)^2}{(c - a)^2} = n^2 \, \frac{(c + a) - (c - a)}{c - a} = \frac{2an^2}{c - a} . $$
So $x(x^2 - n^2) = 2abn^3/(c - a)^2 = 4n^4/(c - a)^2 = y^2$, using $ab = 2n$. The point lies on $E_n$, and $y \neq 0$.

The inverse is defined. Let $(x, y) \in E_n(\mathbb{Q})$ with $y \neq 0$, and define $(a, b, c)$ by @eq:cnum-to-triangle. Then
$$ a^2 + b^2 = \frac{(x^2 - n^2)^2 + 4n^2x^2}{y^2} = \frac{(x^2 + n^2)^2}{y^2} = c^2 , \qquad ab = \frac{2nx(x^2 - n^2)}{y^2} = 2n . $$

The two maps are inverse. Start from $(x, y)$. Then $c - a = 2n^2/y$, so $2n^2/(c - a) = y$ and $nb/(c - a) = n \cdot (2nx/y) \cdot y/(2n^2) = x$. Start from $(a, b, c)$ and its point $(x, y)$. The first step gave $x^2 - n^2 = 2an^2/(c - a) = ay$, so $(x^2 - n^2)/y = a$. Next $2nx/y = 2n \cdot nb/(2n^2) = b$. Last, $(x^2 + n^2)/y = a + 2n^2/y = a + (c - a) = c$.

Signs. If $y > 0$, then $c > 0$, and $b > 0$ exactly when $x > 0$, and $a > 0$ exactly when $x^2 > n^2$. So all three are positive exactly when $x > n$. If $a, b, c > 0$, then $c > a$, so $y > 0$.

Doubling. By @eq:tors-double-x with $a = -n^2$ and $b = 0$, the point $2(x, y)$ has $x$-coordinate $(x^2 + n^2)^2/(4y^2) = c^2/4$.
:::

So the point of Chapter 5, $(c^2/4, c(a^2 - b^2)/8)$, is twice the point of @eq:cnum-to-point. The new map halves it.

Take $n = 6$. The triple $(3, 4, 5)$ gives $(6 \cdot 4/2, \ 72/2) = (12, 36)$. The triple $(-3, -4, 5)$ gives $(-24/8, \ 72/8) = (-3, 9)$, the point $P$ of the opening of Chapter 5 (@fig:tdsc-opening). The eight triples of the triangle 3, 4, 5 give eight points:

| Triple | Point | Triple | Point |
| --- | --- | --- | --- |
| $(3, 4, 5)$ | $(12, 36)$ | $(3, 4, -5)$ | $(-3, -9)$ |
| $(4, 3, 5)$ | $(18, 72)$ | $(4, 3, -5)$ | $(-2, -8)$ |
| $(-3, -4, 5)$ | $(-3, 9)$ | $(-3, -4, -5)$ | $(12, -36)$ |
| $(-4, -3, 5)$ | $(-2, 8)$ | $(-4, -3, -5)$ | $(18, -72)$ |

The addition formulas @eq:glaw-short-add give $P + T_1 = (12, 36)$, $P + T_2 = (-2, -8)$ and $P + T_3 = (18, -72)$. So the eight points are $\pm P$ and $\pm(P + T_i)$, the coset $\pm P + E_6[2]$. @fig:cnum-bijection draws the two maps.

::: figure fig:cnum-bijection {fig=t4-cnum-bijection width=0.95}
Left: the triangle with legs $a = 3$, $b = 4$ and hypotenuse $c = 5$, of area 6. Right: the curve $y^2 = x^3 - 36x$ with the point $(12, 36)$. The upper arrow is the map @eq:cnum-to-point, $x = nb/(c - a)$ and $y = 2n^2/(c - a)$. The lower arrow is the inverse @eq:cnum-to-triangle.
:::

The first six squarefree congruent numbers, with a point and the sides of the triangle it gives (absolute values, shorter leg first):

| $n$ | Point of $E_n$ | Legs | Hypotenuse |
| --- | --- | --- | --- |
| 5 | $(-4, 6)$ | $3/2$, $20/3$ | $41/6$ |
| 6 | $(-2, 8)$ | $3$, $4$ | $5$ |
| 7 | $(25, 120)$ | $35/12$, $24/5$ | $337/60$ |
| 13 | $(-36/25, 1938/125)$ | $780/323$, $323/30$ | $106921/9690$ |
| 14 | $(112, 1176)$ | $8/3$, $21/2$ | $65/6$ |
| 15 | $(60, 450)$ | $4$, $15/2$ | $17/2$ |

## The algorithm

::: algorithm alg:cnum-triangle (Triangles and points)
Input: an integer $n \geq 1$, and a triple $(a, b, c)$ or a point $(x, y)$, in exact rationals.
1. To a point: check $a^2 + b^2 = c^2$, $ab = 2n$ and $c \neq a$
2. | return $(nb/(c - a), \ 2n^2/(c - a))$
3. To a triangle: check $y \neq 0$
4. | return $((x^2 - n^2)/y, \ 2nx/y, \ (x^2 + n^2)/y)$
:::

The package `examples/T4/congruent` does both with `math/big.Rat`, so no rounding occurs.

```go file=examples/T4/congruent/congruent.go region=triangle
// Point maps a triple with a^2 + b^2 = c^2, ab = 2n and c != a to the point
// (nb/(c - a), 2n^2/(c - a)) of E_n.
func Point(n int64, t Triangle) (x, y *big.Rat, err error) {
    if !t.Valid(n) || t.A.Cmp(t.C) == 0 {
        return nil, nil, ErrNotTriangle
    }
    d := sub(t.C, t.A)
    return quo(mul(rat(n), t.B), d), quo(rat(2*n*n), d), nil
}

// ToTriangle maps a point (x, y) of E_n with y != 0 to the triple
// ((x^2 - n^2)/y, 2nx/y, (x^2 + n^2)/y).
func ToTriangle(n int64, x, y *big.Rat) (Triangle, error) {
    if y.Sign() == 0 {
        return Triangle{}, ErrNotTriangle
    }
    x2, n2 := mul(x, x), rat(n*n)
    return Triangle{quo(sub(x2, n2), y), quo(mul(rat(2*n), x), y), quo(add(x2, n2), y)}, nil
}

```

## Congruent numbers and the rank

::: theorem thm:cnum-congruent-rank (Congruent numbers and the rank)
Let $n \geq 1$ be an integer. Then $n$ is a congruent number if and only if the [[rank-of-elliptic-curve|rank]] of $E_n(\mathbb{Q})$ is positive.
:::

::: proof
Suppose the rank is positive, and let $P$ be a point of infinite order. Then $P$ is not $O$ or a point of order 2, so $P = (x, y)$ with $y \neq 0$. By @thm:cnum-triangles-points it gives a triple $(a, b, c) \in \mathcal{T}_n$, and $|a|$, $|b|$, $|c|$ are the sides of a right triangle of area $|ab|/2 = n$.

Conversely, suppose $n$ is congruent. Write $n = mk^2$ with $m$ squarefree. Then $m$ is congruent, and $E_m(\mathbb{Q}) \cong E_n(\mathbb{Q})$, so we may assume $n$ squarefree. Let $(a, b, c)$ be a triangle of area $n$. Clearing denominators and dividing by a gcd, $(a, b, c) = q(A, B, C)$ with $q > 0$ rational and $(A, B, C)$ a primitive Pythagorean triple. In a primitive triple $C$ is odd and $AB/2$ is an integer (@thm:dio-pythagorean). Write $q = r/s$ in lowest terms. Then
$$ ns^2 = r^2 \cdot \frac{AB}{2} , $$
so $r^2$ divides $ns^2$, and since $\gcd(r, s) = 1$, $r^2$ divides $n$. As $n$ is squarefree, $r = 1$ and $c = C/s$.

Let $P$ be the point of $(a, b, c)$ from @thm:cnum-triangles-points. Then $y(P) \neq 0$, so $2P \neq O$, and $x(2P) = c^2/4 = C^2/(4s^2)$. This is not an integer, since $C$ is odd. By the Nagell-Lutz theorem (@thm:tors-nagell-lutz) a point of finite order on $y^2 = x^3 - n^2x$ has integer coordinates. So $2P$ has infinite order, and the rank is positive.
:::

So 5, 6 and 7 give curves of positive rank. In the other direction, @prop:tdsc-x3-minus-x and @prop:tdsc-n2-n3 give rank 0 for $n = 1$, 2, 3. For $n = 6$, the proof gives $2P$ with $x(2P) = 25/4$, not an integer, which is the argument of Chapter 5 in one line. @exr:cnum-congruent-rank-proof gives a second proof through the torsion theorem of the next section.

::: check chk:cnum-curve
1. Find the point of $E_6$ given by the triple $(4, 3, 5)$, and check it against the table.
2. The point $(-4, 6)$ lies on $E_5$. Find its triple, and check that its area is 5.
3. Why is the integer point $(-3, 9)$ of $E_6$ not ruled out of the torsion by Nagell-Lutz directly?
:::
