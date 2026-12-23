---
title: Parts of size log n
---

In @thm:esst-erdos-stone the size $t$ of the parts is fixed. If the number of edges is fixed at $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$, how fast can $t$ grow with $n$? For $r = 1$ the bound of Kővári, Sós and Turán already gives an answer. A graph with density $p$ contains $K_{t,t}$ when $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t}$ is below $p \, n^2/2$ by a small margin, and this holds for $t$ up to about $\log n / \log(1/p)$. We show that the order $\log n$ is right for every $r$.

The proof from @sec:esst-blowup does not give this. It uses hypergraphs, and there the parts have size only $(\log n)^{1/r}$, as the exponent in @thm:esst-erdos-partite shows. For graphs we can do better, because a vertex that is adjacent to all vertices of a set forms cliques with each clique inside the set. The next lemma uses this, with an idea of Nikiforov [@nikiforov2008]: the complete multipartite graph is built round disjoint cliques that we keep.

We need one word. Let $\mathcal{M}$ be a set of cliques with $s$ vertices in a graph $G$. A *covered* $K_s(t)$ is a copy of $K_s(t)$ in $G$ whose vertices can be split into $t$ disjoint members of $\mathcal{M}$, each with exactly one vertex in each class of the copy. For $s = 1$ a clique is one vertex, and a copy of $K_1(t)$ is a set of $t$ vertices.

::: lemma lem:esst-covered (Many cliques give large parts)
Let $s \ge 1$ and $0 < \alpha \le 1$. There are $c > 0$ and $n_0$, which depend on $s$ and $\alpha$, such that the following holds for each graph $G$ on $n \ge n_0$ vertices. If $\mathcal{M}$ is a set of at least $\alpha n^s$ cliques with $s$ vertices in $G$, then $G$ has a covered $K_s(t)$ with $t \ge c \log n$.
:::

::: proof
We use induction on $s$. For $s = 1$ the set $\mathcal{M}$ holds at least $\alpha n$ vertices, and $\alpha n \ge \log n$ for large $n$. So $c = 1$ works.

Let $s \ge 2$, and let the lemma hold for $s - 1$ and $\alpha/2$ with the constant $c'$. A smaller constant works too, so we may assume $c' \le \frac{1}{3}$.

*Cliques with many extensions.* For a clique $R$ with $s - 1$ vertices let $d(R)$ be the number of vertices $v$ with $R \cup \{v\} \in \mathcal{M}$. Then $\sum_R d(R) = s \lvert \mathcal{M} \rvert \ge \alpha n^s$. Let $\mathcal{N}$ be the set of the cliques $R$ with $d(R) \ge \frac{\alpha}{2} n$. The others add up to at most $n^{s-1} \cdot \frac{\alpha}{2} n$, and $d(R) \le n$ for each $R$. So $\lvert \mathcal{N} \rvert \, n \ge \frac{\alpha}{2} n^s$, that is, $\lvert \mathcal{N} \rvert \ge \frac{\alpha}{2} n^{s-1}$.

*Induction.* Let $m = \lceil c' \log n \rceil$. For large $n$ the induction hypothesis gives a covered $K_{s-1}(t')$ for $\mathcal{N}$ with $t' \ge c' \log n$, so with $t' \ge m$. Keep $m$ of its disjoint cliques, $R_1, \dots, R_m$, and drop the other vertices. We get a covered $K_{s-1}(m)$.

