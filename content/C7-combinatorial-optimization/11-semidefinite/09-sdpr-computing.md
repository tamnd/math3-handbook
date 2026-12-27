---
title: Computing, and what is known
---

The matrix of a graph with 1000 vertices has half a million different entries. By @thm:sdpr-low-rank vectors in 44 dimensions are enough, which are 44000 numbers. So we compute with the vectors.

## One vector at a time

Hold all vectors but $v_i$ fixed. The value depends on $v_i$ only through the term $-\frac12 v_i \cdot s_i$ with $s_i = \sum_j w_{ij} v_j$. By the inequality of Cauchy and Schwarz the best unit vector points against $s_i$: we have $-v_i \cdot s_i \le \lVert s_i \rVert$, with equality for $v_i = -s_i / \lVert s_i \rVert$. We do this for one vertex after the other.

::: algorithm alg:sdpr-low-rank (Row steps, certificate and rounding)
**Input.** A graph with whole weights $w \ge 0$, a dimension $r$, a number $\tau > 0$, a number $N$ of planes, and a whole number $q \ge 1$.

**Output.** A cut, and a fraction that is an upper bound for all cuts.

1. Choose random unit vectors $v_1, \dots, v_n \in \mathbb{R}^r$.
2. For $i = 1, \dots, n$ compute $s_i = \sum_j w_{ij} v_j$. If $s_i \neq 0$, put $v_i = - s_i / \lVert s_i \rVert$. If $s_i = 0$, keep $v_i$.
3. Repeat step 2 until one round raises the value by less than $\tau$.
4. Compute $\frac14 (d_i + \lVert s_i \rVert)$ for each $i$, and round it up to a fraction $y_i$ with the denominator $q$.
5. While $4 \operatorname{Diag}(y) - L$ is not positive definite, add the same step to all $y_i$. Begin with the step $\frac1q$ and double it each time. Test with exact fractions.
6. Cut with $N$ random planes. Return the best cut and the number $\sum_i y_i$.
:::

This is step 2 in the program. The list `near[i]` has the edges at the vertex `i`.

```go file=examples/C7/maxcut/vectors.go region=row-steps
for i := range v {
    s := make([]float64, r)
    for _, e := range near[i] {
        for k := range s {
            s[k] += float64(e.Cost) * v[e.V][k]
        }
    }
    if length := math.Sqrt(Dot(s, s)); length > 0 {
        v[i] = scale(s, -1/length)
    }
}
```

What is certain here?

- *Certain:* a row step never lowers the value. It adds $\frac12 (\lVert s_i \rVert + v_i \cdot s_i) \ge 0$. The value is at most $W$, so there are at most $1 + \frac W\tau$ rounds.
- *Certain:* the returned number is an upper bound for each cut. The numbers $y_i$ passed an exact test, so they are feasible for @eq:sdpr-cut-dual. All pivots of a symmetric matrix are positive exactly if it is positive definite (@thm:positive-definite-tests). The loop ends, because for large $y$ the matrix is positive definite.
- *A hope:* the vectors are nearly optimal. In general this is not proved here. If the value and the bound are close, the bound itself proves it for this run.

The hope can fail for bad starts. Put 12 vectors for the cycle $C_{12}$ in the plane, and turn by 150 degrees in each step. The two neighbors of a vector have the sum $-\sqrt3 \, v_i$, so no row step changes anything. The value is $12 \cdot \frac12 (1 - \cos 150^\circ) = 11.196\ldots$, but the best value is 12. The idea to compute with a low-rank factor is from Burer and Monteiro [@burermonteiro2003]. For $\frac{r(r+1)}{2} > n$, Boumal, Voroninski and Bandeira prove that for almost all cost matrices each point that passes the first and second derivative tests is optimal [@boumal2020]. Our program takes the smallest such $r$.

## The eight towns

Chapter 1 asked for a split of eight towns (@sec:gopt-opening). With the twelve roads the search found 48 km of 57 km. Here the program ends with vectors of the value $48.7810\ldots$, and the exact test accepts numbers $y_i$ with a sum below $48.79$. A split has a whole number of kilometers. So this proves without any search that no split has more than 48.

