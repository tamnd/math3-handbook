---
title: The chromatic number takes few values
---

The chromatic number is vertex Lipschitz, so part 2 of @cor:expo-graph-lipschitz gives a window of the size $\sqrt{n}$ around its mean. For sparse graphs Shamir and Spencer [@shamirspencer1987] found a much smaller window. They applied the corollary to the number of vertices that spoil a coloring with few colors.

## Paths of the martingale

@fig:expo-paths shows the vertex exposure martingale of $\chi$ on six vertices. The paths start at the mean, and each step reveals the pairs from one new vertex to the earlier ones.

::: figure fig:expo-paths {fig=d4-expo-paths width=1}
The vertex exposure martingale $Y_1, \dots, Y_6$ of the chromatic number of $G(6, 1/2)$ along 20 sampled graphs (seed 11). The means are exact, over all $2^{15}$ graphs on $[6]$. Every path starts at $\mathbb{E}\chi = 98513/32768 \approx 3.01$ and moves by at most 1 at each step. The paths end at 2, 3 and 4 for 4, 11 and 5 graphs.
:::

A search finds the chromatic number of a graph of 60 vertices.

::: algorithm alg:expo-chromatic-exact (The exact chromatic number)
1. let $b = n$, since $n$ colors always suffice, and call $\mathrm{place}(0)$ with no vertex colored; here $\mathrm{place}(u)$, with $u$ colors in use, does steps 2 to 4
2. if every vertex has a color, let $b = u$ and return
3. choose an uncolored vertex $v$ whose colored neighbors show the most different colors
4. for each color $c = 1, \dots, \min(u + 1, b - 1)$ that no neighbor of $v$ has: give $v$ the color $c$, call $\mathrm{place}(\max(u, c))$, and remove the color of $v$
5. return $b$
:::

A new color is always the color $u + 1$, so the search does not try colorings that differ only in the names of the colors. Each branch stops when it would need $b$ colors, so the last coloring found uses the fewest colors.

```go file=examples/D4/martingale/martingale.go region=chromatic
// ChromaticNumber gives the least number of colors of a proper coloring of g, for at most MaxChromatic vertices.
// It colors next the vertex that sees the most colors, tries the colors in order, and stops a branch that uses as
// many colors as the best coloring found so far.
func ChromaticNumber(g Graph) (int, error) {
    if g.N < 0 || g.N > MaxChromatic {
        return 0, ErrSize
    }
    color := make([]int, g.N) // 0 means not colored yet
    best := g.N
    var place func(done, used int)
    place = func(done, used int) {
        if done == g.N {
            best = used
            return
        }
        v, seen := -1, -1
        for w := 0; w < g.N; w++ {
            if color[w] != 0 {
                continue
            }
            var mask uint64
            for u := 0; u < g.N; u++ {
                if color[u] != 0 && g.HasEdge(u, w) {
                    mask |= 1 << uint(color[u])
                }
            }
            if s := bits.OnesCount64(mask); s > seen {
                v, seen = w, s
            }
        }
        for c := 1; c <= used+1 && c < best; c++ {
            free := true
            for u := 0; u < g.N; u++ {
                if color[u] == c && g.HasEdge(u, v) {
                    free = false
                    break
                }
            }
            if free {
                color[v] = c
                place(done+1, max(used, c))
                color[v] = 0
            }
        }
    }
    place(0, 0)
    return best, nil
}
```

The test `TestChromaticEdgeLipschitz` changes one random pair in each of 100 graphs $G(20, 1/2)$ (seed 7) and checks that $\chi$ changes by at most 1. `TestChromaticKnown` checks the empty graph, a path, the cycle $C_7$, the complete graph $K_7$ and the Petersen graph.

## Small sets are 3-colorable

In a sparse random graph the small sets of vertices span few edges. A graph that needs four colors has a part with many edges, so small sets need at most three colors.

::: lemma lem:expo-three-colorable (Small sets are 3-colorable) {lean="none: a first moment bound on dense small subgraphs of `G(n, p)`; the proof is long"}
Let $\alpha > 5/6$ and $c > 0$ be fixed, and let $p = n^{-\alpha}$. Then whp every set of at most $c \sqrt{n}$ vertices of $G(n, p)$ spans a 3-colorable graph.
:::

::: proof
Suppose that some set $S$ with $|S| \le c \sqrt{n}$ spans a graph that is not 3-colorable. Choose $T \subseteq S$ minimal such that $G[T]$ is not 3-colorable, and let $t = |T|$. Each vertex $v$ of $T$ has at least 3 neighbors in $T$. Otherwise color $G[T \setminus \{v\}]$ with 3 colors, which is possible by the minimality of $T$, and give $v$ a color that its at most 2 neighbors do not use. So $G[T]$ has at least $3t/2$ edges. Also $t \ge 4$, since every graph on at most 3 vertices is 3-colorable.

