---
title: Hypergraphs and property B
---

A graph is a family of 2-sets. Many problems need larger sets, such as the lines of a finite geometry or the lists of a list coloring. This section colors the points of such a family so that no set of the family is [[monochromatic]], and finds how many sets it takes to block every coloring.

## Hypergraphs

::: definition def:fmm-hypergraph (Hypergraph)
A **hypergraph** $H = (V, E)$ is a finite set $V$ of points, also called vertices, with a set $E$ of nonempty subsets of $V$, called edges. Let $k \ge 1$. The hypergraph $H$ is a **k-uniform hypergraph** when every edge has exactly $k$ points. A **uniform hypergraph** is a hypergraph that is $k$-uniform for some $k$.
:::

A 2-uniform hypergraph is a simple graph. The lines of the plane through 7 points in @fig:fmm-fano form a 3-uniform hypergraph with 7 edges. All $k$-subsets of a set of $n$ points form the complete $k$-uniform hypergraph, with $\binom{n}{k}$ edges.

::: definition def:fmm-property-b (Property B)
A hypergraph $H = (V, E)$ has **property B** if there is a coloring of $V$ in two colors, red and blue, such that no edge is monochromatic. Such a coloring is good for $H$.
:::

The name honors Felix Bernstein, who studied such colorings for families of infinite sets in 1908. A graph has property B exactly when it is a [[bipartite-graph|bipartite graph]]. Removing edges keeps property B, and adding edges can destroy it. So we ask how few edges a $k$-uniform hypergraph without property B can have.

::: definition def:fmm-m-k (The number $m(k)$)
For $k \ge 2$, let $m(k)$ be the least number of edges of a $k$-uniform hypergraph without property B.
:::

The triangle has no 2-coloring of its vertices in which every edge has both colors, and every graph with at most 2 edges is a forest, which is bipartite. So $m(2) = 3$. The complete $k$-uniform hypergraph on $2k - 1$ points has no property B: in any coloring, one color has at least $k$ points, and these contain an edge. So $m(k) \le \binom{2k-1}{k} < 4^k$. D3 used this family to build bipartite graphs that are not $k$-choosable (@thm:lcol-bipartite-not-choosable), and @sec:fmm-list does the same with a smaller family.

## A random coloring

::: theorem thm:fmm-property-b-lower (Erdős)
Let $k \ge 2$. Every $k$-uniform hypergraph with fewer than $2^{k-1}$ edges has property B. Hence $m(k) \ge 2^{k-1}$.
:::

::: proof
Let $H = (V, E)$ be $k$-uniform with $|E| < 2^{k-1}$. Color each point red or blue by a fair coin, independently. An edge $e$ is monochromatic when its $k$ points are all red or all blue, which has probability $2 \cdot 2^{-k} = 2^{1-k}$. Let $X$ be the number of monochromatic edges. By @eq:fmm-mean-count,
$$
\mathbb{E} X = |E| \, 2^{1-k} < 1.
$$
By @eq:fmm-first-moment, $P(X = 0) > 0$. So some coloring has no monochromatic edge, and $H$ has property B.
:::

The proof gives more than a coloring. A random coloring is good with probability at least $1 - |E| \, 2^{1-k}$. If we draw colorings until one is good, the number of draws has a geometric law, with the mean at most $1/(1 - |E| \, 2^{1-k})$.

::: algorithm alg:fmm-random-coloring (Random colorings until one is good)
```go file=examples/D4/propertyb/propertyb.go region=randomcoloring
// RandomColoring colors each point red or blue by a fair coin, and tries
// again while some edge is monochromatic, at most tries times. It returns the
// set of red points and the number of colorings drawn; ok is false when all
// tries failed.
func RandomColoring(rng *rand.Rand, h Hypergraph, tries int) (red uint64, used int, ok bool) {
    for used = 1; used <= tries; used++ {
        red = rng.Uint64() >> uint(64-h.N)
        if h.Monochromatic(red) == 0 {
            return red, used, true
        }
    }
    return 0, tries, false
}
```
:::

The test of the package takes a 5-uniform family of 15 random edges on 20 points, so the bound says each draw is good with probability at least $1/16$. In $10\,000$ runs with the generator PCG(2, 0) the mean number of draws was about $2.27$. The bound $|E| \, 2^{1-k}$ counts a coloring with two bad edges twice, so the true probability of a good draw is much larger.

## A random hypergraph

For an upper bound on $m(k)$ we choose the edges at random. Many independent edges defeat a fixed coloring with probability near 1, and the union bound over all colorings finishes the proof.

