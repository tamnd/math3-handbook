---
title: Large girth and large chromatic number again
---

D3 proved Erdős's theorem (@thm:vcol-erdos-girth): for all $k$ and $g$ there is a graph with [[girth|girth]] more than $g$ and chromatic number more than $k$. Its proof is the deletion method. A random graph $G(n, p)$ with $p = n^{\theta - 1}$ and $0 < \theta < 1/g$ has fewer than $n/2$ cycles of length at most $g$, and no independent set of size $a = \lceil 3 \ln n / p \rceil$, with a positive probability. One vertex is removed from each short cycle. The graph that remains has more than $n/2$ vertices, girth more than $g$, and $\alpha < a$, so its chromatic number is more than $n / (2a)$.

The first step needs the mean number of short cycles. D3 bounded it by $n^i p^i$ for each length $i$. Here is the exact value.

::: proposition prop:altr-short-cycles (Short cycles in a random graph) {lean="none: counts of cycles in `G(n, p)`, which needs a theory of copies in random graphs"}
Let $3 \le \ell \le n$. The mean number of cycles of length $\ell$ in $G(n, p)$ is
$$ \frac{n^{\underline{\ell}} \, p^\ell}{2 \ell} , \qquad n^{\underline{\ell}} = n (n - 1) \cdots (n - \ell + 1) . $$ {#eq:altr-cycles-mean}
So the mean number $X_g$ of cycles of length at most $g$ satisfies
$$ \mathbb{E}[X_g] = \sum_{\ell = 3}^{g} \frac{n^{\underline{\ell}} \, p^\ell}{2 \ell} \le \sum_{\ell = 3}^{g} \frac{(np)^\ell}{2 \ell} . $$
:::

::: proof
A sequence $(v_1, \dots, v_\ell)$ of distinct vertices gives the cycle with the edges $v_1 v_2, \dots, v_{\ell - 1} v_\ell, v_\ell v_1$ in $K_n$. There are $n^{\underline{\ell}}$ such sequences. Each cycle comes from $2 \ell$ sequences: the cycle has $\ell$ vertices at which a sequence can start, and two directions. So $K_n$ has $n^{\underline{\ell}} / (2 \ell)$ cycles of length $\ell$. A fixed cycle has $\ell$ edges, so by @lem:vcol-random-pairs it is in $G(n, p)$ with probability $p^\ell$. Linearity of expectation gives @eq:altr-cycles-mean, and the sum over $\ell$ gives the second claim, with $n^{\underline{\ell}} \le n^\ell$.
:::

With $p = n^{\theta - 1}$ we get $np = n^\theta$, and the bound is at most $g \, n^{\theta g}$. Since $\theta g < 1$, this is a small part of $n$ for large $n$. @fig:altr-girth shows how fast the mean falls behind $n$.

::: figure fig:altr-girth {fig=d4-altr-girth width=1}
The mean number of cycles of length 3 and 4 in $G(n, p)$ with $p = n^{\theta - 1}$, divided by $n/2$, for $\theta = 1/8$, $1/6$ and $1/5$. By Markov's inequality this ratio bounds the probability of at least $n/2$ short cycles. It tends to 0 like $n^{4\theta - 1}$.
:::

The deletion in D3 removes vertices, since vertices carry the bound on $\alpha$. When only the number of edges matters, it is better to remove edges.

::: example ex:altr-girth-edges (Many edges and no short cycle)
Let $g \ge 3$. We find a graph with $n$ vertices, girth more than $g$ and many edges. Take $G(n, p)$ with $np = t \ge 2$. The mean number of edges is $p \binom{n}{2} = t (n - 1)/2$. By @prop:altr-short-cycles, and the geometric sum with ratio $1/t \le 1/2$,
$$ \mathbb{E}[X_g] \le \frac{1}{6} \sum_{\ell = 3}^{g} t^\ell \le \frac{1}{6} \cdot \frac{t^g}{1 - 1/t} \le \frac{t^g}{3} . $$
Remove one edge from each short cycle. The mean number of edges that remain is at least $t (n - 1)/2 - t^g / 3$. Take $t = n^{1/(g - 1)}$, so that $t^g = t^{g - 1} t = n t$. The mean is then at least $t (n - 1)/2 - tn/3 = t (n - 3)/6$. So for $n \ge 2^{g - 1}$, some graph with $n$ vertices and girth more than $g$ has at least
$$ \frac{(n - 3) \, n^{1/(g - 1)}}{6} $$
edges. For $g = 4$ the graph has no $C_3$ and no $C_4$, and it has about $n^{4/3}/6$ edges. The incidence graph of a finite projective plane has girth 6 and about $n^{3/2} / (2 \sqrt{2})$ edges. So deletion gives a power of $n$ larger than 1, but not the best power.
:::

The same proof works for set systems. A $k$-uniform hypergraph is a family of $k$-sets, its edges, from a set of vertices. Its chromatic number is the least number of colors in a coloring of the vertices in which no edge is monochromatic. A cycle of length $\ell \ge 2$ is a sequence of distinct vertices $v_1, \dots, v_\ell$ and distinct edges $e_1, \dots, e_\ell$ with $v_i, v_{i+1} \in e_i$, where $v_{\ell + 1} = v_1$. A cycle of length 2 is a pair of edges that share two vertices.

::: proposition prop:altr-hypergraph-girth (Erdős and Hajnal) {lean="none: cycles in hypergraphs and a random construction; the proof is long"}
For all integers $k \ge 2$, $g \ge 2$ and $r \ge 2$, there is a $k$-uniform hypergraph with no cycle of length at most $g$ and chromatic number more than $r$.
:::

P. Erdős and A. Hajnal proved this in 1966 [@erdoshajnal1966]. A random $k$-uniform hypergraph with about $n^{1 + \theta}$ edges, for a small $\theta > 0$, has few short cycles and no large independent set. Removing one vertex from each short cycle finishes the proof, as for graphs. For $k = 2$ it is @thm:vcol-erdos-girth.

::: check chk:altr-girth
1. How many cycles of length 4 does $K_5$ have? Check your answer with @eq:altr-cycles-mean.
2. Why does @ex:altr-girth-edges remove edges, while the proof of @thm:vcol-erdos-girth removes vertices?
3. In @prop:altr-short-cycles, which step uses that the $\ell$ edges of a cycle are distinct pairs?
:::
