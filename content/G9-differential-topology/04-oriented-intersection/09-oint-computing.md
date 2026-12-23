---
title: Computing
---

An integer that a computer finds with rounded numbers is a guess. Both numbers of this section come from signs of integers or of fractions, so the answers are exact.

## Signed crossings

Look at two disjoint curves $K$ and $L$ from above. In their diagram we see crossings, and at each crossing one curve passes over the other one. The *sign of a crossing* is the sign of the $z$-component of
$$ (\text{direction of the upper curve}) \times (\text{direction of the lower curve}) . $$ {#eq:oint-crossing-sign}
A positive crossing is right-handed: turn the upper arrow counterclockwise, through an angle less than $\pi$, to get the direction of the lower one. @fig:oint-crossings shows both signs.

::: figure fig:oint-crossings {fig=g9-oint-crossings width=1}
(a) A positive crossing. (b) A negative crossing. (c) A diagram of the Whitehead link. Between $K$ and $L$ there are two positive and two negative crossings.
:::

::: proposition prop:oint-crossings (The linking number from a diagram) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $K$ and $L$ be disjoint closed oriented curves in $\mathbb{R}^3$. Suppose that $-\mathbf{e}_3$ is a regular value of the map $\lambda$ of @def:oint-linking-number. Then $\operatorname{lk}(K, L)$ is the sum of the signs of the crossings at which $K$ passes over $L$. If $\mathbf{e}_3$ is a regular value, it is also the sum over the crossings at which $L$ passes over $K$. So when both are regular values, it is half of the sum over all crossings of $K$ with $L$.
:::

::: proof
We have $\lambda(x, y) = -\mathbf{e}_3$ exactly if $x$ lies above $y$ on a vertical line. As in the computation of @eq:oint-gauss, the sign of the point is that of
$$ \det(-\mathbf{e}_3, -x', y') = \det(\mathbf{e}_3, x', y') = (x' \times y')_z . $$
Here $K$ is the upper curve, so this is the sign of the crossing. At a point over $\mathbf{e}_3$ the curve $L$ is the upper one, and the sign is that of $\det(\mathbf{e}_3, -x', y') = \det(\mathbf{e}_3, y', x') = (y' \times x')_z$. It is again the sign of the crossing. The degree is the sum over the preimages of each regular value.
:::

The crossings of $K$ with $K$ do not count. A diagram with a vertical tangent, with a corner over a side or with three curves at one point has no clear crossings. For a polygon we avoid this as in @alg:mint-ray-parity: the direction $\mathbf{w} = (\varepsilon, \varepsilon^2, -1)$ is good for all small $\varepsilon > 0$, and only signs are needed.

Let $ab$ be a side of $K$ and $cd$ a side of $L$. The differences $y - x$ for $x \in ab$ and $y \in cd$ fill a parallelogram with the corners
$$ \mathbf{p}_0 = c - a , \quad \mathbf{p}_1 = c - b , \quad \mathbf{p}_2 = d - b , \quad \mathbf{p}_3 = d - a , $$ {#eq:oint-parallelogram}
in the order of the orientation of $ab \times cd$. The degree of $\lambda$ is the number of these parallelograms that the ray from $\mathbf{0}$ in the direction $\mathbf{w}$ meets, with signs.

::: algorithm alg:oint-linking (The linking number of two polygons)
Input: disjoint closed polygons $K$ and $L$ in $\mathbb{R}^3$ with integer corners.

1. For each side $ab$ of $K$ and each side $cd$ of $L$ compute $\mathbf{p}_0, \dots, \mathbf{p}_3$ and the sign $\sigma$ of $\det(\mathbf{p}_0, \mathbf{p}_1, \mathbf{p}_2)$.
2. Compute the sign of $\mathbf{w} \cdot (\mathbf{p}_i \times \mathbf{p}_{i+1})$ for $i = 0, 1, 2, 3$, with $\mathbf{p}_4 = \mathbf{p}_0$. For $\mathbf{n} = (n_1, n_2, n_3)$ the sign of $\mathbf{w} \cdot \mathbf{n}$ is that of the first number in the list $-n_3, n_1, n_2$ that is not $0$.
3. If all four signs are $\sigma$ and $\sigma \neq 0$, add $\sigma$ to the sum.

Output: the sum, which is $\operatorname{lk}(K, L)$.
:::

*Why it is correct.* Let $\sigma \neq 0$. Then the parallelogram lies in a plane that does not contain $\mathbf{0}$. So no $\mathbf{p}_i \times \mathbf{p}_{i+1}$ is $\mathbf{0}$, and the sign in step 2 is the sign for all small $\varepsilon > 0$. The cone over the parallelogram is the set of $\mathbf{v}$ for which the four numbers $\mathbf{v} \cdot (\mathbf{p}_i \times \mathbf{p}_{i+1})$ have the sign $\sigma$ or are $0$. So step 3 finds the parallelograms that the ray meets, and it meets them in the interior. If $\sigma = 0$, the plane contains $\mathbf{0}$, or the sides $ab$ and $cd$ are parallel. Then the parallelogram lies in a plane through $\mathbf{0}$, and $\mathbf{w}$ is not in this plane for small $\varepsilon$. A polygon has corners, but we can round them in small neighbourhoods. This changes neither the linking number nor the crossings with the ray. The orientation of the parallelogram agrees with that of $\lambda$, since $\det(\mathbf{p}_0, \mathbf{p}_1, \mathbf{p}_2) = \det(\mathbf{p}_0, a - b, d - c)$ is $\det(r, \partial_s r, \partial_t r)$.

```go file=examples/G9/index/linking.go region=linking
// down returns the sign of the product w.(p x q) for the direction
// w = (e, e*e, -1), for all small e > 0.
func down(p, q Vec) int {
    n := p.cross(q)
    switch {
    case n[2] != 0:
        return -sign(n[2])
    case n[0] != 0:
        return sign(n[0])
    }
    return sign(n[1])
}

// crossing returns the sign with which the segment ab passes over the
// segment cd, seen from above, and 0 if it does not pass over it.
func crossing(a, b, c, d Vec) int {
    p := [4]Vec{c.sub(a), c.sub(b), d.sub(b), d.sub(a)}
    s := sign(p[0].cross(p[1]).dot(p[2]))
    for i := range p {
        if down(p[i], p[(i+1)%4]) != s {
            return 0
        }
    }
    return s
}

// Linking returns the linking number of two disjoint closed polygons.
func Linking(k, l Polygon) (int, error) {
    if err := check(k, l); err != nil {
        return 0, err
    }
    sum := 0
    for i, a := range k {
        for j, c := range l {
            sum += crossing(a, k[(i+1)%len(k)], c, l[(j+1)%len(l)])
        }
    }
    return sum, nil
}
```

The function `check` tests that the polygons are disjoint and that the coordinates are at most $2^{19}$. Then the differences are at most $2^{20}$ and the determinants at most $6 \cdot 2^{60} < 2^{63}$, so integers of 64 bits are enough. The time is proportional to the product of the numbers of sides. Take two parallel curves on a torus that run once around it the long way and $n$ times the short way, like a right-handed screw. The test finds the linking number $n$ for $n = 1, \dots, 10$, and $-n$ if one curve changes its direction.

::: example ex:oint-whitehead (The Whitehead link)
In @fig:oint-crossings (c) we follow $L$. It passes under $K$, over $K$, over $K$ and under $K$, with the signs of the figure. The two crossings with $K$ above have the signs $+1$ and $-1$, and so have the two with $L$ above. So $\operatorname{lk}(K, L) = 0$. For a polygon in this position the program gives $0$ too. But the two curves cannot be pulled apart. The linking number does not see this, and a proof needs a finer invariant than a degree. We do not give it here.
:::

*The integral.* The trapezoidal rule for @eq:oint-gauss is a second test, with rounded numbers. For the Hopf link of @ex:oint-hopf-link we get:

| Points on each curve | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- |
| Value | $-1.016089793938$ | $-1.000061891856$ | $-1.000000000938$ | $-1.000000000000$ |

## The index of a polynomial field

Let $V = (P, Q)$ be a field in the plane whose coefficients are integers, and $R$ a rectangle with rational corners. If $V$ has no zero on $\partial R$, then the winding number of $V$ along $\partial R$ is the sum of the indices of the zeros in $R$, by @lem:oint-direction. For a small $R$ around one zero it is the index of this zero.

To count the turns, watch how the curve $V(\partial R)$ crosses the positive $x$-axis, where $P > 0$ and $Q = 0$. It crosses upwards if $Q$ changes from negative to positive, and this counts $+1$. A change in the other direction counts $-1$. So we cut $\partial R$ into segments such that on each segment $P$ or $Q$ has one sign. Then
$$ 2 \cdot (\text{winding number}) = \sum_{\text{segments with } P > 0} \bigl( \operatorname{sign} Q(\text{end}) - \operatorname{sign} Q(\text{start}) \bigr) . $$ {#eq:oint-half-turns}
On a run of segments with $P > 0$ the sum telescopes. At both ends of the run $Q$ is not $0$, since there the next segment is one on which $Q$ has one sign.

*When does a polynomial have one sign on a segment?* Write it in the parameter $t \in [0, 1]$ as $\sum_i b_i \binom{n}{i} t^i (1 - t)^{n-i}$. If all coefficients $b_i$ are positive, then the polynomial is positive. The algorithm of de Casteljau gives the coefficients for both halves of the segment, with additions and divisions by $2$ only. When we halve again and again, the coefficients come close to the values on the small segments. So if $V \neq \mathbf{0}$ on $\partial R$, the search ends.

::: algorithm alg:oint-planar-index (The winding number of a polynomial field)
Input: polynomials $P$, $Q$ with integer coefficients, and a rectangle with rational corners.

1. For each side, counterclockwise, compute the coefficients $b_i$ of $P$ and of $Q$ on this side as fractions.
2. If all $b_i$ of $P$ are positive, return $\operatorname{sign} Q(1) - \operatorname{sign} Q(0)$. If they are all negative, or if all $b_i$ of $Q$ have the same sign, return $0$.
3. In the other cases halve the segment, apply step 2 to both halves, and add the results. After too many steps report that $V$ has a zero on the boundary or near it.

Output: half of the sum over the four sides.
:::

```go file=examples/G9/index/planar.go region=planar
// Winding returns the winding number of the field (p, q) along the boundary
// of the box, counterclockwise. If the field has finitely many zeros in the
// box and none on its boundary, this is the sum of their indices.
func Winding(p, q Poly, b Box) (int, error) {
    corners := [5][2]*big.Rat{{b.X0, b.Y0}, {b.X1, b.Y0}, {b.X1, b.Y1}, {b.X0, b.Y1}, {b.X0, b.Y0}}
    sum := 0
    for i := 0; i < 4; i++ {
        n := max(p.degree(), q.degree())
        s, err := halfTurns(p.side(corners[i], corners[i+1], n), q.side(corners[i], corners[i+1], n), 0)
        if err != nil {
            return 0, err
        }
        sum += s
    }
    return sum / 2, nil
}

// halfTurns adds the changes of the sign of q over the parts of a segment on
// which p is positive. The arguments are Bernstein coefficients.
func halfTurns(p, q []*big.Rat, depth int) (int, error) {
    if s := oneSign(p); s > 0 {
        return q[len(q)-1].Sign() - q[0].Sign(), nil
    } else if s < 0 || oneSign(q) != 0 {
        return 0, nil
    }
    if depth == MaxDepth {
        return 0, ErrZero
    }
    p0, p1 := halves(p)
    q0, q1 := halves(q)
    s0, err := halfTurns(p0, q0, depth+1)
    if err != nil {
        return 0, err
    }
    s1, err := halfTurns(p1, q1, depth+1)
    return s0 + s1, err
}

// oneSign returns 1 or -1 if all coefficients have this sign, and else 0.
func oneSign(c []*big.Rat) int {
    s := c[0].Sign()
    for _, x := range c {
        if x.Sign() != s {
            return 0
        }
    }
    return s
}

// halves is the algorithm of de Casteljau for the parameter 1/2.
func halves(c []*big.Rat) (left, right []*big.Rat) {
    n := len(c)
    row := append([]*big.Rat{}, c...)
    left, right = make([]*big.Rat, n), make([]*big.Rat, n)
    half := big.NewRat(1, 2)
    for k := 0; k < n; k++ {
        left[k], right[n-1-k] = row[0], row[n-1-k]
        for i := 0; i < n-1-k; i++ {
            m := new(big.Rat).Add(row[i], row[i+1])
            row[i] = m.Mul(m, half)
        }
    }
    return left, right
}
```

For $z^k$ and $\bar{z}^k$ with $k \leq 5$ the test finds the indices of @ex:oint-powers, on a rectangle that is not symmetric. It also finds the index $0$ of $(x^2, y)$.

::: example ex:oint-cubic (Nine zeros)
The field $(x^3 - x, \, y^3 - y)$ has the nine zeros $(x, y)$ with $x, y \in \{-1, 0, 1\}$. The derivative is diagonal with the entries $3x^2 - 1$ and $3y^2 - 1$. So the index is $1$ at the centre and at the four corners, and $-1$ at the other four points. The program finds the same nine numbers from small squares, and their sum is $1$. On the boundary of the square $[-2, 2]^2$ the field points outward, and the program finds the winding number $1$ there too.
:::

::: check chk:oint-computing
1. Change the direction of both curves in @fig:oint-crossings (a). What is the new sign? What if you change only one direction, or look at the crossing from below?
2. Why is the number of crossings between two closed curves in a diagram even?
3. In step 2 of @alg:oint-planar-index both $P$ and $Q$ are positive on a segment. Which contribution does it give, and why is it correct?
:::