Now take all 28 pairs of towns with their distances, which have the sum 226 km. The row steps end with vectors on one line: up to rounding, all are $e$ or $-e$. The groups are A, B, E, H and C, D, F, G, and the distances between them have the sum 156. Is this the best split? The bound says yes. The numbers in step 4 are close to halves:

| | A | B | C | D | E | F | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $d_i$ | 62 | 48 | 48 | 50 | 52 | 70 | 66 | 56 |
| $\lVert s_i \rVert$ | 24 | 22 | 10 | 12 | 18 | 28 | 28 | 30 |
| $y_i$ | $21\frac12$ | $17\frac12$ | $14\frac12$ | $15\frac12$ | $17\frac12$ | $24\frac12$ | $23\frac12$ | $21\frac12$ |

The sum of the $y_i$ is exactly 156. The matrix $4 \operatorname{Diag}(y) - L$ has the eigenvalue 0 with the signs of the split as its eigenvector. So it cannot be positive definite. We add $10^{-6}$ to each $y_i$, and then all pivots are positive fractions. Hence each split has at most $156 + 8 \cdot 10^{-6}$ km. The distances are whole numbers, so 156 is the largest value.

## A thousand planes

For a larger test we took a random graph with 100 vertices of degree 3. It has 150 edges, and $2^{99}$ splits are too many for a search. The vectors have the value 143.694, and the certificate says that no cut has more than 143 edges. The angles predict a mean of 132.4 edges for a random plane. @fig:sdpr-rounds has the result of 1000 planes.

::: figure fig:sdpr-rounds {fig=c7-sdpr-rounds width=0.9}
The cuts of 1000 random planes for one graph with 100 vertices of degree 3. The bar at the number $c$ shows how many planes cut exactly $c$ edges. The dotted line at 126.2 is the promise of the theorem for the mean, $\alpha_{\mathrm{GW}} \cdot 143.69$. The solid line at 132.4 is the mean of the 1000 cuts, and the dashed line at 143.7 is the bound from the certificate.
:::

The best plane cuts 137 edges. So the largest cut has between 137 and 143 edges, and our cut has at least 95 percent of the optimum. The theorem promised less than 88 percent.

## Can a better algorithm exist?

Two theorems limit all polynomial algorithms and not only this program. We state them without proof.

*Under a conjecture, no.* Khot, Kindler, Mossel and O'Donnell proved a limit that uses the unique games conjecture. If the conjecture is true, then for each $\varepsilon > 0$ it is NP-hard to find a cut with a weight of at least $(\alpha_{\mathrm{GW}} + \varepsilon) \operatorname{opt}$ [@khotkindlermosselodonnell2007]. The conjecture is from Khot [@khot2002]. It says that a certain problem about equations with two unknowns is NP-hard, even if nearly all equations can be satisfied together.

*Without a conjecture, there is a weaker limit.* Håstad proved: if P $\neq$ NP, then for each $\varepsilon > 0$ no polynomial algorithm always finds a cut with a weight of at least $(\frac{16}{17} + \varepsilon) \operatorname{opt}$ [@hastad2001]. The number $\frac{16}{17} = 0.941\ldots$ comes from his theorem on equations with three unknowns together with a small graph that translates such an equation into a cut. This graph is from Trevisan, Sorkin, Sudan and Williamson [@trevisanetal2000].

The refereed literature leaves the space between $0.8785\ldots$ and $\frac{16}{17}$ open. The notes name texts of 2026 that claim more. For the clauses with at most two literals the ratio of this chapter is not the best one: $0.940$ is known [@lewinlivnatzwick2002].

::: check chk:sdpr-computing
1. A run ends with vectors of the value 31.2 and with a certificate of 34.9 for a graph with weights 1. What do you know about the largest cut and about the vectors?
2. Do one round of row steps in the plane for the triangle with $v_1 = (1, 0)$, $v_2 = (0, 1)$, $v_3 = (0, 1)$. How does the value change with the first step?
3. A friend finds a polynomial algorithm with the ratio 0.95 for all graphs. What follows?
:::
