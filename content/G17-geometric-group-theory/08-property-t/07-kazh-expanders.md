---
title: Expanders
---

In a good network each set of at most half of the nodes has many cables to the other nodes, although each node has only few cables. In 1973 Margulis found the first explicit networks of this kind, and property (T) was his tool [@margulis1973; @hoory2006].

::: definition def:kazh-expander (Expander family)
An **expander family** is a sequence of finite connected graphs $\Gamma_1, \Gamma_2, \dots$ with the following properties. All vertices of all graphs have the same number $d$ of edges, the number of the vertices goes to infinity, and there is a $c > 0$ with $\lambda_1(\Gamma_i) \geq c$ for all $i$. Here $\lambda_1$ is the least positive eigenvalue of $1 - A$, and $A$ takes the mean over the $d$ neighbours.
:::

Loops and multiple edges are allowed, and each one counts. The number $\lambda_1$ is the *gap* of the graph. The cycle with $n$ vertices has the gap $1 - \cos\frac{2\pi}{n}$, which goes to $0$, so the cycles are not an expander family. For a set $F$ of vertices let $\partial F$ be the set of the edges between $F$ and its complement.

::: proposition prop:kazh-boundary (A gap gives large boundaries)
Let $\Gamma$ be a finite connected graph with $d$ edges at each vertex, and let $F$ be a set of at most half of its vertices. Then $|\partial F| \geq \frac{d}{2}\lambda_1|F|$.
:::

::: proof
Let $V$ be the set of the vertices and $f = 1_F - \frac{|F|}{|V|}$. This function has the sum $0$, so $\langle (1 - A)f, f \rangle \geq \lambda_1\|f\|^2$. As in @eq:kazh-link-energy the left side is $\frac1d \sum |f(x) - f(y)|^2$ over the edges, which is $\frac1d|\partial F|$. And $\|f\|^2 = |F|\big( 1 - \frac{|F|}{|V|} \big) \geq \frac12|F|$.
:::

Now let $G$ be a group with the finite set $S$ of generators, and let $N$ be a normal subgroup of finite index. Let $\Gamma(G/N)$ be the graph with the vertex set $G/N$ in which each $s \in S$ gives an edge from $x$ to $xs$ for each $x$. So each vertex has $2|S|$ edges, also if some generators become equal in $G/N$.

