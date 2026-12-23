---
title: Computing
---

Two parts of the chapter can be computed for a given example: the link condition for a finite complex, and the centre of a finite set.

::: algorithm alg:catz-links (The link condition in dimension 2)
Input: a finite list of regular polygons with side $1$, each as a word in the oriented edges of the complex. Output: the length of a shortest injective loop in the links, or $\infty$.

1. For each corner between two consecutive sides $s$ and $t$ of a polygon with $n$ sides, join the end of $s$ to the start of $t$ by an edge of length $(1 - \frac2n)\pi$.
2. For each edge of this graph, remove it and compute the shortest path between its two ends in the rest. Add the length of the edge.
3. Return the smallest of these sums. The complex satisfies the link condition exactly if the result is at least $2\pi$.
:::

Step 1 gives the links of all vertices at once, as the parts of one graph. Step 2 finds for each edge the shortest injective loop that contains it. A capital letter in a word stands for an edge that is run through from its end to its start. Lengths are multiples of $\pi$.

```go file=examples/G17/catzero/links.go region=links
// Edge is an edge of a link. Its length is an angle, in multiples of pi.
type Edge struct {
    U, V   int
    Length float64
}

// Links returns the edges of all links of the complex. The start of the edge a is the vertex 0, its end is the vertex
// 1, the start of b is 2, and so on. The corner between two sides s and t of a regular polygon joins the end of s to
// the start of t.
func Links(polygons []string) []Edge {
    var link []Edge
    for _, w := range polygons {
        n := len(w)
        for i := range w {
            s, t := w[i], w[(i+1)%n]
            end, start := 2*int(s|0x20-'a')+1, 2*int(t|0x20-'a')
            if s < 'a' {
                end--
            }
            if t < 'a' {
                start++
            }
            link = append(link, Edge{end, start, 1 - 2/float64(n)})
        }
    }
    return link
}

// ShortestLoop returns the length of a shortest injective loop in the graph. It removes one edge after the other and
// looks for a shortest way between its two ends.
func ShortestLoop(link []Edge) float64 {
    best := math.Inf(1)
    for i, e := range link {
        d := map[int]float64{e.U: 0}
        for changed := true; changed; {
            changed = false
            for j, f := range link {
                for _, g := range []Edge{f, {f.V, f.U, f.Length}} {
                    du, ok := d[g.U]
                    dv, seen := d[g.V]
                    if j != i && ok && (!seen || du+g.Length < dv-1e-9) {
                        d[g.V], changed = du+g.Length, true
                    }
                }
            }
        }
        if dv, ok := d[e.V]; ok {
            best = min(best, dv+e.Length)
        }
    }
    return best
}
```

| Complex | Words | Corners | Shortest loop | Link condition |
|---|---|---|---|---|
| torus | $abAB$ | $4$ | $2\pi$ | holds |
| surface of a cube | six squares | $24$ | $\frac{3\pi}{2}$ | fails |
| seven triangles | @ex:catz-seven | $21$ | $2\pi$ | holds |
| genus $2$ from three squares | $abAP$, $pBqD$, $cdCQ$ | $12$ | $6\pi$ | holds |
| $BS(1, 2)$ as a pentagon | $taTAA$ | $5$ | $\frac{9\pi}{5}$ | fails |

If the condition fails, the group can still be a CAT(0) group, since another complex may be better. For $BS(1, 2)$ no complex helps, by @prop:catz-not-groups.

## The centre of a finite set

For a finite set $Y$ let $R(x)$ be the largest distance from $x$ to a point of $Y$. The centre $c_Y$ is the point where $R$ is smallest.

::: algorithm alg:catz-centre (Steps toward the farthest point)
Input: a finite set $Y$ in a complete CAT(0) space in which we can compute distances and points of geodesics, and a number $n$. Output: a point $x_n$.

1. Let $x_1$ be any point of $Y$.
2. For $i = 1, \dots, n - 1$ let $y$ be a point of $Y$ that is farthest from $x_i$. Let $x_{i+1}$ be the point at the fraction $\frac{1}{i+1}$ of $[x_i, y]$.
:::

::: proposition prop:catz-farthest (Error of the algorithm)
For the points of @alg:catz-centre we have $d(x_i, c_Y) \leq \frac{r_Y}{\sqrt i}$, so $R(x_i) \leq r_Y \bigl( 1 + \frac{1}{\sqrt i} \bigr)$.
:::

