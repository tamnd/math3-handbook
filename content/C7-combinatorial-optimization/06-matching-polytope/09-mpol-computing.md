---
title: Computing
---

Run the players of @sec:mpol-opening through a loop. The first program has only $x \ge 0$ and the equations. It answers 3 euros with six halves. The search for an odd cut returns the cut between the triangles with the value 0. Add its inequality and solve again: 12 euros, and all values are whole numbers. The loop needed one inequality of the ten that the system has.

## The loop

The loop is @alg:pldy-cutting-loop with @alg:mpol-odd-cut as the search. We need the last point to be a *corner* of the program. Then it is a corner of $\operatorname{PM}(G)$ too, because it lies in $\operatorname{PM}(G)$ and the polytope is a part of the set of the program. So it is a perfect matching. The simplex method gives such corners.

```go file=examples/C7/matchpoly/loop.go region=loop
c := polyhedra.Vec(cost...)
minus := make([]*big.Rat, len(c)) // the simplex method maximizes −cx
for i := range c {
    minus[i] = new(big.Rat).Neg(c[i])
}
var rows []polyhedra.Row
for v := range g.N {
    rows = append(rows, g.Star(v)...)
}
t := polyhedra.New(minus, rows) // no entry of −c is positive, so the dual method can start
for {
    if err = t.Dual(); err != nil {
        return rounds, t.Pivots, err
    }
    x := t.X()
    cuts := Violated(g, x)
    rounds = append(rounds, Round{x, polyhedra.Dot(c, x), len(cuts)})
    if len(cuts) == 0 {
        return rounds, t.Pivots, nil
    }
    for _, r := range cuts {
        t.Add(r)
    }
}
```

The variable `t` is the table of the simplex method. For costs $c \ge 0$ the dual method can start at once. After each round it goes on from the old table, since a new inequality destroys only the feasibility of $x$ and not the one of the dual solution. The function `Violated` builds one Gomory-Hu tree for the capacities $x$. It returns the inequalities of all odd edges of the tree with a label below 1, and not only the best one.

All numbers are exact fractions. So the test "below 1" is exact, and no tolerance is needed. A program with decimal numbers needs a small $\tau$, such as $10^{-6}$, and tests "below $1 - \tau$". Otherwise a rounding error can make it add the same inequality again and again.

Does the loop stop? Each round adds at least one inequality that the last point violated. So no inequality comes twice, and there are finitely many of them. This bound is exponential, but the runs are much better.

For the table we take $n$ random points in a square with the side 1000. The cost of an edge of $K_n$ is the distance, rounded up to an integer.

| $n$ | inequalities of odd cuts | value without them | rounds | inequalities added | pivots | value at the end |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 246 | 1693 | 1 | 0 | 12 | 1693 |
| 20 | 262124 | 1814 | 1 | 0 | 20 | 1814 |
| 30 | $2.7 \cdot 10^8$ | 1748 | 3 | 4 | 33 | 1798 |
| 40 | $2.7 \cdot 10^{11}$ | 1945.5 | 5 | 8 | 53 | 2060 |
| 60 | $2.9 \cdot 10^{17}$ | 2272.5 | 5 | 10 | 84 | 2386 |

A test compares each last value with the weighted blossom algorithm (@alg:wmat-weighted-blossom), and they agree. That algorithm is much faster. But in the loop one can change the problem: a new condition on the pairs is one more row.

## One matching among many

Let many processors look for a perfect matching at the same time. If each of them looks at its own part of the graph, they must agree on *one* perfect matching. How can they do this without talk? Give each edge a random weight. With luck only one matching is the lightest.

Try it with the $2 \times 2$ table of weights $w_{11} = w_{22} = 1$, $w_{12} = 2$, $w_{21} = 3$. The two perfect matchings have the weights 2 and 5. Put $B_{ij} = 2^{w_{ij}}$. Then $\det B = 2 \cdot 2 - 4 \cdot 8 = -28 = -2^2 \cdot 7$. The exponent of 2 in the determinant is the weight 2 of the lightest matching.

