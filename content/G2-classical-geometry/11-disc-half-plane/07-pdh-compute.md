---
title: Pictures by computer
---

The figures of this chapter are drawn from a few formulas: the inversion in a triple, the line through two points and the distance. The package examples/G2/disc holds them in Go, with the package examples/G2/hyper of Chapter 10 for the hyperboloid. Its tests check that the hyperboloid, the disc and the half-plane give the same distances.

## Inversion in a triple

A generalized circle is stored as its triple $(A, B, C)$, so that circles and lines need no separate cases. The formula of @sec:pdh-inversion gives the inversion and the reflection at once.

::: algorithm alg:pdh-inversion (Inversion in a generalized circle)
1. given the triple $(A, B, C)$ and a point $z$, let $w = \overline{z}$
2. compute the denominator $A w + \overline{B}$; if it is $0$, then $z$ is the centre and the image is $\infty$
3. return $-(B w + C) / (A w + \overline{B})$
:::

```go file=examples/G2/disc/disc.go region=invert
```

The function Value gives the left side $A|z|^2 + \overline{B} z + B \overline{z} + C$, which the tests use to check that a point lies on a circle. They also check that each inversion is an involution and that it fixes each circle orthogonal to its circle (@thm:pdh-orthogonal-fixed).

## The line through two points

A line of $\mathbb{D}$ has a triple $(A, B, A)$, and the point $z$ lies on it when
$$A (1 + |z|^2) + 2 \operatorname{Re} B \operatorname{Re} z + 2 \operatorname{Im} B \operatorname{Im} z = 0.$$
This says that the vector $(A, \operatorname{Re} B, \operatorname{Im} B)$ is orthogonal to the lift $\lambda(z) = (1 + |z|^2, 2 \operatorname{Re} z, 2 \operatorname{Im} z)$. So the line through $z$ and $w$ comes from a cross product. Up to the factor $1 - |z|^2$ and the order of the coordinates, the lift is the point $\sigma^{-1}(z)$ of the hyperboloid, and the cross product is the normal $n$ of @prop:hyb-unique-line.

::: algorithm alg:pdh-geodesic (The line through two points of the disc)
1. given distinct points $z$ and $w$ of $\mathbb{D}$, compute $c = \lambda(z) \times \lambda(w)$
2. return the triple $(c_1, c_2 + i c_3, c_1)$; it is a diameter when $c_1 = 0$
3. to draw the arc, take the centre $-B/A$ and the radius $\sqrt{|B|^2 - A^2}/|A|$ when $A \ne 0$, and the arc between the two points of the circle inside $\mathbb{D}$
:::

```go file=examples/G2/disc/disc.go region=geodesic
```

The same formula works when $z$ or $w$ lies on the unit circle, since the lift of an ideal point is defined. The figures use it to draw the whole line from end to end.

## The tiling

The tiling $\{p, q\}$ is built from one tile by reflections in sides, as the proof of @thm:pdh-tilings builds it. The program does not know Poincaré's theorem. It only removes repeated tiles, which it finds by their centres.

::: algorithm alg:pdh-tiling (The tiling by reflections)
1. given $p$ and $q$ with $1/p + 1/q < 1/2$, compute $R$ with $\cosh R = \cot(\pi/p) \cot(\pi/q)$ and put the first tile at $0$ with the vertices $\tanh(R/2) e^{2\pi i k/p}$
2. let the front be the list of the tiles of depth $k$, starting with the first tile
3. for each tile of the front and each of its sides, compute the line of the side by @alg:pdh-geodesic and invert the centre of the tile in it
4. if no tile has its centre within $10^{-6}$ of the image, add the inverted tile to the list and to the next front
5. repeat from step 3 with the next front, $k + 1$ times for the depth $k + 1$
:::

```go file=examples/G2/disc/disc.go region=tiling
```

For $\{7, 3\}$ the program finds $1$, $8$, $29$, $85$, $232$ and $617$ tiles to the depths $0$ to $5$. The layers have $7$, $21$, $56$, $147$ and $385$ tiles, which is $7$ times the Fibonacci numbers $1$, $3$, $8$, $21$, $55$. Each layer is about $2.6$ times the one before it, which is the exponential growth of @prop:pdh-circumference seen in the tiles. The test checks these counts, and checks that all the sides of all the tiles have the same hyperbolic length. The check for a repeated tile compares each new centre with all the tiles, so the cost grows like the square of the number of tiles; for a few thousand tiles this is still fast.

The centres near the unit circle need care. Two points with $|z| = 1 - \varepsilon$ have a hyperbolic distance that the formula of @prop:pdh-distance-disc computes from $1 - |z|^2 \approx 2\varepsilon$, and a rounding error of $10^{-16}$ in $|z|^2$ is a relative error of $10^{-16}/\varepsilon$ there. At the depth $5$ the centres have $\varepsilon$ above $10^{-3}$, so the test for repeats is safe. For deep tilings a program should store the tiles as matrices of $\mathrm{O}^+(2,1)$, as in Chapter 10, and project only to draw.

::: check chk:pdh-compute
1. Find the line of $\mathbb{D}$ through $0$ and $1/2$ with @alg:pdh-geodesic.
2. Find the line of $\mathbb{D}$ through $1/2$ and $i/2$ with @alg:pdh-geodesic, and give its centre and radius.
:::
