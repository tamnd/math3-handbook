---
title: The chromatic number of G(n, 1/2)
---

A proper coloring of a graph splits its vertices into independent sets (@def:chromatic-number). So $\chi(G) \ge n / \alpha(G)$ for a graph $G$ on $n$ vertices, and in $G(n, 1/2)$ this gives about $n / (2 \log_2 n)$ colors. Bollobás [@bollobas1988] showed that this lower bound is the right value. The proof below uses the tail bound of @thm:jsn-clique-tail in every set of $n / \log_2^2 n$ vertices.

## Bollobás's theorem

::: theorem thm:jsn-chromatic (The chromatic number of G(n, 1/2)) {lean="none: rests on thm:jsn-clique-tail; the proof is long"}
For each $\varepsilon > 0$,
$$ \mathbb{P}\Big( (1 - \varepsilon) \frac{n}{2 \log_2 n} \le \chi(G(n, 1/2)) \le (1 + \varepsilon) \frac{n}{2 \log_2 n} \Big) \to 1 . $$
:::

::: proof
Let $G = G(n, 1/2)$ and $L = \log_2 n$.

The lower bound. By @cor:jsn-independence-number, $\alpha(G) < 2L + 2$ whp. Then $\chi(G) \ge n / \alpha(G) > n / (2L + 2)$, and this is at least $(1 - \varepsilon) \, n / (2L)$ for large $n$.

The upper bound. Let $m = \lfloor n / L^2 \rfloor$, so that $m \ge n / (2L^2)$ for large $n$. Let $k = k_0(m) - 3$, where $k_0(m)$ is the $k_0$ of $G(m, 1/2)$. For an $m$-set $W$ of vertices, the induced graph $G[W]$ has the law of $G(m, 1/2)$. By @thm:jsn-clique-tail for its complement, for large $n$,
$$ \mathbb{P}\big( \alpha(G[W]) < k \big) \le \exp\Big( -\frac{m^2}{6 (2 \log_2 m + 1)^8} \Big) \le \exp\Big( -\frac{n^2}{24 L^4 (2L + 1)^8} \Big) , $$
since $m^2 \ge n^2 / (4L^4)$ and $\log_2 m \le L$. There are at most $2^n$ sets $W$. By @thm:union-bound, the probability that some $m$-set $W$ has $\alpha(G[W]) < k$ is at most $2^n \exp\big( -n^2 / (24 L^4 (2L + 1)^8) \big)$, and this tends to $0$.

Now let every $m$-set have an independent set of size $k$. Then so does every set of at least $m$ vertices. Color $G$ as follows. While at least $m$ vertices have no color, choose an independent set of $k$ of them and give it a new color. Each step colors $k$ vertices, so there are at most $n/k$ steps. Give each of the fewer than $m$ vertices left a color of its own. This is a proper coloring with at most $n/k + m$ colors.

It remains to bound $k$ from below. By @prop:smm-clique-k0, $k_0(m) > 2 \log_2 m - 2 \log_2 \log_2 m - 2$. Here $\log_2 m \ge L - 1 - 2 \log_2 L$ and $\log_2 \log_2 m \le \log_2 L$. So $k > 2L - 6 \log_2 L - 7$, and
$$ \chi(G) \le \frac{n}{2L - 6 \log_2 L - 7} + \frac{n}{L^2} \le (1 + \varepsilon) \frac{n}{2L} $$
whp, for large $n$.
:::

The union bound runs over $2^n$ sets, so the proof needs a tail bound much smaller than $2^{-n}$. The bound of Chapter 3 is a power of $n$, and it is too weak for this. Bollobás proved the tail bound with the exposure martingale of the largest number $Y$ of edge-disjoint cliques of size $k$. $Y$ changes by at most $1$ when one edge changes, so @cor:expo-graph-lipschitz applies, and a lower bound on $\mathbb{E} Y$ gives a bound of the form $e^{-n^{2 - o(1)}}$. Chapter 7 gives the background (@thm:expo-bounded-differences, @prop:expo-independence).

