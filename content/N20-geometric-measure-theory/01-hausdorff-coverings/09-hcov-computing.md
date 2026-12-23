---
title: Computing the families
---

## The greedy choice

For finitely many balls the proof of @thm:hcov-besicovitch is a program. We can take the largest radius each time, so we sort once.

::: algorithm alg:hcov-greedy (Greedy families of disjoint balls)
Input: finitely many closed balls $\overline{B}(x_i, r_i)$. Output: families of disjoint balls that together contain every center $x_i$.
1. Sort the balls by their radii, the largest first.
2. Go through the list. If the center of a ball lies in a chosen ball, skip it.
3. Otherwise choose it, and put it into the first family that has no ball that meets it. If there is no such family, begin a new one.
:::

For $m$ balls this takes at most $m^2$ tests of distance.

```go file=examples/N20/covering/covering.go region=greedy
// Disc is the closed disc with the center (X, Y) and the radius R.
type Disc struct{ X, Y, R float64 }

func dist(a, b Disc) float64 { return math.Hypot(a.X-b.X, a.Y-b.Y) }

// Greedy returns families of disjoint discs, as indices into d. The discs of
// all families together contain every center.
func Greedy(d []Disc) (families [][]int) {
    order := make([]int, len(d))
    for i := range order {
        order[i] = i
    }
    sort.SliceStable(order, func(a, b int) bool { return d[order[a]].R > d[order[b]].R })
next:
    for _, i := range order {
        for _, f := range families {
            for _, k := range f {
                if dist(d[i], d[k]) <= d[k].R {
                    continue next // the center i is covered already
                }
            }
        }
        for j, f := range families {
            if !meets(d, i, f) {
                families[j] = append(f, i)
                continue next
            }
        }
        families = append(families, []int{i})
    }
    return families
}

// meets says if the disc i has a common point with a disc of the family f.
func meets(d []Disc, i int, f []int) bool {
    for _, k := range f {
        if dist(d[i], d[k]) <= d[i].R+d[k].R {
            return true
        }
    }
    return false
}
```

::: example ex:hcov-random-discs (Random discs)
Take $m$ random centers in the unit square, with random radii between $0.05$ and $0.2$. In one run the program finds the following numbers.

| $m$ | $60$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- | --- |
| chosen discs | $18$ | $19$ | $22$ | $22$ |
| families | $4$ | $4$ | $5$ | $6$ |

The first column is @fig:hcov-colors. The number of chosen discs stays bounded, since the discs with radii $\frac49 r_i$ are disjoint. The number of families is far below the bound $81$ of the proof.
:::

## The numbers of the opening

The second part of the program counts the squares and the hexagons of a grid that meet the disc $D$ of area $1$, and adds their squared diameters.

| Side $h$ | $\frac1{10}$ | $\frac1{100}$ | $\frac1{1000}$ | limit |
| --- | --- | --- | --- | --- |
| squares | $2.4000$ | $2.0464$ | $2.0045$ | $2$ |
| hexagons | $2.2000$ | $1.5940$ | $1.5448$ | $1.5396$ |

The error is about proportional to $h$, because it comes from the pieces that meet the circle. By @thm:hcov-lebesgue no cover by small sets of any shape has a limit below $\frac4\pi = 1.2732$. Disjoint discs reach it only as a limit of infinitely many sizes.

::: check chk:hcov-computing
1. Why does step 2 of @alg:hcov-greedy never leave a center uncovered?
2. Change step 1 so that the smallest radius comes first. Which part of the proof breaks? Test it with the discs of radius $\frac1j$ around the points $\frac1j + \frac{1}{j^2}$ of the line, $j = 1, \dots, m$.
:::
