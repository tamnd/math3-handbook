---
title: The largest H-free subgraph of a random graph
---

## The question

By Mantel's theorem the largest triangle-free subgraph of $K_n$ has about one half of the edges of $K_n$. Now replace $K_n$ by the [[binomial-random-graph|random graph]] $G(n, p)$ (@def:gnp-model), in which each pair in $[n]$ is an edge with probability $p$, independently of the others. Must we again delete about one half of the edges to destroy all triangles?

If $p$ is small, this is not so.

::: example ex:hcon-random-triangles (Triangles and edges for $p = n^{-1/2}$)
The expected number of edges of $G(n, p)$ is $\binom n2 p$, and the expected number of triangles is $\binom n3 p^3$. The quotient of the second and the first is $\frac{n-2}{3} p^2$. For $p = n^{-1/2}$ the two expected numbers are about $\frac12 n^{3/2}$ and $\frac16 n^{3/2}$. So they have the same order.

For $p = c\, n^{-1/2}$ with small $c$ there are about $\frac13 c^2$ triangles for each edge. We can delete one edge from each triangle and keep nearly all edges. For $p = c\, n^{-1/2}$ with large $c$ each edge lies in many triangles, about $c^2$ on average. Then this method is not possible.
:::

For a general graph $H$ the same calculation leads to the 2-density. Let $F$ be a subgraph of $H$ with $v(F) \ge 3$ and $e(F) \ge 2$. The number of copies of $F$ in $G(n, p)$ has the order $n^{v(F)} p^{e(F)}$, and the number of edges has the order $n^2 p$. The two orders are equal for $p = n^{-(v(F)-2)/(e(F)-1)}$. The largest of these powers belongs to the subgraph that attains the maximum $m_2(H)$, and it is $n^{-1/m_2(H)}$. @fig:hcon-random-turan shows the case of triangles.

::: figure fig:hcon-random-turan {fig=d7-hcon-random-turan width=1}
The part of the edges of $G(n, p)$ that a largest triangle-free subgraph has. Left: values computed exactly for 200 random graphs on 12 vertices for each $p = 0.1, 0.2, \dots, 0.9$, and for $K_{12}$ at $p = 1$. The point is the quotient of the two sums of edges. For $K_{12}$ it is $\frac{36}{66}$. Right: the limit for $n \to \infty$ if $p = n^{-a}$, by @prop:hcon-sharp and @thm:hcon-random-turan. For $a > 1$ there are typically no triangles at all, for $\frac12 < a < 1$ they are few compared with the edges, and for $a < \frac12$ only one half of the edges can stay.
:::

## The theorem

The next theorem is the **random Turán theorem**. D. Conlon and W. T. Gowers [@conlongowers2016] and M. Schacht [@schacht2016] found it independently, with other methods. Special cases were known before.

::: theorem thm:hcon-random-turan (Conlon and Gowers; Schacht)
Let $H$ be a graph that has a vertex of degree at least 2, and let $\varepsilon > 0$. There is a constant $C$ with the following property. Let $p = p(n)$ with $C n^{-1/m_2(H)} \le p \le 1$ for all large $n$. Then the probability that each $H$-free subgraph of $G(n, p)$ has at most
$$ (\pi(H) + \varepsilon)\, p \binom n2 $$
edges tends to 1 as $n \to \infty$.
:::