*Common extensions.* Join an index $i \in \{1, \dots, m\}$ to a vertex $v$ of $G$ if $R_i \cup \{v\} \in \mathcal{M}$. There are at least $\frac{\alpha}{2} n m$ such pairs. Let $L$ be the set of the vertices $v$ that are joined to at least $\frac{\alpha}{4} m$ indices. The other vertices are in at most $\frac{\alpha}{4} n m$ pairs, so $\lvert L \rvert \, m \ge \frac{\alpha}{4} n m$ and $\lvert L \rvert \ge \frac{\alpha}{4} n$. Let $a = \lceil \frac{\alpha}{4} m \rceil$. For each $v \in L$ choose a set $I_v$ of $a$ indices joined to $v$. There are at most $2^m \le 2 \cdot 2^{c' \log n} \le 2 n^{1/3}$ sets of indices. So some set $I$ is $I_v$ for all $v$ in a set $W$ with
$$ \lvert W \rvert \ge \frac{\alpha n / 4}{2 n^{1/3}} = \frac{\alpha}{8} n^{2/3} \ge n^{1/2} \ge a $$ {#eq:esst-last-part}
for large $n$.

*The new class.* Choose different vertices $u_i \in W$ for $i \in I$. Each $u_i$ is adjacent to all vertices of $R_j$ for every $j \in I$, since $R_j \cup \{u_i\}$ is a clique in $\mathcal{M}$. For the same reason $u_i$ is not in any $R_j$ with $j \in I$. So the vertices of the $R_j$ with $j \in I$, in their $s - 1$ classes, and the new class $\{u_i : i \in I\}$ form a copy of $K_s(a)$. It is split into the disjoint cliques $R_i \cup \{u_i\} \in \mathcal{M}$, $i \in I$. So it is covered, and $a \ge \frac{\alpha}{4} c' \log n$. The lemma holds for $s$ with $c = \alpha c'/4$.
:::

::: theorem thm:esst-log (Bollobás and Erdős)
Let $r \ge 1$ and $\varepsilon > 0$. There are $c > 0$ and $n_0$, which depend on $r$ and $\varepsilon$, such that every graph on $n \ge n_0$ vertices with at least $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ edges contains $K_{r+1}(t)$ for some $t \ge c \log n$.
:::

::: proof
We have $\pi(K_{r+1}) = 1 - \frac{1}{r}$ by @thm:tur-turan and @prop:tur-edge-count, and $\frac{n^2}{2} \ge \binom{n}{2}$. By @thm:esst-supersaturation the graph has at least $\delta n^{r+1}$ copies of $K_{r+1}$ for large $n$, where $\delta > 0$ depends on $r$ and $\varepsilon$, and $\delta \le 1$. Apply @lem:esst-covered with $s = r + 1$, $\alpha = \delta$ and the set $\mathcal{M}$ of all cliques with $r + 1$ vertices.
:::

A copy of $K_{r+1}(t)$ contains $K_{r+1}(t')$ for each $t' \le t$. So the theorem contains @thm:esst-erdos-stone, and its proof does not use @sec:esst-partite or @sec:esst-blowup.

::: proposition prop:esst-log-sharp (The order is best)
Let $r \ge 1$ and $0 < \varepsilon < \frac{1}{r}$. There are $C$ and $n_0$, which depend on $r$ and $\varepsilon$, such that for each $n \ge n_0$ some graph on $n$ vertices has at least $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ edges and contains no $K_{r+1}(t)$ with $t \ge C \log n$.
:::

::: proof
Let $q = 1 - \frac{1}{r} + \varepsilon < 1$ and $p = \frac{1 + q}{2}$, so $q < p < 1$. We take the random graph $G(n, p)$ and show that it has both properties with probability tending to 1. Since $r \ge 1$, a graph that contains $K_{r+1}(t)$ contains $K_{t,t}$. So it is enough to exclude $K_{t,t}$.

*No large $K_{t,t}$.* Let $t = \lceil 3 \log n / \log(1/p) \rceil$. A copy of $K_{t,t}$ is given by two disjoint sets of $t$ vertices, so there are at most $n^{2t}$ possible copies. Each has $t^2$ edges. The expected number of copies is at most
$$ n^{2t} p^{t^2} = \exp\left( 2t \log n - t^2 \log \frac{1}{p} \right) \le \exp\left( - \frac{t^2}{3} \log \frac{1}{p} \right) , $$
since $\log n \le \frac{t}{3} \log \frac{1}{p}$. This tends to 0, and by Markov's inequality (@thm:markov-inequality) so does the probability of a copy. A graph without $K_{t,t}$ has no $K_{t',t'}$ with $t' \ge t$.

*Enough edges.* The number of edges has mean $p \binom{n}{2}$ and variance $p(1-p) \binom{n}{2} \le n^2$. The mean is $\frac{pn^2}{2} - \frac{pn}{2}$, which is above $\frac{qn^2}{2}$ by at least $\frac{(p - q) n^2}{4}$ for large $n$. By Chebyshev's inequality (@thm:chebyshev-inequality) the number is below $\frac{qn^2}{2}$ with probability at most $16/((p-q)^2 n^2)$, which tends to 0.

So for large $n$ some graph has both properties. Take $C = 4/\log(1/p)$, which is at least $t/\log n$ for large $n$.
:::

For $r = 1$ and density $\frac{1}{2}$ we can compute both sides. @fig:esst-logarithm shows the largest $t$ that @thm:tur-kst gives for all graphs. It also shows a $t$ that some graph avoids, from the mean number of copies in $G(n, \frac{1}{2})$.

::: figure fig:esst-logarithm {fig=d7-esst-logarithm width=1}
The size $t$ of the parts against $\log_2 n$, for $n = 2^4, 2^6, \dots, 2^{40}$ and graphs with at least $\frac{1}{2} \binom{n}{2}$ edges. Lower points: the largest $t$ such that the bound of @thm:tur-kst gives a $K_{t,t}$ in each of these graphs. Upper points: the smallest $t$ such that $G(n, \frac{1}{2})$ has fewer than $\frac{1}{2}$ copies of $K_{t,t}$ on average, so that one of these graphs has none.
:::

How does $c$ depend on $\varepsilon$ and $r$? The proof above gives a small number. Bollobás and Erdős showed the order $\log n$ [@bollobaserdos1973], and Chvátal and Szemerédi showed that $c$ can be a constant divided by $\log(1/\varepsilon)$ for small $\varepsilon$, with a constant that does not depend on $r$ [@chvatalszemeredi1981]. We state this and do not use it.

::: pitfall pit:esst-log-hypergraph (Not for hypergraphs)
@lem:esst-covered is false if $\mathcal{M}$ is replaced by the edges of a dense $s$-uniform hypergraph with $s \ge 3$. Then the largest $K^{(s)}(t)$ can have $t$ of order $(\log n)^{1/(s-1)}$ only, by the count of @prop:esst-log-sharp in a random $s$-uniform hypergraph. The proof breaks in the last step: a new vertex that forms edges with each $R_i$ does not form edges with the mixed sets that take vertices from different $R_i$.
:::

::: check chk:esst-logarithm
1. Where does the proof of @lem:esst-covered use that $\mathcal{M}$ consists of cliques?
2. The proof chooses $c' \le \frac{1}{3}$. What goes wrong with $c' = 2$?
3. Why does @prop:esst-log-sharp need $\varepsilon < \frac{1}{r}$?
:::
