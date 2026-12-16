---
title: Projective planes by computer
---

The cross product makes the projective plane easy to program. A point and a line are both a vector of three numbers, and one function computes both the join of two points and the meet of two lines. The package examples/G2/projective does this over $\mathbb{F}_p$ for a prime $p$, where each computation is exact. Over $\mathbb{Q}$ the same functions work with vectors of integers, since the cross product of two integer vectors is an integer vector.

## Join and meet

A point $[x : y : z]$ has $p - 1$ vectors over $\mathbb{F}_p$. To compare two points, the program scales each vector so that its last nonzero coordinate is $1$. Two vectors give the same point exactly when they scale to the same vector.

::: algorithm alg:rpp-join-meet (Join and meet)
1. given two vectors $u$ and $v$, compute $w = u \times v$ with each coordinate modulo $p$
2. if $w = 0$, report that $u$ and $v$ are the same point, or the same line
3. otherwise scale $w$ so that its last nonzero coordinate is $1$, and return it
:::

By @thm:rpp-join-meet the result is the line through two points, or the common point of two lines. The scaling uses the inverse modulo $p$, which the program computes by Fermat's little theorem as $a^{p-2}$.

```go file=examples/G2/projective/projective.go region=join-meet
// Cross returns the cross product of u and v modulo P. For two distinct points
// it is the line through them; for two distinct lines it is their common
// point. It is the zero vector exactly when u and v are the same point.
func (pl Plane) Cross(u, v Vec) Vec {
    return Vec{
        pl.mod(u[1]*v[2] - u[2]*v[1]),
        pl.mod(u[2]*v[0] - u[0]*v[2]),
        pl.mod(u[0]*v[1] - u[1]*v[0]),
    }
}

// Dot returns u . v modulo P. A point x lies on a line l when Dot(l, x) = 0.
func (pl Plane) Dot(u, v Vec) int {
    return pl.mod(u[0]*v[0] + u[1]*v[1] + u[2]*v[2])
}

// Normalize scales v so that its last nonzero coordinate is 1. Two vectors
// give the same point exactly when they normalize to the same vector.
func (pl Plane) Normalize(v Vec) Vec {
    for i := 2; i >= 0; i-- {
        if pl.mod(v[i]) != 0 {
            s := pl.inv(v[i])
            return Vec{pl.mod(v[0] * s), pl.mod(v[1] * s), pl.mod(v[2] * s)}
        }
    }
    return Vec{}
}
```

Three points are collinear when the dot product of the join of two of them with the third is $0$. This is the determinant test of @thm:rpp-collinear-det.

## The points of $\mathbf{P}^2(\mathbb{F}_p)$

Each point has exactly one scaled vector. If $z \ne 0$ it is $(x, y, 1)$. If $z = 0$ and $y \ne 0$ it is $(x, 1, 0)$. Otherwise it is $(1, 0, 0)$.

::: algorithm alg:rpp-enumerate (Points and lines of the plane over a prime field)
1. list $(x, y, 1)$ for all $x, y$ in $\mathbb{F}_p$: the $p^2$ points of the chart $z \ne 0$
2. list $(x, 1, 0)$ for all $x$: the $p$ points at infinity other than $[1 : 0 : 0]$
3. list $(1, 0, 0)$
4. use the same list for the lines, and find the points on a line $l$ as the points $x$ with $l \cdot x = 0$
:::

The list has $p^2 + p + 1$ entries, as @thm:rpp-counts demands. The functions Points, Lines and LineOf of the package follow these steps. The lines need no separate list, since by @sec:rpp-duality a line has coordinates of the same kind as a point.

The tests check, for $p = 2$, $3$, $5$ and $7$, that there are $p^2 + p + 1$ points, that each line has $p + 1$ points, and that the cross product of any two distinct points is a line through both. For $p = 2$ they check that each point lies on three lines, as in the Fano plane.

## Checking the theorems

A configuration of Pappus is two lines $\ell$ and $m$, three points of $\ell$ and three points of $m$, none of them the common point. The program computes the three points $C_{ij}$ with four cross products each, and tests them with the determinant.

```go file=examples/G2/projective/projective.go region=pappus
// Pappus checks Pappus's theorem for the points a1, a2, a3 on one line and
// b1, b2, b3 on another, all six different from the common point. It
// returns true when the three cross points ai bj . aj bi are collinear.
func (pl Plane) Pappus(a, b [3]Vec) bool {
    x := func(i, j int) Vec {
        return pl.Cross(pl.Cross(a[i], b[j]), pl.Cross(a[j], b[i]))
    }
    return pl.Collinear(x(0, 1), x(0, 2), x(1, 2))
}
```

The test runs through all pairs of lines of $\mathbf{P}^2(\mathbb{F}_3)$ and $\mathbf{P}^2(\mathbb{F}_5)$, with all ordered triples of points on each. That is $2808$ configurations over $\mathbb{F}_3$ and $1674000$ over $\mathbb{F}_5$. Over $\mathbb{F}_7$ it takes the lines $z = 0$ and $y = 0$, with $44100$ configurations. Pappus's theorem holds in each. A second test checks Desargues's theorem for all pairs of triangles in perspective from the point $[0 : 0 : 1]$: $2160$ of them over $\mathbb{F}_3$ and $612000$ over $\mathbb{F}_5$.

These checks prove nothing new, since @thm:rpp-desargues and @thm:rpp-pappus cover all fields. They test the program. A search of the same kind, with far more cleverness, showed that no plane of order $10$ exists [@lam1991].

::: check chk:rpp-compute
1. Scale the vector $(2, 4, 3)$ of $\mathbb{F}_5^3$ so that its last nonzero coordinate is $1$.
2. Over $\mathbb{F}_5$, find the line through the points $(1, 2, 1)$ and $(3, 0, 1)$ with @alg:rpp-join-meet.
3. How many Pappus configurations does one pair of lines of $\mathbf{P}^2(\mathbb{F}_5)$ give?
:::