The proof takes a union over all containers. For a fixed container $W$ with at most $\big( \pi(H) + \frac{\varepsilon}{4} \big) \binom n2$ edges, the random graph has more than $(\pi(H) + \varepsilon) p \binom n2$ edges in $W$ only with a probability $e^{-c p n^2}$. But there are $n^{C' n^{2 - 1/m}}$ containers. This is too many by a factor $\log n$ in the exponent, if $p$ is only a constant times $n^{-1/m}$. The way out is that the fingerprint $S$ must lie in the random graph too. This has the probability $p^{\lvert S \rvert}$. We state this step for all sets, since it has other uses.

::: lemma lem:hcon-union (Sum over fingerprints)
Let $V$ be a set with $N \ge 1$ elements. Let $0 \le \alpha \le 1$, $0 < \varepsilon \le 1$, $0 < p \le 1$ and $\lambda = \varepsilon^3/400$. Let $\mathcal{I}$ be a family of subsets of $V$. Suppose that $f$ is a function from subsets of $V$ to subsets of $V$, and that each $I \in \mathcal{I}$ has a subset $S(I)$ with
$$ S(I) \subseteq I \subseteq f(S(I)) , \qquad \lvert S(I) \rvert \le \lambda p N , \qquad \lvert f(S(I)) \rvert \le \Big( \alpha + \frac{\varepsilon}{4} \Big) N . $$
Let $V_p$ be a random subset of $V$ that contains each element with probability $p$, independently. Then the probability that $V_p$ contains a member $I$ of $\mathcal{I}$ with $\lvert I \rvert \ge (\alpha + \varepsilon) p N$ is at most $\exp \big( {-\frac{\varepsilon^2}{40} p N} \big)$.
:::

::: proof
*One fingerprint.* Let $S$ be one of the sets $S(I)$. Suppose that $V_p$ contains a set $I \in \mathcal{I}$ with $S(I) = S$ and $\lvert I \rvert \ge (\alpha + \varepsilon) p N$. Then $S \subseteq V_p$. Let $X$ be the number of elements of $V_p$ in $f(S) \setminus S$. Since $\lambda \le \frac{\varepsilon}{4}$, we also have
$$ X \ge \lvert I \rvert - \lvert S \rvert \ge a , \qquad a = \Big( \alpha + \frac{3 \varepsilon}{4} \Big) p N . $$
The events $S \subseteq V_p$ and $X \ge a$ are independent, because they belong to disjoint sets of elements. The first one has the probability $p^{\lvert S \rvert}$.

*The second event.* The variable $X$ is a sum of $M \le \big( \alpha + \frac{\varepsilon}{4} \big) N$ independent variables with values 0 and 1 and with the mean $p$. For $0 \le t \le 1$ we have
$$ \mathbb{E}\, e^{tX} = \big( 1 + p (e^t - 1) \big)^M \le \exp \big( p M (e^t - 1) \big) \le \exp \big( p M (t + t^2) \big) . $$
By Chernoff's bound (@thm:chernoff-bound) $\mathbb{P}(X \ge a) \le e^{-ta}\, \mathbb{E}\, e^{tX}$. We take $t = \frac{\varepsilon}{5}$. The exponent, divided by $pN$, is at most
$$ - t \Big( \alpha + \frac{3\varepsilon}{4} \Big) + (t + t^2) \Big( \alpha + \frac{\varepsilon}{4} \Big) \le - \frac{t \varepsilon}{2} + \frac54 t^2 = - \frac{\varepsilon^2}{10} + \frac{\varepsilon^2}{20} = - \frac{\varepsilon^2}{20} . $$

*The sum.* Let $q = \lambda p N$. The probability in the lemma is at most the sum of these probabilities over all sets $S$ with at most $q$ elements, so it is at most
$$ e^{-\varepsilon^2 p N / 20} \sum_{s \le q} \binom Ns p^s . $$
Here $\binom Ns p^s \le \frac{(pN)^s}{s!} = \lambda^{-s} \frac{q^s}{s!} \le \lambda^{-q}\, \frac{q^s}{s!}$ for $s \le q$. So the sum is at most $\lambda^{-q} e^q = \exp \big( \lambda (1 + \log \frac1\lambda)\, p N \big)$. Finally,
$$ \lambda \Big( 1 + \log \frac1\lambda \Big) = \frac{\varepsilon^2}{400} \Big( \varepsilon (1 + \log 400) + 3 \varepsilon \log \frac1\varepsilon \Big) \le \frac{\varepsilon^2}{400} \Big( 7 + \frac3e \Big) \le \frac{\varepsilon^2}{40} , $$
because $\log 400 < 6$ and $\varepsilon \log \frac1\varepsilon \le \frac1e$. So the probability is at most $\exp \big( {-\frac{\varepsilon^2}{20} pN + \frac{\varepsilon^2}{40} pN} \big)$.
:::

::: proof {of=thm:hcon-random-turan}
We may suppose that $\varepsilon \le 1$. Let $m = m_2(H)$ and $N = \binom n2$. We use @cor:hcon-few-edges with $\frac{\varepsilon}{4}$ in place of $\varepsilon$. It gives constants $K$ and $n_0$ such that for $n \ge n_0$ each $H$-free graph $G$ on $[n]$ has a subgraph $S$ with
$$ S \subseteq G \subseteq f(S) , \qquad e(S) \le K n^{2 - 1/m} , \qquad e(f(S)) \le \Big( \pi(H) + \frac{\varepsilon}{4} \Big) N . $$
Let $C = 1600 K / \varepsilon^3$, and let $p \ge C n^{-1/m}$. For $n \ge 2$ we have $n^2 \le 4N$. So
$$ e(S) \le K n^{2 - 1/m} \le \frac{K}{C}\, p n^2 \le \frac{4K}{C}\, p N = \frac{\varepsilon^3}{400}\, p N . $$
Now we use @lem:hcon-union. The set $V$ is the set of all pairs in $[n]$, the family $\mathcal{I}$ consists of the edge sets of the $H$-free graphs on $[n]$, and $\alpha = \pi(H)$. The random set $V_p$ is the set of edges of $G(n, p)$. So with probability at least $1 - \exp \big( {-\frac{\varepsilon^2}{40} p N} \big)$ each $H$-free subgraph of $G(n, p)$ has fewer than $(\pi(H) + \varepsilon) p N$ edges. By $p N \ge \frac{C}{4} n^{2 - 1/m} \ge \frac C4 n$ this probability tends to 1.
:::

The number $\pi(H)$ in the theorem is the right one. If $\pi(H) > 0$ and $p n^2 \to \infty$, take an $H$-free graph $W$ on $[n]$ with $\operatorname{ex}(n, H) \ge \pi(H) \binom n2$ edges. The number of edges of $G(n, p)$ in $W$ has the mean $p\, e(W)$, and its variance is at most this mean. So by @thm:chebyshev-inequality it is at least $(1 - \varepsilon) p\, e(W)$ with probability tending to 1. Hence the largest $H$-free subgraph of $G(n, p)$ typically has $(\pi(H) + o(1))\, p \binom n2$ edges if $p$ is much larger than $n^{-1/m_2(H)}$.

## The power of $n$ is the best one

::: proposition prop:hcon-sharp (Below the density $n^{-1/m_2(H)}$)
Let $H$ be a graph that has a vertex of degree at least 2, and let $0 < \varepsilon \le 1$. Let $c = \varepsilon^2/16$, and let $p = p(n)$ with $p \le c\, n^{-1/m_2(H)}$ for all large $n$ and $p n^2 \to \infty$. Then for all large $n$, with probability at least $1 - \varepsilon$, the random graph $G(n, p)$ has an $H$-free subgraph with at least $(1 - \varepsilon)\, p \binom n2$ edges.
:::

::: proof
Let $m = m_2(H)$, and let $F$ be a subgraph of $H$ with $v \ge 3$ vertices and $e = 1 + m(v - 2)$ edges. Then $e - 1 = m (v-2) \ge 1$. Let $X$ be the number of copies of $F$ in $G(n, p)$. The complete graph on $[n]$ has at most $n^v$ copies of $F$. So
$$ \mathbb{E} X \le n^v p^e = n^2 p \cdot \big( n p^m \big)^{v-2} \le n^2 p \cdot c^{m(v-2)} \le c\, n^2 p , $$
since $n p^m \le c^m$ and $c \le 1$. Let $N = \binom n2 \ge \frac14 n^2$ for $n \ge 2$. By Markov's inequality (@thm:markov-inequality)
$$ \mathbb{P} \Big( X \ge \frac{\varepsilon}{2} p N \Big) \le \frac{2 c\, n^2 p}{\varepsilon p N} \le \frac{8c}{\varepsilon} = \frac{\varepsilon}{2} . $$
The number of edges of $G(n, p)$ has the mean $pN$ and a variance of at most $pN$. By @thm:chebyshev-inequality it is smaller than $\big( 1 - \frac{\varepsilon}{2} \big) pN$ with a probability of at most $\frac{4}{\varepsilon^2 p N}$. This tends to 0, so it is at most $\frac{\varepsilon}{2}$ for large $n$.

If neither event occurs, we delete one edge from each copy of $F$ in $G(n, p)$. At least $(1 - \varepsilon) pN$ edges remain. The remaining graph has no copy of $F$. Since $F$ is a subgraph of $H$, it is $H$-free.
:::

So @thm:hcon-random-turan is false for $p = c\, n^{-1/m_2(H)}$ if $c$ is small. Indeed $\pi(H) < 1$, so we can choose $\varepsilon$ with $1 - \varepsilon > \pi(H) + \varepsilon$. If $p\, n^{1/m_2(H)} \to 0$ and $p n^2 \to \infty$, the proposition holds for each $\varepsilon$. Then the largest $H$-free subgraph of $G(n, p)$ typically has $(1 - o(1))\, p \binom n2$ edges.

::: pitfall pit:hcon-threshold (Two different densities)
The power $n^{-1/m_2(H)}$ is not the threshold for a copy of $H$ in $G(n, p)$. That threshold depends on the largest quotient $e(F)/v(F)$ (@thm:gnp-subgraph-threshold). For the triangle it is $n^{-1}$. Between $n^{-1}$ and $n^{-1/2}$ the random graph typically has many triangles, but few compared with its edges.
:::

::: check chk:hcon-random-turan
1. For which powers $n^{-a}$ does @thm:hcon-random-turan hold for $H = K_4$, if $p = n^{-a}$ and $n$ is large?
2. Where does the proof of @lem:hcon-union use that $S(I)$ is a subset of $I$?
3. The graph $H$ is a triangle with a pendant edge. Which subgraph $F$ is used in @prop:hcon-sharp?
:::
