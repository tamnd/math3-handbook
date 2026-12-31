---
title: Computing
---

A computer can look for the least mass on a grid. In codimension $1$ the problem is a linear program, and at least one of its solutions has whole multiplicities. Its dual is a calibration.

Take a box in $\mathbb{R}^{m+1}$ that is cut into unit cubes $s$ with facets $e$. A chain is a number for each facet. Let $D$ be the matrix with one row for each facet and one column for each cube. We put $D_{es} = \pm 1$ if $e$ belongs to the boundary of $s$, with the sign of the orientation, and $0$ otherwise. Let $c$ be a chain with whole numbers. The chains with the same boundary in the box are $c + Dy$ with a vector $y$ on the cubes.

::: proposition prop:fefl-grid (Least mass on a grid) {lean="none: a statement about our grid chains, and the Go tests check it"}
1. If $w$ is a chain with $|w_e| \le 1$ and $D^{\mathsf T} w = 0$, then $\sum_e |(c + Dy)_e| \ge \sum_e w_e c_e$ for each real $y$.
2. The least value of $\sum_e |(c + Dy)_e|$ over real $y$ is attained by a $y$ with whole entries.
:::

::: proof
1. The left side is at least $\sum_e w_e (c + Dy)_e = \sum_e w_e c_e + \sum_s (D^{\mathsf T} w)_s \, y_s$, and the last sum is $0$.

2. The function is piecewise linear and bounded below, so it has a minimum at some real $y$. For $t \in [0, 1)$ let $y^t_s$ be the largest whole number that is at most $y_s + t$. Each facet lies in at most two cubes, and then with opposite signs. So $(c + Dy)_e = \pm (a - b)$, where $a = y_s \pm c_e$ and $b = y_{s'}$, or $b = 0$. Because $c_e$ is whole, $(c + Dy^t)_e = \pm (a^t - b^t)$. For all $t$ this difference has the same sign or is $0$, and its mean over $t$ is $\pm (a - b)$. So the mean over $t$ of the masses of $c + Dy^t$ is the mass of $c + Dy$. Hence some $y^t$ is as good as $y$.
:::

The form $w$ is a calibration on the grid. The condition $D^{\mathsf T} w = 0$ says that it is closed, and $|w_e| \le 1$ says that its comass is at most $1$. In part 2 each row of $D$ has at most one entry $1$ and one entry $-1$. Such a matrix is *totally unimodular*: each square block has the determinant $0$ or $\pm 1$ (@exr:fefl-unimodular).

::: algorithm alg:fefl-lp (Least mass by a linear program)
Input: $D$ and a whole chain $c$. Output: a chain $c + Dy$ of least mass, and a form $w$ that proves it.

1. Write $c + Dy = p - q$ with vectors $p, q \ge 0$. The aim is the least $\sum_e (p_e + q_e)$.
2. Start with $y = 0$, where $p$ and $q$ are the positive and the negative part of $c$. This is a corner of the program.
3. While a variable at $0$ has a negative price, let it grow until another variable becomes $0$, and exchange the two. Of all candidates take the first one.
4. Return $p - q$ and the form $w_e = 1 - \text{price of } p_e$.
:::

At the end the prices $1 - w_e$ of $p_e$ and $1 + w_e$ of $q_e$ are not negative, and the price $(D^{\mathsf T} w)_s$ of $y_s$ is $0$. So $w$ satisfies part 1, with equality. The rule in step 3 is due to Bland, and it prevents an endless loop. The program computes with exact fractions:

```go file=examples/N20/plateau/plateau.go region=simplex
// Simplex improves a corner of the program until no price is negative. The
// table t has one row for each equation and a last row for the prices. Its
// last column holds the values of the variables in base.
func Simplex(t [][]*big.Rat, base []int) {
    prices, last := t[len(base)], len(t[0])-1
    for {
        in := 0
        for in < last && prices[in].Sign() >= 0 {
            in++
        }
        if in == last {
            return
        }
        out := -1
        best := new(big.Rat)
        for i := range base {
            if t[i][in].Sign() <= 0 {
                continue
            }
            q := new(big.Rat).Quo(t[i][last], t[i][in])
            if out < 0 || q.Cmp(best) < 0 || q.Cmp(best) == 0 && base[i] < base[out] {
                out, best = i, q
            }
        }
        pivot(t, out, in)
        base[out] = in
    }
}
```

::: example ex:fefl-grid-values (Values on grids)
Take the cube of side $2$ without its lid, with the area $20$. The program returns the lid, with the area $4$. For two parallel squares of side $3$ at the distance $h$ the tube has the area $12h$, and the two squares have $18$. The program finds $12, 18, 18$ for $h = 1, 2, 3$. For $c$ in the plane from $(0, 0)$ to $(3, 4)$ it finds $7$.
:::

::: pitfall pit:fefl-grid (The grid has its own mass)
The segment from $(0, 0)$ to $(3, 4)$ has the length $5$, and the grid value $7$ does not improve on finer grids. The program solves the problem of Plateau for another area, in which slanted pieces cost more. The value on the grid is only an upper bound for the least mass.
:::

If a facet lies in two cells with equal signs, whole solutions can fail. Take the five triangles with the corners $i, i+1, i+2$ modulo $5$. They form a Möbius strip. Let $c$ be the closed path through the five edges from $i$ to $i + 1$, and let each edge cost $1$. Then $y_s = -\frac12$ for all triangles gives the boundary of the strip with the multiplicity $\frac12$ and the mass $\frac52$. The best whole chain has the mass $3$. The block of $D$ for the five inner edges has the determinant $2$. In codimension $2$ or more a facet can lie in many cells, and the proof of part 2 fails in the same way.

::: check chk:fefl-computing
1. Give a form $w$ that proves the value $18$ for two squares of side $3$ at the distance $h = 3$ with opposite orientations. Its values may be fractions.
2. What are $p$, $q$ and the sum in step 2 if $c \ge 0$?
3. In the strip of five triangles, find a closed path of three edges that is $c + Dy$ for a whole $y$.
:::