Let $m = \lceil 3t/2 \rceil$. A set of $t$ vertices spans at least $m$ edges with probability at most $\binom{\binom{t}{2}}{m} p^m$. With $\binom{a}{m} \le (ea/m)^m$ and $\binom{t}{2} \le t^2/2$, this is at most $(e t^2 p/(2m))^m \le (etp/3)^m$. For $t \le c\sqrt{n}$ we have $etp/3 \le ec n^{1/2 - \alpha}/3 < 1$ for large $n$, so $(etp/3)^m \le (etp/3)^{3t/2}$. By the union bound (P1, @thm:union-bound),
$$ \mathbb{P}(\text{some } S \text{ fails}) \le \sum_{t=4}^{\lfloor c\sqrt{n} \rfloor} \binom{n}{t} \Big( \frac{etp}{3} \Big)^{3t/2} \le \sum_{t=4}^{\lfloor c\sqrt{n} \rfloor} \Big( \frac{en}{t} \Big)^t \Big( \frac{etp}{3} \Big)^{3t/2} . $$
The base of the $t$-th power is
$$ \frac{e^{5/2}}{3^{3/2}} \, n \, t^{1/2} \, p^{3/2} \le \frac{e^{5/2} c^{1/2}}{3^{3/2}} \, n^{5/4 - 3\alpha/2} = q . $$
Since $\alpha > 5/6$, the exponent $5/4 - 3\alpha/2$ is negative, and $q \to 0$. The sum is at most $\sum_{t \ge 4} q^t = q^4/(1 - q)$, which tends to 0.
:::

## The theorem of Shamir and Spencer

::: theorem thm:expo-shamir-spencer (Four values for sparse graphs) {lean="none: rests on lem:expo-three-colorable and martingale concentration"}
Let $\alpha > 5/6$ be fixed, and let $p = n^{-\alpha}$. Then there are integers $u = u(n)$ with
$$ \mathbb{P}\big( u \le \chi(G(n, p)) \le u + 3 \big) \to 1 \qquad \text{as } n \to \infty . $$
:::

::: proof
Let $G = G(n, p)$ and fix $\varepsilon$ with $0 < \varepsilon < 1$. Let $u = u(n, \varepsilon)$ be the least integer with $\mathbb{P}(\chi(G) \le u) > \varepsilon$. Then $\mathbb{P}(\chi(G) \le u - 1) \le \varepsilon$, so $\mathbb{P}(\chi(G) \ge u) \ge 1 - \varepsilon$.

Let $Y(H)$ be the least size of a set $S$ of vertices of $H$ such that $H - S$ has a coloring with $u$ colors. Then $Y$ is vertex Lipschitz. If $H$ and $H'$ agree off the vertex $v$ and $S$ works for $H$, then $H' - (S \cup \{v\})$ is a subgraph of $H - S$, so $S \cup \{v\}$ works for $H'$ and $Y(H') \le Y(H) + 1$.

Let $\lambda = \sqrt{\ln(1/\varepsilon)/2}$, so that $e^{-2\lambda^2} = \varepsilon$, and let $w = \lambda \sqrt{n - 1}$. Suppose that $\mathbb{E}Y \ge w$. Then the lower tail of part 2 of @cor:expo-graph-lipschitz gives
$$ \mathbb{P}(\chi(G) \le u) = \mathbb{P}(Y = 0) \le \mathbb{P}(Y - \mathbb{E}Y \le -w) \le \varepsilon , $$
against the choice of $u$. So $\mathbb{E}Y < w$, and the upper tail gives $\mathbb{P}(Y \ge 2w) \le \mathbb{P}(Y - \mathbb{E}Y \ge w) \le \varepsilon$.

So with probability at least $1 - \varepsilon$ there is a set $S$ of fewer than $2w \le 2\lambda \sqrt{n}$ vertices such that $G - S$ has a coloring with $u$ colors. By @lem:expo-three-colorable with $c = 2\lambda$, whp every such $S$ spans a 3-colorable graph. Three new colors on $S$ then give a coloring of $G$ with $u + 3$ colors. Hence
$$ \mathbb{P}\big( u(n, \varepsilon) \le \chi(G) \le u(n, \varepsilon) + 3 \big) \ge 1 - 2\varepsilon - o(1) . $$

It remains to remove $\varepsilon$. For $j \ge 2$ choose $n_j$ such that the probability above with $\varepsilon = 1/j$ is at least $1 - 3/j$ for all $n \ge n_j$, with $n_2 < n_3 < \cdots$. For $n_j \le n < n_{j+1}$ let $u(n) = u(n, 1/j)$, and for $n < n_2$ let $u(n) = 1$. For $n \ge n_j$ the probability is at least $1 - 3/j$, so it tends to 1.
:::

The proof never finds $u$. It shows only that the law of $\chi$ has most of its mass on four consecutive integers. Shamir and Spencer proved five values in this range, and the form with four values is in [@alon2016]. T. Łuczak proved two consecutive values for $\alpha > 5/6$ [@luczak1991], and N. Alon and M. Krivelevich extended this to every $\alpha > 1/2$ [@alonkrivelevich1997]. Shamir and Spencer also showed a bounded number of values for each $\alpha > 1/2$ (@exr:expo-bounded-values).

::: check chk:expo-chromatic
1. In the proof of @thm:expo-shamir-spencer, why is $\mathbb{P}(Y = 0) = \mathbb{P}(\chi(G) \le u)$?
2. For $\varepsilon = 0.01$, find $\lambda$ and the constant $c$ of @lem:expo-three-colorable that the proof uses.
3. Why does @lem:expo-three-colorable fail for $p = 1/2$?
:::
