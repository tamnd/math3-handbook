---
title: Computing
---

The package `examples/C7/matching` has programs for this chapter: the Hungarian method, the blossom algorithm with its tables, the algorithm of Edmonds, edge covers, T-joins and the postman. A program with blossoms has many cases, and it is easy to make a mistake. How can we trust its answer? We do not need to trust it. It gives a matching and a dual solution, and a second program checks both.

## Only integers

By @prop:wmat-half-integral all variables are multiples of $\frac12$ if the costs are integers. So the program stores $2 y_v$, $2 y_S$ and twice the slack of each edge. All these numbers are integers. In limit 2 the program divides the doubled slack of an edge between two outer nodes by 2. The proof of the proposition says that this number is even.

## A checker

The checker knows nothing of trees and blossoms. It gets the graph, a list of edges and the doubled dual solution. It tests the conditions of @prop:wmat-weak-duality: the edges form a perfect matching, no edge carries more than its cost, and the two values are equal.

```go file=examples/C7/matching/check.go region=check
hit := make([]int, g.N) // the edges of m at each vertex
cost := 0
for _, e := range m {
    hit[g.Edges[e].U]++
    hit[g.Edges[e].V]++
    cost += g.Edges[e].Cost
}
for v, k := range hit {
    if k != 1 {
        return fmt.Errorf("%d edges of the matching are at the vertex %d", k, v)
    }
}
load := make([]int, len(g.Edges)) // the sum of the variables at each edge
for i, e := range g.Edges {
    load[i] = d.Y[e.U] + d.Y[e.V]
}
for _, s := range d.Sets {
    in := make([]bool, g.N)
    for _, v := range s.V {
        in[v] = true
    }
    if size := count(in); s.Y < 0 || size%2 == 0 || size < 3 {
        return fmt.Errorf("the set %v with the number %d is not allowed", s.V, s.Y)
    }
    for i, e := range g.Edges {
        if in[e.U] != in[e.V] {
            load[i] += s.Y
        }
    }
}
for i, e := range g.Edges {
    if load[i] > 2*e.Cost {
        return fmt.Errorf("the edge %v carries %d halves", e, load[i])
    }
}
if d.Value() != 2*cost {
    return fmt.Errorf("the matching costs %d and the dual value is %d halves", cost, d.Value())
}
return nil
```

The tests of the package use the checker on 4000 random graphs with at most eight vertices, and they compare the costs with a search through all matchings. If there is no perfect matching, another short function removes the set $A$ and counts the odd components.

::: example ex:wmat-second-proof (A second proof for the towns)
For the eight towns the program does not find the circles of Section 5.1. It returns the pairs AB, CF, DG and EH with the radii
$$ y_A = y_C = y_F = y_G = \tfrac52, \qquad y_B = y_E = y_H = 2, \qquad y_D = \tfrac32 , $$
and with a moat of width $\frac12$ around B, E and H. The radii have the sum $\frac{35}{2}$, and with the moat this is 18. Check one road that crosses the moat: AB has $\frac52 + 2 + \frac12 = 5$ km. There are many optimal dual solutions, and the program returns one of them. So a test must not compare the dual solution with a stored one. It must check it.
:::

## How much work is it?

The next table shows runs for random points in a square with the side 1000. Each pair of points has its distance, rounded up to an integer, as its cost. The rounds are all changes of the dual solution. The last two columns have the number of moats at the end and the sum of their widths.

| points | cost | rounds | shrinks | expansions | moats | width |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | 1753 | 40 | 10 | 1 | 9 | 132 |
| 40 | 2304 | 66 | 6 | 1 | 5 | 43 |
| 80 | 2819 | 146 | 23 | 1 | 22 | 308 |
| 160 | 3920 | 368 | 33 | 2 | 30 | 377.5 |

The theorem allows $\frac{n}{2} \cdot \frac{3n}{2}$ rounds, which is 19200 for $n = 160$. The program needed 368. Expansions are rare here, but the example in Section 5.5 needs one. The moats have only a small part of the dual value. But without them there would be no proof that the matching is a cheapest one.

## Faster algorithms

Our program looks at all edges in each round. It also looks at the blossoms that are already opened, which is simpler but slower than the count in Section 5.6. With good data structures Gabow [@gabow2018] finds a matching of the largest weight in $O(n(m + n \log n))$ steps. For integer weights of absolute value at most $N$, the algorithm of Duan, Pettie and Su [@duanpettiesu2018] finds a perfect matching of the largest or the smallest weight in $O(m \sqrt{n} \log(nN))$ steps. For a largest matching without weights, the algorithm of Micali and Vazirani [@micali1980] takes $O(\sqrt{n}\, m)$ steps. We state these bounds without proof.

::: pitfall pit:wmat-rounding (Distances that are not integers)
The distance between two points in the plane is often a square root. If the program works with rounded decimal numbers, a tight edge can have the slack $10^{-13}$, and the algorithm grows the wrong tree or never stops. Round the costs once at the start to integers of a fixed unit, and solve this new problem exactly. If each cost changes by at most $\delta$, then the matching that you find costs at most $n \delta$ more than the best one for the true costs.
:::

::: check chk:wmat-computing
1. Why does the checker test that each set has an odd number of vertices?
2. What would the checker say if the program returned a perfect matching that is not a cheapest one?
3. Where does the number $n\delta$ in the pitfall come from?
:::
