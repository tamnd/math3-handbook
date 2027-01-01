---
title: Routes on a cube
---

The cube $\{0, 1\}^3$ has the $8$ words $x = x_1 x_2 x_3$ of three bits as its vertices, and an edge joins two words that differ in one bit. Suppose that each vertex $x$ sends one unit of goods to each other vertex $y$, so that $8 \cdot 7 = 56$ units travel. Each unit follows a fixed route: for $i = 1, 2, 3$ in this order, if $x_i \ne y_i$, flip bit $i$. So the route from $010$ to $101$ is
$$
010 \to 110 \to 100 \to 101 .
$$
An edge can carry goods in both directions, so we count the routes on each of the $24$ directed edges. @fig:canp-cube shows the answer: each directed edge carries exactly $4$ routes.

::: example ex:canp-cube-loads (The loads on the cube)
Take the cube $\{0, 1\}^d$ and the routes that fix the bits from left to right. We show that each directed edge carries exactly $2^{d-1}$ routes. Let the edge go from $z$ to the word $z'$ that differs from $z$ in bit $i$. The route from $x$ to $y$ treats bit $i$ at the word $y_1 \dots y_{i-1} x_i \dots x_d$. So it uses the edge from $z$ to $z'$ exactly when
$$
y_j = z_j \ (j < i), \qquad x_j = z_j \ (j \ge i), \qquad y_i \ne z_i .
$$
The bits $x_1, \dots, x_{i-1}$ and $y_{i+1}, \dots, y_d$ are free, and all others are fixed. This gives $2^{i-1} \cdot 2^{d-i} = 2^{d-1}$ ordered pairs. For $d = 3$ the load is $4$. As a test, the sum of the loads of the $24$ directed edges is $96$. This is the sum of the lengths of the $56$ routes, since from each of the $8$ words the other words have $3 \cdot 4 = 12$ differing bits in all.
:::

The program `TestCube` builds these routes for $d = 2$, $3$ and $4$, and it counts the ordered pairs on each directed edge.

```go file=examples/D15/matchings/routes.go region=cube-route
// CubeRoute returns the route from x to y on {0,1}^d that fixes the bits
// from left to right; bit d-1 is the leftmost bit.
func CubeRoute(d int) func(x, y uint64) []uint64 {
    return func(x, y uint64) []uint64 {
        r := []uint64{x}
        for b := d - 1; b >= 0; b-- {
            if (x^y)>>uint(b)&1 == 1 {
                x ^= 1 << uint(b)
                r = append(r, x)
            }
        }
        return r
    }
}
```

Equal loads say that the cube has no narrow pass. Compare two complete graphs on $k$ vertices each, joined by one edge. Every route from one half to the other crosses this edge, so it carries at least $k^2$ routes in each direction, while the other edges can carry few. Chapter 9 and P4 Chapter 4 showed that a narrow pass of this kind makes a random walk slow (@prop:mixt-bottleneck). The question of this chapter is the converse. If some choice of routes puts only a small load on every edge, does the walk mix fast?

@sec:canp-dirichlet gives the tool: a formula for the spectral gap as a minimum of the Dirichlet form. @sec:canp-paths answers the question. It weighs each route by the stationary law and each transition by its flow, and it shows that the inverse gap is at most the largest weighted load times the length of the longest route. @sec:canp-monomer-dimer and @sec:canp-count apply this to the chain on all matchings of a graph and count the matchings. @sec:canp-broder, @sec:canp-dense and @sec:canp-fails treat perfect matchings of bipartite graphs, where the method works for dense graphs and fails for some sparse ones.

::: check chk:canp-opening

1. Which $4$ ordered pairs $(x, y)$ of $\{0, 1\}^3$ have a route that uses the directed edge from $110$ to $111$?
2. Fix the bits from right to left instead. Is each directed edge still used by $4$ routes?
:::
