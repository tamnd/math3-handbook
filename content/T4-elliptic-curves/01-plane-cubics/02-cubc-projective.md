---
title: The projective plane over a field
---

The vertical line $x = 3$ meets $y^2 = x^3 - 2$ in two points of the plane. To find the third we add points at infinity to the plane, one for each direction of lines. The construction works over every field, and over a finite field it gives a finite plane whose points can be listed.

## Lines through the origin

A1 described a point $(x, y)$ of the plane by the homogeneous coordinates $(x, y, 1)$, or any multiple $(\lambda x, \lambda y, \lambda)$ with $\lambda \neq 0$ (@def:homogeneous-coordinates). The multiples of a nonzero vector form a line through the origin of $K^3$. The new idea is to take all these lines as points, including those in the plane $z = 0$.

::: definition def:cubc-projective-plane (Projective plane)
Let $K$ be a field. The **projective plane over a field** $K$ is the set $\mathbb{P}^2(K)$ of the subspaces of dimension 1 of $K^3$. The subspace spanned by a nonzero vector $(x, y, z)$ is written $[x : y : z]$, and $x$, $y$, $z$ are its homogeneous coordinates. A line of $\mathbb{P}^2(K)$ is the set of the points contained in a subspace of dimension 2 of $K^3$, that is the set of $[x : y : z]$ with
$$ aX + bY + cZ = 0 $$
for some $(a, b, c) \neq (0, 0, 0)$.
:::

So $[x : y : z] = [\lambda x : \lambda y : \lambda z]$ for every $\lambda \neq 0$, and $[0 : 0 : 0]$ is not a point. For instance $[1 : 2 : 2] = [1/2 : 1 : 1] = [3 : 6 : 6]$. The projective line $\mathbb{P}^1(K)$ is the set of the subspaces of dimension 1 of $K^2$, with points $[s : t]$.

Two distinct points $[p]$ and $[q]$ of $\mathbb{P}^2(K)$ span a subspace of dimension 2, so they lie on exactly one line. Its points are $[sp + tq]$ with $[s : t] \in \mathbb{P}^1(K)$. Two distinct subspaces of dimension 2 of $K^3$ meet in a subspace of dimension $2 + 2 - 3 = 1$, so two distinct lines meet in exactly one point. Parallel lines do not exist.

## The affine plane and the line at infinity

A point $[x : y : z]$ with $z \neq 0$ equals $[x/z : y/z : 1]$, and the pair $(x/z, y/z)$ does not depend on the choice of the coordinates. So
$$ K^2 \to \mathbb{P}^2(K) , \qquad (x, y) \mapsto [x : y : 1] $$
is a bijection onto the points with $z \neq 0$. We call this image the affine chart $z \neq 0$, and we identify it with $K^2$. The remaining points, with $z = 0$, form the line $Z = 0$, the line at infinity of the chart. Its points $[x : y : 0]$ are the points at infinity.

@fig:cubc-chart shows the picture over $\mathbb{R}$, in the plane $y = 0$. A line through the origin that is not horizontal meets the line $z = 1$ in one point. The horizontal line meets it nowhere, and it is the point at infinity.

::: figure fig:cubc-chart {fig=t4-cubc-chart width=0.8}
A slice of $\mathbb{R}^3$ by the plane $y = 0$. Each line through the origin is a point of the projective plane. A line that is not horizontal meets the chart $z = 1$ in one point, such as $[1 : 0 : 2] = (1/2, 0)$ and $[-3 : 0 : 2] = (-3/2, 0)$. The horizontal line $z = 0$ meets the chart nowhere: it is the point $[1 : 0 : 0]$ at infinity. The unit circle meets each line in two opposite points.
:::

The affine line $ax + by + c = 0$ becomes the projective line $aX + bY + cZ = 0$. It has one point at infinity, $[b : -a : 0]$, which depends only on the direction $(b, -a)$ of the line. So parallel lines get the same point at infinity, and meet there. The vertical lines $x = c$ all pass through $[0 : 1 : 0]$.