## Coloring by large independent sets

The proof suggests a coloring algorithm: remove a large independent set, give it a color, and repeat. The program takes a largest independent set at each step. It finds the set as a largest clique of the complement, by the search of @alg:smm-clique-number.

::: algorithm alg:jsn-greedy-coloring (Coloring by repeated large independent sets)
1. let $U$ be the set of all vertices, and let $c = 0$
2. while $U$ is not empty, find a largest independent set $I \subseteq U$
3. give the vertices of $I$ the color $c$, remove $I$ from $U$, and add $1$ to $c$
4. return the colors and the number $c$ of colors
:::

```go file=examples/D4/janson/janson.go region=greedy-coloring
k := 0
for count(left) > 0 {
    for _, v := range h.MaxClique(left) {
        color[v] = k
        left[v/64] &^= 1 << (v % 64)
    }
    k++
}
```

Here `h` is the complement of the graph, and `left` holds the vertices of $U$ as bits. The coloring is proper, since each class is independent. The first class has the size $\alpha(G)$, so the number of colors is at least $n / \alpha(G)$. The test checks both facts, and it checks that the class sizes do not increase. Each step solves a hard problem, so the program is slow for large $n$. Grimmett and McDiarmid [@grimmettmcdiarmid1975] showed that the greedy coloring, which gives each vertex in turn the least color not used by its neighbors, uses about $n / \log_2 n$ colors whp. @fig:jsn-coloring shows the classes that the program finds for one sample.

::: figure fig:jsn-coloring {fig=d4-jsn-coloring width=1}
The sizes of the $28$ color classes that @alg:jsn-greedy-coloring finds for one sample of $G(200, 1/2)$ (seed 3), in order: $11, 11, 11, 10, 10, 10$, then seven classes of size $9$, and on down to $3, 2, 1, 1$. The dots give $k_0(m)$ for the number $m$ of vertices left before each step, and each dot is within $1$ of its bar. The first $16$ classes cover $150$ vertices. Since $\alpha = 11$, at least $\lceil 200/11 \rceil = 19$ colors are necessary.
:::

The class sizes follow $k_0$ of the vertices left, as in the proof. The last $12$ classes color the last $50$ vertices, and they are small, since few vertices are left. The proof gives the few vertices left a color each, and the cost $m = n / \log_2^2 n$ is small only for large $n$. @fig:jsn-chromatic compares the number of colors with the bounds for $n \le 200$.

::: figure fig:jsn-chromatic {fig=d4-jsn-chromatic width=1}
Bounds on $\chi(G(n, 1/2))$ for $n = 25, 50, \dots, 200$, where each graph is the subgraph of the sample of @fig:jsn-coloring (seed 3) on its first $n$ vertices. The filled dots are the numbers of colors of @alg:jsn-greedy-coloring, from $8$ to $28$. The open dots are the lower bounds $\lceil n/\alpha \rceil$, from $4$ to $19$. The blue curve $n/(2 \log_2 n)$ ends at $13.08$, below all dots, and the dashed curve $n/\log_2 n$ ends at $26.16$.
:::

At these sizes the two sides of @thm:jsn-chromatic are far apart. The lower bound $n/\alpha$ lies above $n/(2 \log_2 n)$, since $\alpha$ is near $k_0$, which is less than $2 \log_2 n$ by $2 \log_2 \log_2 n + O(1)$. The convergence in the theorem is slow.

::: check chk:jsn-chromatic
1. Why does every set of at least $m$ vertices have an independent set of size $k$ when every $m$-set has one?
2. For $n = 2^{20}$, find $m = \lfloor n / \log_2^2 n \rfloor$ and the bound $n/k + m$ with $k = 2L - 6 \log_2 L - 7$ rounded down.
3. Is the output of @alg:jsn-greedy-coloring always an optimal coloring?
:::
