---
title: Dense graphs have highly connected subgraphs
---

Two disjoint copies of $K_{100}$ have $\delta = 99$ and $\kappa = 0$, but each copy is 99-connected. Mader proved that many edges always force a highly connected subgraph [@mader1972].

The [average degree]{.idx} of a graph with $n$ vertices and $m$ edges is $2m/n$, by the handshake lemma (@thm:handshake). For a subgraph $H$ we write $n_H$ and $m_H$ for its numbers of vertices and edges.

::: theorem thm:kcon-mader (Mader's theorem) {lean="none: needs the vertex connectivity of subgraphs; the extremal proof is long"}
Let $k \ge 1$. Every graph $G$ with average degree at least $4k$ has a $(k + 1)$-connected subgraph $H$ with $m_H/n_H > m/n - k$.
:::

The proof below is the one in [@diestel2017, Section 1.4]. It chooses a smallest subgraph that is dense in a suitable sense. A separating set of at most $k$ vertices would split it into two parts, and one of them would be dense in the same sense.

::: proof
Let $\gamma = m/n \ge 2k$. Call a subgraph $H$ of $G$ [rich]{.idx} when
$$ n_H \ge 2k \quad \text{and} \quad m_H > \gamma\,(n_H - k) . $$ {#eq:kcon-rich}
The graph $G$ is rich: it has a vertex of degree at least $4k$, so $n \ge 4k + 1$, and $m = \gamma n > \gamma(n - k)$. Choose a rich subgraph $H$ with as few vertices as possible.

No rich subgraph has exactly $2k$ vertices, since then it would have more than $\gamma k \ge 2k^2$ edges, while $K_{2k}$ has $k(2k - 1) < 2k^2$ edges. So $n_H \ge 2k + 1$. If a vertex $v$ of $H$ had degree at most $\gamma$ in $H$, then $H - v$ would have $n_H - 1 \ge 2k$ vertices and
$$ m_{H - v} \ge m_H - \gamma > \gamma(n_H - k) - \gamma = \gamma\bigl((n_H - 1) - k\bigr) $$
edges, so $H - v$ would be rich with fewer vertices. Hence every vertex of $H$ has degree greater than $\gamma$ in $H$, and $n_H > \gamma$.

Suppose $H$ is not $(k + 1)$-connected. Since $n_H \ge 2k + 1 > k + 1$, there is a set $S$ of at most $k$ vertices such that $H - S$ is disconnected. Let $V_1$ be the vertex set of one component of $H - S$ and $V_2$ the rest of $H - S$. Let $H_1$ be the subgraph of $H$ induced by $V_1 \cup S$, and $H_2$ the subgraph induced by $V_2 \cup S$. Every edge of $H$ lies in $H_1$ or in $H_2$, as no edge joins $V_1$ to $V_2$. A vertex $v \in V_1$ has all its neighbours in $H_1$, so $n_{H_1} \ge \deg_H(v) + 1 > \gamma \ge 2k$, and in the same way $n_{H_2} \ge 2k$. So $H_1$ and $H_2$ satisfy the first condition of @eq:kcon-rich, and they have fewer vertices than $H$. By the choice of $H$, they are not rich: $m_{H_i} \le \gamma(n_{H_i} - k)$. Then
$$ m_H \le m_{H_1} + m_{H_2} \le \gamma\,(n_{H_1} + n_{H_2} - 2k) \le \gamma\,(n_H - k) , $$
since $n_{H_1} + n_{H_2} = n_H + \lvert S \rvert \le n_H + k$. This contradicts the richness of $H$. So $H$ is $(k + 1)$-connected.

Finally, $m_H > \gamma(n_H - k)$ gives $m_H/n_H > \gamma - \gamma k/n_H > \gamma - k$, since $n_H > \gamma$.
:::

The constant 4 is not the best one, but the bound must grow linearly in $k$. The graph $K_{k, N}$ has average degree close to $2k$, and it has no $(k + 1)$-connected subgraph, since a vertex of its large side has degree $k$. @exr:kcon-edge-mader proves the analogue for edge connectivity.

::: check chk:kcon-mader
1. Which subgraph does the proof find in $K_9$ for $k = 2$, and is it 3-connected?
2. Where does the proof use the condition $n_H \ge 2k$ of @eq:kcon-rich? What goes wrong for $K_1$ without it?
:::