## Finite planes

Over a finite field the projective plane is finite. Each point has exactly one representative of one of three shapes: $[x : y : 1]$, or $[x : 1 : 0]$, or $[1 : 0 : 0]$. To find it, divide by the last nonzero coordinate.

::: proposition prop:cubc-fp-plane (The plane over the field with two elements)
The projective plane $\mathbb{P}^2(\mathbb{F}_2)$ has seven points and seven lines. Each line has three points, and each point lies on three lines.
:::

::: proof
The points are the nonzero vectors of $\mathbb{F}_2^3$, since the only nonzero scalar is 1. There are $2^3 - 1 = 7$. A line $aX + bY + cZ = 0$ is given by a nonzero vector $(a, b, c)$, again up to the scalar 1, so there are seven lines. Each line is a subspace of dimension 2, with $2^2 - 1 = 3$ nonzero vectors. Each point $[p]$ lies on the lines $(a, b, c)$ with $ap_1 + bp_2 + cp_3 = 0$. These $(a, b, c)$ form a subspace of dimension 2, with three nonzero vectors.
:::

The three points of the line through $[p]$ and $[q]$ are $[p]$, $[q]$ and $[p + q]$. @fig:cubc-fano draws the plane with one line drawn as a circle. Over $\mathbb{F}_q$ the plane has $q^2 + q + 1$ points (@exr:cubc-pq-count).

::: figure fig:cubc-fano {fig=t4-cubc-fano width=0.6}
The seven points and seven lines of $\mathbb{P}^2(\mathbb{F}_2)$. Six lines are drawn straight. The seventh, $X + Y + Z = 0$, is the circle through $[1 : 1 : 0]$, $[0 : 1 : 1]$ and $[1 : 0 : 1]$. The line at infinity $Z = 0$ carries $[1 : 0 : 0]$, $[0 : 1 : 0]$ and $[1 : 1 : 0]$.
:::

## Homogeneous polynomials and curves

A polynomial $f(x, y)$ does not define a set of points of $\mathbb{P}^2(K)$, since the coordinates are fixed only up to a factor. The right polynomials are homogeneous.

::: definition def:cubc-projective-curve (Projective plane curve)
A **homogeneous polynomial** of degree $d$ in $K[X, Y, Z]$ is a nonzero sum of monomials $cX^iY^jZ^k$ with $i + j + k = d$. A **projective plane curve** $C$ of degree $d \geq 1$ over $K$ is given by a homogeneous polynomial $F$ of degree $d$, taken up to a nonzero factor in $K$. For a field $L$ that contains $K$, the points of $C$ over $L$ are
$$ C(L) = \{ [x : y : z] \in \mathbb{P}^2(L) : F(x, y, z) = 0 \} . $$
A curve of degree 1 is a line, a curve of degree 2 is a conic, and a curve of degree 3 is a **plane cubic**.
:::

The condition $F(x, y, z) = 0$ does not depend on the coordinates, because $F(\lambda x, \lambda y, \lambda z) = \lambda^d F(x, y, z)$. We write $C : F = 0$, and we often call $C$ the curve $F = 0$.

An affine equation $f(x, y) = 0$ of degree $d$ gives the homogeneous polynomial
$$ F(X, Y, Z) = Z^d f(X/Z, Y/Z) , $$
in which each monomial of $f$ of degree $e$ is multiplied by $Z^{d - e}$. Conversely $f(x, y) = F(x, y, 1)$. The affine points of $C$ are the solutions of $f = 0$, and its points at infinity are the $[x : y : 0]$ with $F(x, y, 0) = 0$. The polynomial $F(X, Y, 0)$ is the part of $f$ of top degree $d$.