::: theorem thm:kazh-margulis (Margulis)
Let $(S, \varepsilon)$ be a Kazhdan pair of $G$. For each normal subgroup $N \neq G$ of finite index
$$ \lambda_1(\Gamma(G/N)) \geq \frac{\varepsilon^2}{2|S|} . $$ {#eq:kazh-margulis}
So if $G$ has normal subgroups $N_1, N_2, \dots$ of finite index and the index goes to infinity, then the graphs $\Gamma(G/N_i)$ form an expander family.
:::

::: proof
The set $S$ generates $G$ by @thm:kazh-generated, so the graph is connected. Let $G$ act on the functions $f \colon G/N \to \mathbb{C}$ with the sum $0$ by $(\rho(g)f)(x) = f(xg)$. A fixed function is constant, so it is $0$. Hence for each $f$ some $s_0 \in S$ has $\|\rho(s_0)f - f\| \geq \varepsilon\|f\|$. The operator $A$ is the mean of the $2|S|$ operators $\rho(s)$ and $\rho(s^{-1})$ with $s \in S$. As in @eq:grow-energy,
$$ \langle (1 - A)f, f \rangle = \frac{1}{4|S|} \sum_{s \in S} \big( \|\rho(s)f - f\|^2 + \|\rho(s^{-1})f - f\|^2 \big) \geq \frac{2\varepsilon^2}{4|S|}\|f\|^2 , $$
since $s_0$ and $s_0^{-1}$ move $f$ by the same length.
:::

::: example ex:kazh-sl3-gaps (The groups SL(3, Z/p))
Reduction mod a prime $p$ sends $SL(3, \mathbb{Z})$ onto $SL(3, \mathbb{Z}/p)$, since the elementary matrices generate this group too. Its order is $p^3(p^3 - 1)(p^2 - 1)$. With the six elementary matrices each vertex has $12$ edges. For $p = 2$ each $e_{ij}$ is its own inverse, and its edges are double. The gaps come from a program, and beside them stand the gaps of the cycles with the same number of vertices (@fig:kazh-gaps).

| $p$ | vertices | gap for $SL(3, \mathbb{Z}/p)$ | gap of the cycle |
|---|---|---|---|
| $2$ | $168$ | 0.264 | $7.0 \cdot 10^{-4}$ |
| $3$ | $5616$ | 0.226 | $6.3 \cdot 10^{-7}$ |
| $5$ | $372000$ | 0.147 | $1.4 \cdot 10^{-10}$ |
| $7$ | $5630688$ | 0.123 | $6.2 \cdot 10^{-13}$ |

The bound @eq:kazh-margulis with $\varepsilon = \frac{1}{480}$ is only $3.6 \cdot 10^{-7}$, but it holds for all $p$. The computer proof of [@kalubanowak2018] gives $0.0450$ for all finite quotients of $SL(3, \mathbb{Z})$.
:::

::: figure fig:kazh-gaps {fig=g17-kazh-gaps width=0.85}
The gap against the number of the vertices, both in logarithmic scale. The gaps of the cycles fall with the slope $-2$. The gaps of the groups $SL(3, \mathbb{Z}/p)$ for $p = 2, 3, 5, 7$ stay above the dashed line at $0.0450$.
:::

::: algorithm alg:kazh-gap (The gap of a Cayley graph)
Input: a finite group with a list of generators that contains the inverses, and a tolerance $\tau$. Output: an approximation of $\lambda_1$ from above.

1. Find all elements from $1$ by multiplication with the generators, and store the list of the neighbours of each element.
2. Start with a function $f$ with random values. Subtract its mean and divide it by its norm.
3. Compute $Af$ and the energy $E = \langle f, (1 - A)f \rangle$. If $E$ fell by less than $\tau$ in the last step, return $E$.
4. Replace $f$ by $\frac12(f + Af)$, normalize it as in step 2, and go to step 3.
:::

All eigenvalues of $\frac12(1 + A)$ are in $[0, 1]$. On the functions with the sum $0$ the largest one is $1 - \frac12\lambda_1$, and its eigenvectors win. Always $E \geq \lambda_1$, so the output is never too small, except for rounding.

```go file=examples/G17/property_t/gap.go region=gap
// Gap returns the least positive eigenvalue of 1 - A for a connected regular
// graph with a symmetric list of neighbours. It iterates (1 + A)/2 on the
// functions with sum 0.
func Gap(next [][]int32, tolerance float64) float64 {
    n := len(next)
    f, h := make([]float64, n), make([]float64, n)
    x := uint64(1)
    for i := range f { // a start with no symmetry
        x = x*6364136223846793005 + 1442695040888963407
        f[i] = float64(x>>40) / (1 << 24)
    }
    for old := math.Inf(1); ; {
        normalize(f)
        energy := 0.0
        for i, row := range next {
            mean := 0.0
            for _, j := range row {
                mean += f[j]
            }
            mean /= float64(len(row))
            energy += f[i] * (f[i] - mean)
            h[i] = (f[i] + mean) / 2
        }
        if old-energy < tolerance {
            return energy
        }
        old = energy
        f, h = h, f
    }
}
```

::: check chk:kazh-expanders
1. For which $n$ is the gap of the cycle with $n$ vertices less than $\frac{1}{100}$?
2. A graph with $4$ edges at each vertex has $1000$ vertices and the gap $0.1$. How many edges leave a set of $500$ vertices at least?
3. $\mathbb{Z}$ has the finite quotients $\mathbb{Z}/n$. Where does the proof of @thm:kazh-margulis fail for them?
:::
