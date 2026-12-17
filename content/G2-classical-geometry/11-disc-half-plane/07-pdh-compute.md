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
// Invert returns the image of z under the inversion in g, or under the
// reflection in g when g is a line: z -> -(B conj(z) + C)/(A conj(z) + conj(B)).
// The centre of a circle goes to infinity, returned as cmplx.Inf().
func Invert(g GCircle, z complex128) complex128 {
    zc := cmplx.Conj(z)
    den := complex(g.A, 0)*zc + cmplx.Conj(g.B)
    if den == 0 {
        return cmplx.Inf()
    }
    return -(g.B*zc + complex(g.C, 0)) / den
}

// Value returns A|z|^2 + conj(B) z + B conj(z) + C, which is zero exactly on g.
func (g GCircle) Value(z complex128) float64 {
    return g.A*real(z*cmplx.Conj(z)) + 2*real(cmplx.Conj(g.B)*z) + g.C
}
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
// lift returns the vector (1 + |z|^2, 2 Re z, 2 Im z). A generalized circle
// with A = C passes through z when (A, Re B, Im B) is orthogonal to it.
func lift(z complex128) [3]float64 {
    return [3]float64{1 + real(z*cmplx.Conj(z)), 2 * real(z), 2 * imag(z)}
}

// Geodesic returns the line of the disc through the distinct points z and w:
// the generalized circle with A = C, orthogonal to the unit circle, whose
// vector (A, Re B, Im B) is the cross product of the lifts of z and w.
func Geodesic(z, w complex128) GCircle {
    u, v := lift(z), lift(w)
    c := hyper.Cross(hyper.Vec(u), hyper.Vec(v))
    return GCircle{c[0], complex(c[1], c[2]), c[0]}
}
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
// A Tile is a regular polygon of the tiling: its vertices and its centre.
type Tile struct {
    V      []complex128
    Centre complex128
}

// Tiling builds the tiling {p, q} of the disc, with 1/p + 1/q < 1/2, to the
// given depth. The first tile has its centre at 0. A tile of depth k + 1 is
// the reflection of a tile of depth k in one of its sides. Counts[k] is the
// number of tiles of depth at most k.
func Tiling(p, q, depth int) (tiles []Tile, counts []int) {
    coshR := 1 / (math.Tan(math.Pi/float64(p)) * math.Tan(math.Pi/float64(q)))
    rho := math.Tanh(math.Acosh(coshR) / 2) // the vertices in the disc
    first := Tile{Centre: 0}
    for k := range p {
        first.V = append(first.V, cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(p)))
    }
    tiles = []Tile{first}
    counts = []int{1}
    front := tiles
    for range depth {
        var next []Tile
        for _, t := range front {
            for k := range p {
                side := Geodesic(t.V[k], t.V[(k+1)%p])
                c := Invert(side, t.Centre)
                if seen(tiles, c) {
                    continue
                }
                n := Tile{Centre: c}
                for _, v := range t.V {
                    n.V = append(n.V, Invert(side, v))
                }
                tiles = append(tiles, n)
                next = append(next, n)
            }
        }
        front = next
        counts = append(counts, len(tiles))
    }
    return tiles, counts
}

// seen reports whether a tile of the list has its centre at c.
func seen(tiles []Tile, c complex128) bool {
    for _, t := range tiles {
        if DistDisc(t.Centre, c) < 1e-6 {
            return true
        }
    }
    return false
}
```

For $\{7, 3\}$ the program finds $1$, $8$, $29$, $85$, $232$ and $617$ tiles to the depths $0$ to $5$. The layers have $7$, $21$, $56$, $147$ and $385$ tiles, which is $7$ times the Fibonacci numbers $1$, $3$, $8$, $21$, $55$. Each layer is about $2.6$ times the one before it, which is the exponential growth of @prop:pdh-circumference seen in the tiles. The test checks these counts, and checks that all the sides of all the tiles have the same hyperbolic length. The check for a repeated tile compares each new centre with all the tiles, so the cost grows like the square of the number of tiles; for a few thousand tiles this is still fast.

The centres near the unit circle need care. Two points with $|z| = 1 - \varepsilon$ have a hyperbolic distance that the formula of @prop:pdh-distance-disc computes from $1 - |z|^2 \approx 2\varepsilon$, and a rounding error of $10^{-16}$ in $|z|^2$ is a relative error of $10^{-16}/\varepsilon$ there. At the depth $5$ the centres have $\varepsilon$ above $10^{-3}$, so the test for repeats is safe. For tilings to a large depth a program should store the tiles as matrices of $\mathrm{O}^+(2,1)$, as in Chapter 10, and project only to draw.

::: check chk:pdh-compute
1. Find the line of $\mathbb{D}$ through $0$ and $1/2$ with @alg:pdh-geodesic.
2. Find the line of $\mathbb{D}$ through $1/2$ and $i/2$ with @alg:pdh-geodesic, and give its centre and radius.
:::