::: theorem thm:fmm-property-b-upper (Erdős)
For every $k \ge 2$, $m(k) < k^2 2^k$. Moreover $m(k) \le (1 + o(1)) \frac{\sqrt e \ln 2}{2} k^2 2^k$ as $k \to \infty$.
:::

::: proof
Let $v = k^2$ when $k$ is even and $v = k^2 + 1$ when $k$ is odd. Then $v = 2u$ is even, and $u \ge k$. Let $V$ be a set of $v$ points, and let
$$
p = \frac{2 \binom{u}{k}}{\binom{v}{k}}.
$$
Choose $k$-subsets $F_1, \dots, F_m$ of $V$, each uniform among all $\binom{v}{k}$ of them, independently. Repeats are allowed.

Fix a coloring $\chi$ of $V$ with $a$ red points and $v - a$ blue points. A uniform $k$-subset is monochromatic under $\chi$ with probability $f(a)/\binom{v}{k}$, where $f(a) = \binom{a}{k} + \binom{v-a}{k}$. By Pascal's rule, $f(a + 1) - f(a) = \binom{a}{k-1} - \binom{v-a-1}{k-1}$. For $a < u$ we have $a \le u - 1 < u \le v - a - 1$, so $f(a + 1) \le f(a)$. Since $f(a) = f(v - a)$, the least value of $f$ is $f(u) = 2\binom{u}{k}$. So each $F_i$ is monochromatic under $\chi$ with probability at least $p$, and
$$
P(\text{no } F_i \text{ is monochromatic under } \chi) \le (1 - p)^m \le e^{-pm}.
$$
There are $2^v$ colorings. By the union bound (@thm:union-bound), the probability that some coloring is good for all $F_i$ is at most $2^v e^{-pm}$. This is less than 1 when $m > v \ln 2/p$. Take $m = \lfloor v \ln 2/p \rfloor + 1$. Then some choice of $F_1, \dots, F_m$ has no good coloring. The distinct sets among them form a $k$-uniform hypergraph with at most $m$ edges and without property B, so $m(k) \le m$.

