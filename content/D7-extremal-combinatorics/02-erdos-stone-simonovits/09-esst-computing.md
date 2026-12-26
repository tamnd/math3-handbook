---
title: Computing small cases
---

By @prop:esst-density-exists one value $\operatorname{ex}(m, \mathcal{H})$ gives a bound for all larger $n$. The number of edges is whole, so we can round down after each step from $n - 1$ to $n$. This makes the bound better.

::: algorithm alg:esst-average (Upper bounds by averaging)
Input: a $k$-uniform hypergraph $\mathcal{H}$ with at least one edge, and integers $k \le m \le N$.

1. compute $U_m = \operatorname{ex}(m, \mathcal{H})$ by a search
2. for $n = m + 1, \dots, N$: let $U_n = \left\lfloor \dfrac{n \, U_{n-1}}{n - k} \right\rfloor$
3. return $U_m, \dots, U_N$ and the number $U_N / \binom{N}{k}$
:::

Then $\operatorname{ex}(n, \mathcal{H}) \le U_n$ for $m \le n \le N$, by induction with @eq:esst-average. The last number is an upper bound for $\pi(\mathcal{H})$.

```go file=examples/D7/density/density.go region=average
bound := []int{ex}
for n := m + 1; n <= last; n++ {
    ex = n * ex / (n - k)
    bound = append(bound, ex)
}
```

::: example ex:esst-chain (Two chains)
For $K_4$ start with $\operatorname{ex}(4, K_4) = 5$. The chain is
$$ 5, \quad \left\lfloor \tfrac{5 \cdot 5}{3} \right\rfloor = 8, \quad \left\lfloor \tfrac{6 \cdot 8}{4} \right\rfloor = 12, \quad \left\lfloor \tfrac{7 \cdot 12}{5} \right\rfloor = 16, \quad \left\lfloor \tfrac{8 \cdot 16}{6} \right\rfloor = 21, \quad \left\lfloor \tfrac{9 \cdot 21}{7} \right\rfloor = 27 . $$
These are the numbers $t_3(4), \dots, t_3(9)$, so rounding loses nothing here.

For $K_4^{(3)}$ start with 3 for $n = 4$. The chain is $3, 7, 14, 24, 38, 57$ for $n = 4, \dots, 9$. For $n = 5$ and $n = 6$ it meets Turán's construction, so $\operatorname{ex}(6, K_4^{(3)}) = 14$. For $n = 7$ the construction has only 23 edges. A search shows that 23 is the true value. If we start again from $\operatorname{ex}(7, K_4^{(3)}) = 23$, the chain is $23, 36, 54, 77$ for $n = 7, \dots, 10$, and it meets the construction for $n = 8$ and $n = 9$. For $n = 10$ the construction has 75 edges.
:::

The chain that starts with 23 also gives a bound for the Turán density. For $N = 1000$ the program returns $U_N/\binom{N}{3} < 0.6260$. So one search on 7 vertices, which has 35 triples, and arithmetic with whole numbers prove $\pi(K_4^{(3)}) < 0.6260$. This is less than de Caen's $\frac{2}{3}$. The chain that starts with 3 stays above $\frac{2}{3}$ for all $n$ up to 10 000.

## The search

To find $\operatorname{ex}(m, \mathcal{H})$ we look at the edges that are *not* there. List all copies of $\mathcal{H}$ in the complete hypergraph on $m$ vertices. A hypergraph is $\mathcal{H}$-free exactly when its missing edges meet every copy. So $\operatorname{ex}(m, \mathcal{H}) = \binom{m}{k} - \tau$, where $\tau$ is the smallest number of $k$-sets that meet every copy. For $K_4^{(3)}$ and $m = 7$ there are 35 copies with 4 triples each, and $\tau = 12$.

The search takes a copy that is not met, and tries to remove each of its edges. After it has tried an edge, it keeps this edge for the rest of the loop, so it looks at no set of missing edges two times. A lower bound cuts the search: if no two of $j$ copies that are not met share an edge that may still be removed, then at least $j$ more edges must go.

```go file=examples/D7/density/density.go region=search
var search func(gone, kept uint64)
search = func(gone, kept uint64) {
    var copyLeft, taken uint64 // a copy that is not met; the union of disjoint ones
    disjoint, least := 0, 65
    for _, c := range copies {
        if c&gone != 0 {
            continue
        }
        free := c &^ kept
        if n := bits.OnesCount64(free); n < least {
            copyLeft, least = free, n
        }
        if free&taken == 0 {
            taken |= free
            disjoint++
        }
    }
    if missing := bits.OnesCount64(gone); disjoint == 0 {
        best = min(best, missing)
        return
    } else if least == 0 || missing+disjoint >= best {
        return
    }
    for s := copyLeft; s != 0; s &= s - 1 {
        e := s & -s
        search(gone|e, kept)
        kept |= e
    }
}
search(0, 0)
```

The program lists the construction of Turán in the same representation, where an edge is a set of bits.

```go file=examples/D7/density/density.go region=turan
class := func(v int) int { return v % 3 }
h := Hypergraph{N: n, K: 3}
for x := 0; x < n; x++ {
    for y := x + 1; y < n; y++ {
        for z := y + 1; z < n; z++ {
            var size [3]int
            size[class(x)]++
            size[class(y)]++
            size[class(z)]++
            edge := size[0] == 1 && size[1] == 1
            for i := 0; i < 3; i++ {
                edge = edge || size[i] == 2 && size[(i+1)%3] == 1
            }
            if edge {
                h.Edges = append(h.Edges, 1<<x|1<<y|1<<z)
            }
        }
    }
}
```

The table collects the values that the program finds. The tests compare them with the text, and they check that Turán's construction has no $K_4^{(3)}$ for $n \le 12$.

| Hypergraph | $n$ | Values of $\operatorname{ex}(n, \mathcal{H})$ |
| --- | --- | --- |
| $K_3$ | 3 to 8 | 2, 4, 6, 9, 12, 16 |
| $K_4$ | 4 to 7 | 5, 8, 12, 16 |
| $C_4$ | 4 to 7 | 4, 6, 7, 9 |
| $K_{2,2,2}$ | 6, 7 | 13, 17 |
| $K_4^{(3)}$ | 4 to 7 | 3, 7, 14, 23 |

::: pitfall pit:esst-rounding (Round down in each step)
The rounding must happen at each step, not at the end. For $K_4^{(3)}$ the step from $n = 4$ to $n = 7$ without rounding gives $\frac{3}{4} \cdot 35 = 26.25$, so 26. With rounding in each step we get 24.
:::

::: check chk:esst-computing
1. Compute the chain for $K_3$ from $\operatorname{ex}(3, K_3) = 2$ up to $n = 7$. Compare it with $\lfloor n^2/4 \rfloor$.
2. Why does a set of missing edges that meets every copy give an $\mathcal{H}$-free hypergraph?
3. For $K_{2,2,2}$ on 6 vertices, how many copies are there in $K_6$, and what is $\tau$?
:::
