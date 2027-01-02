---
title: Where the method fails
---

The bound of @thm:canp-broder is polynomial only when $q$ is. For sparse bipartite graphs $q$ can be exponential in $n$. Then both routes to the perfect matchings break down: the Broder chain rarely visits a perfect matching, and the Jerrum-Sinclair chain needs an exponential activity. The example is in Jerrum's lectures [@jerrum2003, Section 5.4 and Figure 5.4].

Let $k \ge 1$. The graph $H_k$ has a vertex $u$, then $k$ hexagons, then a vertex $v$. In each hexagon we mark two opposite vertices $a_i$ and $b_i$, at the distance $3$ on the hexagon. The edges are the $6k$ edges of the hexagons, the edge $u a_1$, the edges $b_i a_{i+1}$ for $1 \le i < k$, and the edge $b_k v$. @fig:canp-ratio shows $H_2$ on the left.

::: proposition prop:canp-exponential-ratio (Exponentially many near-perfect matchings) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, by induction on k with the matchings of a hexagon listed by decide"}
The graph $H_k$ is bipartite, with $2n = 6k + 2$ vertices and $7k + 1$ edges. It has exactly one perfect matching, and exactly $2^k$ near-perfect matchings with the holes $u$ and $v$. So
$$
q \ge 2^k = 2^{(n-1)/3} , \qquad \pi(\mathcal{M}_n) \le \frac{1}{1 + 2^k}
$$
for the Broder chain, and $\pi_\lambda(\mathcal{M}_n) \le \lambda / (\lambda + 2^k)$ for the monomer-dimer model with the activity $\lambda$.
:::

::: proof
The counts of vertices and edges are clear. Colour the vertices of each hexagon alternately black and white, so that $a_i$ and $b_i$, at an odd distance, get different colours, and choose the colours so that $a_i$ is white for all $i$. Colour $u$ black and $v$ white. Then $b_i$ is black, and each edge $u a_1$, $b_i a_{i+1}$, $b_k v$ joins a black and a white vertex. So $H_k$ is bipartite.

Let $M$ be a perfect matching. The vertex $u$ has only the neighbour $a_1$, so $u a_1 \in M$. Suppose that $a_i$ is covered by an edge outside hexagon $i$. The other $5$ vertices of hexagon $i$ form a path with $b_i$ in the middle. An odd number of vertices has no perfect matching, so $b_i$ is matched outside the hexagon, by the edge $b_i a_{i+1}$, or by $b_k v$ if $i = k$. The remaining two edges of the path, one on each side of $b_i$, are then forced. By induction on $i$ this fixes $M$, and the edges found in this way do form a perfect matching. So $m_n = 1$.

Now let $N$ be a near-perfect matching with the holes $u$ and $v$. Then $a_1$ is matched inside hexagon $1$. If $b_1$ were matched to $a_2$, then $5$ vertices of hexagon $1$ would be matched among themselves, which is impossible. So hexagon $1$ is matched inside itself, and in the same way, by induction, each hexagon is. A hexagon has exactly $2$ perfect matchings, so there are $2^k$ such $N$. Thus $q = m_{n-1} \ge 2^k$, and $n = 3k + 1$. For the Broder chain, $\pi(\mathcal{M}_n) = 1/(1 + q)$ by @thm:canp-broder. For the monomer-dimer model, $Z(\lambda) \ge \lambda^n + 2^k \lambda^{n-1}$, and $\pi_\lambda(\mathcal{M}_n) = \lambda^n / Z(\lambda) \le \lambda / (\lambda + 2^k)$.
:::

The program `TestHexagons` checks the proposition for $k \le 8$. It also counts all near-perfect matchings: for $k = 1, \dots, 8$ there are
$$
10, \ 35, \ 92, \ 213, \ 462, \ 967, \ 1984, \ 4025 ,
$$
so $q$ is in fact larger than $2^k$. @fig:canp-ratio compares these values of $q$ with $n^2$: they pass $n^2$ at $k = 4$, where $q = 213 > 169 = n^2$, and for $k = 3$ still $q = 92 < 100$.

::: figure fig:canp-ratio {fig=d15-canp-ratio width=0.95}
Left: the graph $H_2$, with its unique perfect matching drawn thick. Right: the ratio $q$ of near-perfect to perfect matchings against $n$, on a logarithmic scale. The points are for $K_{n,n}$ (where $q = n$), for the cycle $C_{2n}$ (where $q = n^2/2$) and for $H_k$ with $n = 3k + 1$. The dashed line is $n^2$, the bound of @prop:canp-dense-ratio.
:::

What fails here, and what does not? The proposition shows that the stationary law of the Broder chain gives the perfect matchings a share of at most $1/(1 + 2^k)$. So even exact samples from $\Omega$ find a perfect matching only rarely, and an estimate of $m_n / |\Omega|$ from them needs about $2^k$ samples. For $k = 1, 2, 3$ the shares are $\frac{1}{11} \approx 0.091$, $\frac{1}{36} \approx 0.028$ and $\frac{1}{93} \approx 0.011$. The Jerrum-Sinclair chain gives the perfect matchings a share of at least $\frac12$ only for $\lambda \ge 2^k$, and then the bound of @thm:canp-monomer-dimer contains the factor $\bar\lambda^2 \ge 4^k$.

The bound of @thm:canp-broder is also exponentially small here, but this does not prove that the Broder chain on $H_k$ is slow: a lower bound on the gap says nothing when it is small. The program computes the exact gaps $0.0411$, $0.0149$ and $0.0036$ for $k = 1, 2, 3$. They fall with $k$, but three values prove nothing about large $k$. The real obstacle is the small share of $\mathcal{M}_n$, which no analysis of the mixing time can repair.

This is the place where the method of this chapter stops. Chapter 12 changes the stationary law. It weights each near-perfect matching by the places of its holes, so that the perfect matchings get a fair share again. It builds a sequence of such weights that starts at the complete bipartite graph. In this way Jerrum, Sinclair and Vigoda count the perfect matchings of every bipartite graph.

::: check chk:canp-fails

1. Find the unique perfect matching of $H_1$, and the $2$ near-perfect matchings with the holes $u$ and $v$.
2. Is $H_k$ dense in the sense of @sec:canp-dense for some $k$?
:::