It remains to bound $p$ from below. We have
$$
\frac{\binom{u}{k}}{\binom{v}{k}} = \prod_{i=0}^{k-1} \frac{u - i}{2u - i} = 2^{-k} \prod_{i=0}^{k-1} (1 - x_i), \qquad x_i = \frac{i}{v - i}.
$$
Since $v - i \ge k^2 - k + 1$, each $x_i \le (k - 1)/(k^2 - k + 1) < 1/k \le 1/2$. Also $\sum_i x_i \le \frac{k(k-1)/2}{k^2 - k + 1} < \frac12$ and $\sum_i x_i^2 \le \frac1k \sum_i x_i < \frac{1}{2k}$. For $0 \le x \le 1/2$, the series $\ln(1 - x) = -x - x^2/2 - x^3/3 - \cdots$ is at least $-x - \frac{x^2}{2}(1 + x + x^2 + \cdots) = -x - \frac{x^2}{2(1-x)} \ge -x - x^2$. So $1 - x \ge e^{-x - x^2}$, and
$$
p \ge 2^{1-k} \exp\Big(-\sum_i x_i - \sum_i x_i^2\Big) \ge 2^{1-k} e^{-1/2 - 1/(2k)}.
$$
Hence
$$
m \le \frac{v \ln 2}{p} + 1 \le (k^2 + 1) \ln 2 \cdot 2^{k-1} e^{1/2 + 1/(2k)} + 1.
$$ {#eq:fmm-property-b-upper}
Divide by $k^2 2^k$. For $k = 2$ the quotient is $\frac54 \cdot \frac{\ln 2}{2} e^{3/4} + \frac{1}{16} < 0.92 + 0.07 < 1$. For $k \ge 3$ it is at most $\frac{10}{9} \cdot \frac{\ln 2}{2} e^{2/3} + \frac{1}{72} < 0.77$. So $m(k) < k^2 2^k$. As $k \to \infty$, $(k^2 + 1)/k^2 \to 1$ and $e^{1/(2k)} \to 1$, which gives the second claim.
:::

The constant is $\sqrt e \ln 2/2 \approx 0.571$. So the two bounds for $m(k)$ differ by a factor of order $k^2$. @fig:fmm-property-b shows them for small $k$.

::: figure fig:fmm-property-b {fig=d4-fmm-property-b width=0.85}
Bounds for $m(k)/2^k$ on a logarithmic scale with base 2, for $k = 2, \dots, 14$. The dashed line $1/2$ is the lower bound of @thm:fmm-property-b-lower. The dots are the number $m$ of the proof of @thm:fmm-property-b-upper, between the curves $k^2$ and $0.571 k^2$. The hollow dots are the true values $m(2) = 3$ and $m(3) = 7$.
:::

The proof works for each $k$, but it is crude for small $k$: it gives $m(2) \le 9$, $m(3) \le 42$ and $m(4) \le 145$. The test of the package draws random families of 3-sets on $v = 10$ points with the generator PCG(3, 0). Of 1000 families with 42 edges, 944 had no property B. Of 1000 families with 20 edges, 59 had none.

## The Fano plane

For $k = 3$ there is a small and famous example. On the residues modulo 7, take the seven lines $\{i, i + 1, i + 3\}$. The differences of $0, 1, 3$ are $\pm 1$, $\pm 2$, $\pm 3$, which are all nonzero residues. So every two points lie on exactly one line, and two lines meet in at most one point. Each point lies on 3 lines, since the lines through it cover the 6 other points in pairs.

::: figure fig:fmm-fano {fig=d4-fmm-fano width=0.9}
The plane with 7 points and 7 lines as a 3-uniform hypergraph without property B. (a) The lines $\{i, i + 1, i + 3\}$ modulo 7: the three sides, the three medians and the circle. (b) A coloring with one monochromatic line, the blue line $\{0, 1, 3\}$. Of all 128 colorings, none has fewer than one monochromatic line.
:::

::: proposition prop:fmm-m3 (The value of $m(3)$)
The seven lines of @fig:fmm-fano form a 3-uniform hypergraph without property B, and $m(3) = 7$.
:::

::: proof
Color the 7 points red and blue, and let $C$ be a color class with at least 4 points. If $|C| \ge 5$, the other class has at most 2 points. At most $3 + 3 - 1 = 5$ lines meet two given points, so some line lies inside $C$. Let $|C| = 4$ and suppose $C$ contains no line. Then each line meets $C$ in at most 2 points, so the 6 pairs of points of $C$ lie on 6 distinct lines, with 2 points of $C$ each. These give 12 pairs of a point of $C$ and a line through it. Since each point lies on 3 lines, there are exactly $4 \cdot 3 = 12$ such pairs. So the seventh line misses $C$, and it is the other color class. In every case some line is monochromatic, and $m(3) \le 7$.

For $m(3) \ge 7$, let $H$ be a 3-uniform hypergraph with at most 6 edges and without property B. We may assume that removing any edge gives property B, and we drop the points in no edge. Then every point lies on at least 2 edges. Indeed, let $v$ lie on one edge $e$ only. A good coloring of $H$ without $e$ either is good for $H$ or makes $e$ monochromatic, and then a change of the color of $v$ makes $e$ good and changes no other edge. So $3|E| \ge 2|V|$, and $H$ has at most 9 points. Adding edges keeps the lack of property B. So we get 6 distinct edges on the points $0, \dots, 8$, one of them $\{0, 1, 2\}$, without property B. The program tries all choices of 5 more edges from the other 83 triples, $\binom{83}{5} = 29\,034\,396$ families, and finds a good coloring for each with @alg:fmm-property-b-search. This contradiction shows $m(3) \ge 7$.
:::

::: algorithm alg:fmm-property-b-search (Search for a good coloring)
```go file=examples/D4/propertyb/propertyb.go region=search
// PropertyB goes through all 2^N colorings, N <= 30, and returns the set of
// red points of a coloring with no monochromatic edge; ok is false when there
// is none. The point N-1 stays blue, since swapping the colors keeps a good
// coloring good.
func PropertyB(h Hypergraph) (red uint64, ok bool) {
    for red = 0; red < 1<<uint(h.N-1); red++ {
        if h.Monochromatic(red) == 0 {
            return red, true
        }
    }
    return 0, false
}
```
:::

The Fano plane is a minimal example in a strong sense. Remove any line $L$, color the points of $L$ red and the other four points blue. Each other line meets $L$ in exactly one point, so it has one red point and two blue points. The value $m(4) = 23$ is also known, from a long computer search, and $m(k)$ is unknown for every $k \ge 5$. Radhakrishnan and Srinivasan improved the lower bound to $c \sqrt{k/\ln k} \, 2^k$ with a random coloring followed by a careful recoloring. The upper bound $C k^2 2^k$ is still the best known.

::: check chk:fmm-property-b
1. Does a hypergraph with an edge of one point have property B?
2. Use @thm:fmm-property-b-lower to show that every 4-uniform hypergraph with 7 edges has property B.
3. In the proof of @thm:fmm-property-b-upper with $k = 2$, compute $v$, $u$ and $p$.
:::