::: example ex:cubc-weierstrass-infinity (The point at infinity of a Weierstrass cubic)
The curve $y^2 = x^3 + ax + b$ has the homogeneous form
$$ Y^2Z = X^3 + aXZ^2 + bZ^3 . $$
At $Z = 0$ it says $X^3 = 0$, so $X = 0$, and the only point at infinity is $[0 : 1 : 0]$. We call it $O$. It is the common point at infinity of the vertical lines, so the vertical line $x = 3$ meets $y^2 = x^3 - 2$ at $(3, 5)$, $(3, -5)$ and $O$. The same holds for $y^2 + y = x^3 - x$, with the form $Y^2Z + YZ^2 = X^3 - XZ^2$. In contrast, the circle $X^2 + Y^2 = Z^2$ has no real point at infinity, and the hyperbola $XY = Z^2$ has two, $[1 : 0 : 0]$ and $[0 : 1 : 0]$.
:::

The rest of the book uses this point $O$ for every curve with an equation of the shape $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$.

## Points over a finite field

Over $\mathbb{F}_p$ the points of a curve can be found by trying every point of the plane.

::: algorithm alg:cubc-proj (The points of a curve over a prime field)
1. given a homogeneous polynomial $F$ and a prime $p$
2. list the points of $\mathbb{P}^2(\mathbb{F}_p)$: $[x : y : 1]$ for $x, y \in \mathbb{F}_p$, then $[x : 1 : 0]$ for $x \in \mathbb{F}_p$, then $[1 : 0 : 0]$
3. for each point $[x : y : z]$ in the list
4. | if $F(x, y, z) = 0$ in $\mathbb{F}_p$, output $[x : y : z]$
:::

The Go package lists the plane and then filters it. The list has $p^2 + p + 1$ points, one for each line through the origin of $\mathbb{F}_p^3$:

```go file=examples/T4/cubic/cubic.go region=proj
// PlanePoints returns the p^2 + p + 1 points of the projective plane over
// F_p: first the points [x : y : 1] of the affine chart, then the points
// [x : 1 : 0] and [1 : 0 : 0] of the line at infinity. Every nonzero vector
// of F_p^3 is a nonzero multiple of exactly one of them.
func PlanePoints(p int64) []ProjPoint {
    var out []ProjPoint
    for y := range p {
        for x := range p {
            out = append(out, ProjPoint{x, y, 1})
        }
    }
    for x := range p {
        out = append(out, ProjPoint{x, 1, 0})
    }
    return append(out, ProjPoint{1, 0, 0})
}

// CurvePoints returns the points of the plane over F_p at which f vanishes.
func CurvePoints(f Cubic, p int64) []ProjPoint {
    var out []ProjPoint
    for _, q := range PlanePoints(p) {
        if f.Eval(q.X, q.Y, q.Z, p) == 0 {
            out = append(out, q)
        }
    }
    return out
}
```

::: example ex:cubc-f5-points (Six points over the field with five elements)
Over $\mathbb{F}_5$ the cubes are $0^3 = 0$, $1^3 = 1$, $2^3 = 3$, $3^3 = 2$ and $4^3 = 4$, and the squares are $0$, $1$ and $4$. So $x^3 + 1$ takes the values $1, 2, 4, 3, 0$ at $x = 0, 1, 2, 3, 4$. It is a nonzero square at $x = 0$ and $x = 2$, and 0 at $x = 4$. The affine points are $(0, 1)$, $(0, 4)$, $(2, 2)$, $(2, 3)$ and $(4, 0)$. With $O$ the curve has six points over $\mathbb{F}_5$. The test of the package finds the same six.
:::

::: check chk:cubc-projective
1. Which of $[2 : 4 : 6]$, $[1 : 2 : 3]$, $[-1 : -2 : 3]$ and $[1/3 : 2/3 : 1]$ are the same point of $\mathbb{P}^2(\mathbb{Q})$?
2. Find the point at infinity of the line $2x - 3y + 1 = 0$, and the point where the lines $x - y = 0$ and $x - y + 1 = 0$ meet.
3. Write the homogeneous form of $y^2 = x^3 - x$, and find its points at infinity.
:::