::: proof
Let $c = c_Y$ and $r = r_Y$. We show first that
$$ R(x)^2 \geq r^2 + d(x, c)^2 \qquad \text{for all } x . $$ {#eq:catz-far}
Let $z$ be the point at the fraction $t > 0$ of $[c, x]$, and let $y \in Y$ be farthest from $z$. Then $r^2 \leq d(y, z)^2 \leq (1 - t)r^2 + tR(x)^2 - t(1 - t)d(x, c)^2$ by @eq:catz-fraction. Hence $R(x)^2 \geq r^2 + (1 - t)d(x, c)^2$. Let $t \to 0$.

Now let $y$ be farthest from $x_i$, let $t = \frac{1}{i+1}$ and $\delta_i = d(x_i, c)^2$. By @eq:catz-fraction for the corner $c$ and by @eq:catz-far
$$ \delta_{i+1} \leq (1 - t)\delta_i + tr^2 - t(1 - t)(r^2 + \delta_i) = (1 - t)^2\delta_i + t^2r^2 . $$
We have $\delta_1 \leq r^2$. If $\delta_i \leq \frac{r^2}{i}$, then $\delta_{i+1} \leq \frac{ir^2}{(i+1)^2} + \frac{r^2}{(i+1)^2} = \frac{r^2}{i+1}$.
:::

In a tree the answer is exact: $c_Y$ is the midpoint $m$ of two points $y, z \in Y$ with the largest distance. Suppose that $d(m, w) > \frac12 d(y, z)$ for some $w \in Y$. The path from $m$ to $w$ leaves $m$ in another direction than $[m, y]$ or than $[m, z]$. So $d(w, y)$ or $d(w, z)$ is larger than $d(y, z)$, which is a contradiction. In the plane this rule fails. For a regular triangle with side $1$ the radius is $\frac{1}{\sqrt3} = 0.577$ and not $\frac12$.

```go file=examples/G17/catzero/centre.go region=centre
// Space is a geodesic space: Dist is the distance, and Along(x, y, t) is the point of [x, y] at the distance
// t*Dist(x, y) from x.
type Space[P any] interface {
    Dist(x, y P) float64
    Along(x, y P, t float64) P
}

// Farthest returns a point of ys with the largest distance from x, and this distance.
func Farthest[P any](s Space[P], x P, ys []P) (P, float64) {
    far, r := ys[0], 0.0
    for _, y := range ys {
        if d := s.Dist(x, y); d > r {
            far, r = y, d
        }
    }
    return far, r
}

// Centre starts in ys[0] and moves toward the farthest point. The step number i covers the fraction 1/(i+1) of the way.
func Centre[P any](s Space[P], ys []P, steps int) P {
    x := ys[0]
    for i := 1; i <= steps; i++ {
        far, _ := Farthest(s, x, ys)
        x = s.Along(x, far, 1/float64(i+1))
    }
    return x
}

// Midpoint returns the midpoint of two points of ys with the largest distance in a tree: any point, its farthest
// point y, and the farthest point z of y.
func Midpoint(t Tree, ys []TreePoint) TreePoint {
    y, _ := Farthest(t, ys[0], ys)
    z, _ := Farthest(t, y, ys)
    return t.Along(y, z, 0.5)
}
```

The function `Midpoint` needs only two rounds. Seen from any point $x$, the farthest $y$ lies behind the centre, with $d(x, y) = d(x, c_Y) + r_Y$. So $d(y, c_Y) = r_Y$, and the farthest point $z$ from $y$ has the distance $2r_Y$. We take $1000$ random vertices of a random tree with $5000$ vertices, and $1000$ random points of a disc with radius $3$ in $\mathbb{H}^2$.

| Steps | $R$ in the tree | Distance from $c_Y$ | Bound | $R$ in $\mathbb{H}^2$ |
|---|---|---|---|---|
| $10$ | $15.364$ | $0.364$ | $4.523$ | $3.207$ |
| $100$ | $15.040$ | $0.040$ | $1.493$ | $3.007$ |
| $1000$ | $15.004$ | $0.004$ | $0.474$ | $3.000$ |

In the tree `Midpoint` gives the exact radius $15$. In these examples the algorithm is much better than its bound.

::: check chk:catz-computing
1. Which graph does step 1 of @alg:catz-links give for the single word $aaa$, and what is the shortest loop?
2. How many steps does @prop:catz-farthest ask for if $d(x_i, c_Y)$ must be at most one percent of $r_Y$?
3. Run @alg:catz-centre by hand for $Y = \{0, 1\} \subset \mathbb{R}$ with $x_1 = 0$. What are $x_2$, $x_3$ and $x_4$?
:::
