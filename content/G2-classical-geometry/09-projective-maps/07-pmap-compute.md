---
title: Projective maps by computer
---

The package examples/G2/projective of Chapter 8 computes joins and meets over $\mathbb{F}_p$. This section adds three things to it: the projective map that sends four points to four points, the cross ratio, and a test of Pascal's theorem. Each computation is exact, and none needs a division until the last step.

## The map of four points

The proof of @thm:pmap-frame gives the following steps. The matrix of a projective map is fixed only up to a factor, so the program can use determinants in place of quotients.

::: algorithm alg:pmap-four-points (The projective map of four points)
1. given a frame $q_0, q_1, q_2, q_3$, compute $d = |q_0\, q_1\, q_2|$, and $a$, $b$, $c$ as the same determinant with $q_3$ in place of $q_0$, $q_1$ or $q_2$
2. if one of $d$, $a$, $b$, $c$ is $0$, report that three of the points lie on a line
3. let $Q$ be the matrix with the columns $a q_0$, $b q_1$, $c q_2$
4. to send a frame $p_0, \dots, p_3$ to $q_0, \dots, q_3$, build $P$ from the $p_i$ in the same way, and return $Q \operatorname{adj}(P)$
:::

By Cramer's rule, $d q_3 = a q_0 + b q_1 + c q_2$. So $Q$ maps $e_1$, $e_2$, $e_3$ to multiples of $q_0$, $q_1$, $q_2$, and $(1, 1, 1)$ to $d q_3$. The adjugate satisfies $P \operatorname{adj}(P) = (\det P) I$, so $\operatorname{adj}(P)$ is a multiple of $P^{-1}$ and needs no inverse. Its columns are cross products of pairs of rows of $P$.

```go file=examples/G2/projective/maps.go region=four-points
// FromFrame returns a matrix that maps the standard frame [1:0:0], [0:1:0],
// [0:0:1], [1:1:1] to the points q[0], q[1], q[2], q[3]. It returns false
// when three of the four points are collinear.
func (pl Plane) FromFrame(q [4]Vec) (Mat, bool) {
    // Write q[3] = (a q[0] + b q[1] + c q[2]) / d by Cramer's rule.
    d := pl.Det(Mat{q[0], q[1], q[2]})
    a := pl.Det(Mat{q[3], q[1], q[2]})
    b := pl.Det(Mat{q[0], q[3], q[2]})
    c := pl.Det(Mat{q[0], q[1], q[3]})
    if d == 0 || a == 0 || b == 0 || c == 0 {
        return Mat{}, false
    }
    // The columns are a q[0], b q[1] and c q[2].
    var m Mat
    for i := 0; i < 3; i++ {
        m[i] = [3]int{pl.mod(a * q[0][i]), pl.mod(b * q[1][i]), pl.mod(c * q[2][i])}
    }
    return m, true
}

// FourPoints returns the matrix of the projective map that sends p[i] to
// q[i] for i = 0, 1, 2, 3. It returns false unless both lists are frames.
func (pl Plane) FourPoints(p, q [4]Vec) (Mat, bool) {
    a, okA := pl.FromFrame(p)
    b, okB := pl.FromFrame(q)
    if !okA || !okB {
        return Mat{}, false
    }
    return pl.Mul(b, pl.Adj(a)), true
}
```

The same steps over float64 rectify a photograph. The program of @fig:pmap-opening sends the four corners of the floor to the four corners seen in the photograph. The inverse of this map sends each point of the photograph back to the floor, and so it turns the photograph into a plan with square tiles. You try this in @exr:pmap-rectify.

## The cross ratio

For four points of one line, the program needs the determinants $|x\, y|$ of @def:pmap-cross-ratio in some basis of the line. It does not choose a basis.

::: algorithm alg:pmap-cross-ratio (Cross ratio of four points)
1. given points $a$, $b$, $c$, $d$ of one line, compute $n = a \times b$, and choose $k$ with $n_k \ne 0$
2. for points $x$, $y$ of the line, use $(x \times y)_k$ in place of $|x\, y|$
3. return $(c \times a)_k\, (d \times b)_k$ times the inverse of $(c \times b)_k\, (d \times a)_k$ modulo $p$
:::

For $x$ and $y$ in the plane $W$ of the line, $x \times y$ is orthogonal to $W$. So $x \times y = |x\, y|\, m$ for one fixed vector $m \ne 0$, which depends on the basis. The factor $m_k$ occurs twice above and twice below, so it cancels.

```go file=examples/G2/projective/maps.go region=cross-ratio
// CrossRatio returns (A, B; C, D) for four points on one line, with A, B, C
// distinct and D different from A. For points x, y of the line, the cross
// product x × y is |x y| n for one fixed vector n, so the coordinate k of the
// cross product with n[k] != 0 gives the determinants up to one factor.
func (pl Plane) CrossRatio(a, b, c, d Vec) int {
    n := pl.Cross(a, b)
    k := 0
    for n[k] == 0 {
        k++
    }
    det := func(x, y Vec) int { return pl.Cross(x, y)[k] }
    num := det(c, a) * det(d, b)
    den := det(c, b) * det(d, a)
    return pl.mod(pl.mod(num) * pl.inv(den))
}
```

## Pascal's theorem

The points $[s^2 : st : t^2]$ of @prop:pmap-conic-parametrization give all $p + 1$ points of the conic $xz = y^2$. Each side of a hexagon is a cross product, and each meet of opposite sides is one more.

```go file=examples/G2/projective/maps.go region=pascal
// Pascal checks Pascal's theorem for the hexagon a[0], ..., a[5]. The side
// i joins a[i] and a[i+1]. It returns true when the three points where
// opposite sides meet are collinear.
func (pl Plane) Pascal(a [6]Vec) bool {
    side := func(i int) Vec { return pl.Cross(a[i], a[(i+1)%6]) }
    x := pl.Cross(side(0), side(3))
    y := pl.Cross(side(1), side(4))
    z := pl.Cross(side(2), side(5))
    return pl.Collinear(x, y, z)
}
```

## The tests

The tests check the program against the theorems of this chapter.

- For $p = 2$, $3$ and $5$, the test runs through all lists of four points. Step 2 of @alg:pmap-four-points rejects a list exactly when it is not a frame. The frames number $168$, $5616$ and $372000$, which is $p^3(p^3 - 1)(p^2 - 1)$, the order of $\mathrm{PGL}_3(\mathbb{F}_p)$. Each one is the image of the standard frame.
- For $p = 101$, it sends $1000$ random frames to random frames and checks the images.
- For $p = 13$, it takes $2000$ random quadruples on a line. It checks that a random projective map keeps the cross ratio, and the rules $x \mapsto 1/x$ and $x \mapsto 1 - x$ of @thm:pmap-six-values. It checks that the complete quadrangle of a random frame gives a harmonic quadruple, as in @prop:pmap-complete-quadrilateral.
- For $p = 7$ and $11$, it tests Pascal's theorem on every ordered hexagon of distinct points of the conic: $20160$ and $665280$ hexagons.

::: check chk:pmap-compute
1. Over $\mathbb{F}_5$, use @alg:pmap-four-points to send the standard frame to $[1:1:0]$, $[0:1:1]$, $[1:0:1]$, $[1:1:1]$.
2. Over $\mathbb{F}_7$, compute the cross ratio of $[0:1]$, $[1:0]$, $[1:1]$, $[3:1]$ on the line $\mathbf{P}^1$.
3. Why can the Pascal test not use $p = 3$? How many hexagons would it test for $p = 5$?
:::