This works for each bipartite graph with $k$ vertices on each side if the lightest perfect matching $M$ is unique. Put $B_{ij} = 0$ if there is no edge $ij$. The determinant is a sum of terms $\pm 2^{w(N)}$ over the perfect matchings $N$. All terms except the one of $M$ are divisible by $2^{w(M) + 1}$. So $W = w(M)$ is the exponent of 2 in $\det B$. In the same way, let $B^{ij}$ be $B$ without the row $i$ and the column $j$. The edge $ij$ is in $M$ if and only if
$$ 2^{w_{ij}} \det(B^{ij}) / 2^{W} \quad \text{is odd} . $$ {#eq:mpol-odd-minor}
All these determinants can be computed at the same time, and each one with many processors in $O(\log^2 k)$ steps. Mulmuley, Vazirani and Vazirani found this algorithm, also for general graphs, where a matrix of Tutte takes the place of $B$ [@mulmuley1987]. But why is the lightest matching unique?

<<<<<<< HEAD
Their *isolation lemma* says: let $\mathcal{F}$ be any nonempty family of subsets of a set $E$ with $m \ge 1$ elements. Give each element a weight from $1, \dots, 2m$, independently and with equal probabilities. Then with a probability of at least $\frac12$ only one set of $\mathcal{F}$ has the smallest weight. You prove it in @exr:mpol-isolation. For the three perfect matchings of $K_4$ with weights from 1 to 12 the program counts all cases: 2741508 of the $12^6 = 2985984$ choices of the weights isolate a matching, about 92 percent.

Are the random numbers necessary? Fenner, Gurjar and Thierauf constructed, for bipartite graphs, a family of $n^{O(\log n)}$ choices of the weights, of which at least one isolates a perfect matching. So a perfect matching of a bipartite graph can be found without random numbers by circuits of the size $n^{O(\log n)}$ and the depth $O(\log^2 n)$ [@fennergurjarthierauf2021]. The proof uses the bipartite polytope of @thm:mpol-bipartite: the points of the smallest weight form a face, and each new weight makes the face smaller. Svensson and Tarnawski did the same for general graphs with the faces of the polytope of Edmonds. They need $O(\log^3 n)$ steps with $n^{O(\log^2 n)}$ processors [@svenssontarnawski2017]. We state both results without proof.
=======
Their *isolation lemma* says: let $\mathcal{F}$ be any nonempty family of subsets of a set $E$ with $m \ge 1$ elements. Give each element a weight from $1, \dots, 2m$, independently and with equal probabilities. Then with a probability of at least $\frac12$ only one set of $\mathcal{F}$ has the smallest weight. You prove it in @exr:mpol-isolation. For the three perfect matchings of $K_4$ with weights from 1 to 12 the program counts all cases: 2741508 of the $12^6 = 2985984$ weights isolate a matching, about 92 percent.

Are the random numbers necessary? Fenner, Gurjar and Thierauf constructed, for bipartite graphs, a family of $n^{O(\log n)}$ weights of which at least one isolates a perfect matching. So a perfect matching of a bipartite graph can be found without random numbers by circuits of the size $n^{O(\log n)}$ and the depth $O(\log^2 n)$ [@fennergurjarthierauf2021]. The proof uses the bipartite polytope of @thm:mpol-bipartite: the points of the smallest weight form a face, and each new weight makes the face smaller. Svensson and Tarnawski did the same for general graphs with the faces of the polytope of Edmonds. They need $O(\log^3 n)$ steps with $n^{O(\log^2 n)}$ processors [@svenssontarnawski2017]. We state both results without proof.
>>>>>>> origin/main

::: check chk:mpol-computing
1. Why is the last point of the loop a perfect matching, and not a mixture?
2. In the $2 \times 2$ example, test the edge 12 with @eq:mpol-odd-minor.
3. What goes wrong in the example if all weights are 1?
4. The loop stops after a round with a point that still has halves. Is this possible?
:::
