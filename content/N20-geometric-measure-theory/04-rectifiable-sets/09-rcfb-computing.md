---
title: Computing beta numbers and projections
---

## Beta numbers of a finite set

For a finite set of points in the plane the infimum in @eq:rcfb-beta is a minimum over finitely many lines. A strip contains the points if and only if it contains their convex hull. The thinnest strip around a convex polygon has an edge of the polygon on its boundary. For if both boundary lines touch the polygon only at one corner each, then a small rotation in one of the two directions makes the strip thinner. The best line $\Lambda$ is the middle line of the strip.

::: algorithm alg:rcfb-beta (Beta numbers on dyadic squares)
Input: a finite set $P \subset \mathbb{R}^2$ and a level $k$. Output: the numbers $\beta_P(Q)$ for all dyadic squares $Q$ of level $k$ with $P \cap 3Q \ne \emptyset$.
1. For each point find its square of level $k$. Add the point to the lists of this square and of its eight neighbors.
2. For each list compute the convex hull.
3. For each edge of the hull compute the largest distance of a corner from the line of the edge. The smallest of these numbers is the width $w$.
4. Return $\beta_P(Q) = \frac{w}{2 \ell(Q)}$. If all points of the list lie on one line, return $0$.
:::

The function `Hull` finds the corners of the convex hull in their order. Steps 1, 3 and 4 are the following two pieces.

```go file=examples/N20/rectifiable/rectifiable.go region=hull
// Point is a point of the plane.
type Point struct{ X, Y float64 }

// cross is twice the signed area of the triangle a, b, c.
func cross(a, b, c Point) float64 {
    return (b.X-a.X)*(c.Y-a.Y) - (b.Y-a.Y)*(c.X-a.X)
}

// Width returns the least width of a strip that holds the corners h of a
// convex polygon. The best strip has one edge of h on its boundary.
func Width(h []Point) float64 {
    if len(h) < 3 {
        return 0
    }
    best := math.Inf(1)
    for i, a := range h {
        b, far := h[(i+1)%len(h)], 0.0
        for _, c := range h {
            far = max(far, math.Abs(cross(a, b, c)))
        }
        best = min(best, far/math.Hypot(b.X-a.X, b.Y-a.Y))
    }
    return best
}
```

```go file=examples/N20/rectifiable/rectifiable.go region=beta
// Beta returns the beta number of p for each half-open dyadic square of the
// side 2^-k whose triple meets p. The key is the lower left corner times 2^k.
func Beta(p []Point, k int) map[[2]int]float64 {
    scale := math.Ldexp(1, k)
    near := map[[2]int][]Point{}
    for _, v := range p {
        i, j := int(math.Floor(v.X*scale)), int(math.Floor(v.Y*scale))
        for a := -1; a <= 1; a++ {
            for b := -1; b <= 1; b++ {
                q := [2]int{i + a, j + b}
                near[q] = append(near[q], v)
            }
        }
    }
    beta := map[[2]int]float64{}
    for q, s := range near {
        beta[q] = Width(Hull(s)) / 2 * scale
    }
    return beta
}

// LevelSum returns the sum of beta^2 times the side over the squares of level k.
func LevelSum(p []Point, k int) float64 {
    sum := 0.0
    for _, b := range Beta(p, k) {
        sum += b * b
    }
    return math.Ldexp(sum, -k)
}
```

::: example ex:rcfb-level-sums (Two level sums)
The program computes $S_k = \sum_Q \beta_P(Q)^2 \ell(Q)$ over the squares of level $k$. The first set has $2048$ points on the unit circle with equal distances. The second set has the $4096$ corners of the squares of level $5$ of $F$.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| circle | $6.0790$ | $2.6775$ | $0.4217$ | $0.0959$ | $0.0219$ | $0.0052$ | $0.0011$ |
| four corners | $2.2476$ | $2.3721$ | $2.7432$ | $2.3633$ | $2.7228$ | $2.3285$ | $2.6436$ |

For the circle the quotient of two neighbors in the row comes close to $\frac14$, the factor of @ex:rcfb-beta-circle. The sum over all levels $k \ge 0$ is about $9.30$. For the four corners there is no decay, and each further level adds more than $2$.
:::

A finite set has $\beta^2(P) < \infty$ in all cases, so the table does not prove anything about $F$. The points represent $F$ only at scales that are larger than $4^{-5} = 2^{-10}$. In the same way, the points on the circle have a distance of about $0.003$, and levels with $2^{-k}$ near this number say nothing about the circle.

## Exact projections

Let $p, q \ge 0$ be whole numbers, not both $0$. The stage $F_k$ consists of $4^k$ squares with the lower left corners $4^{-k}(a, b)$, where the digits of $a$ and $b$ in base $4$ are $0$ or $3$. The map $(x, y) \mapsto 4^k (px + qy)$ sends such a square to the interval $[pa + qb, \, pa + qb + p + q]$ with whole ends. So the length of the union is a whole number, and the program finds it without rounding. The length of the projection of $F_k$ in the direction $(p, q)$ is this number divided by $4^k \sqrt{p^2 + q^2}$.

```go file=examples/N20/rectifiable/rectifiable.go region=shadow
// Shadow returns the length of the projection of the stage F_k in the direction
// (p, q), with p, q >= 0, times the whole number 4^k and times |(p, q)|.
func Shadow(k, p, q int) int {
    digits := []int{0} // the corners of the k-th stage of C, times 4^k
    for i := 0; i < k; i++ {
        var next []int
        for _, a := range digits {
            next = append(next, 4*a, 4*a+3)
        }
        digits = next
    }
    var left []int // the left ends of the projected squares
    for _, a := range digits {
        for _, b := range digits {
            left = append(left, p*a+q*b)
        }
    }
    sort.Ints(left)
    total, end := 0, 0
    for _, x := range left {
        total += x + p + q - max(x, end)
        end = x + p + q
    }
    return total
}
```

::: example ex:rcfb-projection-table (Four directions)
The table has the length of the projection of $F_k$ in four directions.

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(1, 0)$ | $0.5000$ | $0.2500$ | $0.1250$ | $0.0625$ | $0.0313$ | $0.0156$ |
| $(1, 1)$ | $1.0607$ | $0.7955$ | $0.5966$ | $0.4475$ | $0.3356$ | $0.2517$ |
| $(1, 3)$ | $1.1068$ | $0.9487$ | $0.8103$ | $0.6917$ | $0.5905$ | $0.5040$ |
| $(1, 2)$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ |

The first row is $2^{-k}$, the second is $\sqrt2 \, (\frac34)^k$, and the last is $\frac{3}{\sqrt5}$ at each stage. The mean over all angles goes down slowly. For the stages $1$ to $6$ it is $1.050$, $0.928$, $0.844$, $0.779$, $0.726$ and $0.683$.
:::

By @thm:rcfb-four-corner the lengths tend to $|p_\theta(F)| = 0$ for almost every $\theta$, and so the mean tends to $0$ by dominated convergence (@thm:mct-dominated). The theorem gives no speed, and the table suggests that the speed is small.

::: check chk:rcfb-computing
1. Why does @alg:rcfb-beta put each point into nine lists?
2. Why does the length of the projection of $F_k$ tend to $|p_\theta(F)|$?
3. The program gives $\beta = 0$ for the four points $(0, 0), (1, 1), (2, 2), (3, 3)$. Which line of step 4 is this?
:::
