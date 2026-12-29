---
title: Commute times
---

We now prove what @sec:rwg-opening found on $C_4$. In this section the graph $G$ is simple, as in @sec:rwg-walks, and each edge has the resistance $1$. So $L = D - A$, and $(L\varphi)(x) = d(x)\varphi(x) - \sum_{y \sim x}\varphi(y)$.

::: theorem thm:rwg-commute-time (Commute time and resistance) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
For all vertices $u$ and $v$ of $G$,
$$ C(u, v) = H(u, v) + H(v, u) = 2m\,R(u, v) . $$ {#eq:rwg-commute}
:::

This identity is due to Chandra, Raghavan, Ruzzo, Smolensky and Tiwari [@chandraetal1996]. The proof puts a current $d(x)$ into each vertex $x$ and takes $2m$ out at $v$. Then the hitting times are voltages.

::: proof
For $u = v$ both sides are $0$. Let $u \ne v$. By @eq:rwg-first-step, for $x \ne v$,
$$ h(x) = 1 + \frac{1}{d(x)}\sum_{y \sim x} h(y) , \quad \text{so} \quad (Lh)(x) = d(x)h(x) - \sum_{y \sim x} h(y) = d(x) . $$
For every function $f$ we have $\sum_x (Lf)(x) = 0$, as in the proof of @lem:rwg-current. Hence $(Lh)(v) = -\sum_{x \ne v} d(x) = d(v) - 2m$. So $Lh = d - 2m\,\mathbf{1}_v$, where $d$ is the vector of the degrees. In the same way $g(x) = H(x, u)$ satisfies $Lg = d - 2m\,\mathbf{1}_u$. Subtract the two equations. The vector $d$ cancels, and $L(h - g) = 2m(\mathbf{1}_u - \mathbf{1}_v)$. Let $\varphi = (h - g)/2m$. Then $L\varphi = \mathbf{1}_u - \mathbf{1}_v$, so by @eq:rwg-node-law the flow $i(x, y) = \varphi(x) - \varphi(y)$ is a unit current flow from $u$ to $v$ with the voltage $\varphi$. By @def:rwg-effective-resistance,
$$ R(u, v) = \varphi(u) - \varphi(v) = \frac{\bigl(H(u, v) - 0\bigr) - \bigl(0 - H(v, u)\bigr)}{2m} = \frac{C(u, v)}{2m} , $$
since $h(u) = H(u, v)$, $g(u) = 0$, $h(v) = 0$ and $g(v) = H(v, u)$.
:::

On $C_4$, $C(0, 2) = 2 \cdot 4 \cdot 1 = 8$, and with the chord $C(0, 2) = 2 \cdot 5 \cdot \frac{1}{2} = 5$, as in @ex:rwg-c4. The tests check @eq:rwg-commute on all connected graphs with at most $7$ vertices.

The resistance also counts the visits of a walk. The Green function $G_v(u, u)$ is the mean number of visits to $u$ before the time $\tau_v$, where the visit at the time $0$ counts.

::: proposition prop:rwg-green (The Green function) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $u \ne v$, and let $p = \mathbb{P}_u(\tau_v < \tau_u^+)$ be the probability that the walk from $u$ reaches $v$ before it returns to $u$. Then $p = 1/(d(u)R(u, v))$ and $G_v(u, u) = 1/p = d(u)R(u, v)$.
:::

::: proof
Let $\psi(x) = \mathbb{P}_x(\tau_u < \tau_v)$. Then $\psi(u) = 1$ and $\psi(v) = 0$. For $x \ne u, v$, a first step gives $\psi(x) = \frac{1}{d(x)}\sum_{y \sim x}\psi(y)$. So the flow $\theta(x, y) = \psi(x) - \psi(y)$ has divergence $0$ at each $x \ne u, v$ by @eq:rwg-node-law. A first step from $u$ gives $\mathbb{P}_u(\tau_u^+ < \tau_v) = \frac{1}{d(u)}\sum_{y \sim u}\psi(y)$, since $\psi(v) = 0$. So
$$ \operatorname{div}\theta(u) = \sum_{y \sim u}\bigl(1 - \psi(y)\bigr) = d(u)\bigl(1 - \mathbb{P}_u(\tau_u^+ < \tau_v)\bigr) = d(u)\,p . $$
The sum of all divergences is $0$, so $\operatorname{div}\theta(v) = -d(u)p$. Here $p > 0$, since the walk can go from $u$ to $v$ along a shortest path, which does not return to $u$. So $\theta/(d(u)p)$ is the unit current flow, with the voltage $\psi/(d(u)p)$. Its drop is $R(u, v) = (\psi(u) - \psi(v))/(d(u)p) = 1/(d(u)p)$.

At each visit to $u$ before $\tau_v$, the walk starts afresh by the strong Markov property (@thm:mkv-strong-markov). It reaches $v$ before the next visit with probability $p$. So the number of visits has a geometric law, $\mathbb{P}(N \ge j) = (1 - p)^{j-1}$ for $j \ge 1$, and $G_v(u, u) = \mathbb{E}_u N = 1/p$.
:::

The tests check it on the same graphs. @sec:rwg-wilson uses the proposition to find the probability that an edge lies in a random spanning tree.

## The method of Matthews

The commute time controls the cover time from both sides. Let $R_{\max} = \max_{x, y} R(x, y)$ and $h_{\max} = \max_{x \ne y} H(x, y)$. The upper bound uses a random order of the vertices; it is the **Matthews bound** [@matthews1988].

::: theorem thm:rwg-matthews (The bounds of Matthews) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $G$ have $n \ge 2$ vertices, and let $u$ be a vertex.

1. $t_{\mathrm{cov}}(u) \le h_{\max} H_{n-1}$, where $H_{n-1} = 1 + \frac{1}{2} + \dots + \frac{1}{n-1}$.
2. $m R_{\max} \le t_{\mathrm{cov}}(G) \le 2m R_{\max} H_{n-1}$.
:::

::: proof
Part 1. Let $\sigma = (s_1, \dots, s_{n-1})$ be a uniform random order of the vertices other than $u$, independent of the walk. Let $T_0 = 0$, and let $T_k$ be the first time at which $s_1, \dots, s_k$ have all been visited. Then $T_{n-1} = \tau_{\mathrm{cov}}$. Let $B_k$ be the event that $s_k$ has not been visited by the time $T_{k-1}$.

Fix an order $s$, and condition on $\sigma = s$. Then each $T_k$ is a stopping time of the walk, and $B_k$ is determined by the walk up to $T_{k-1}$. Off $B_k$ we have $T_k = T_{k-1}$. On $B_k$ the time $T_k$ is the first visit to $s_k$ after $T_{k-1}$. By the strong Markov property at $T_{k-1}$,
$$ \mathbb{E}_u\bigl[T_k - T_{k-1} \bigm| \sigma = s\bigr] = \mathbb{E}_u\bigl[\mathbf{1}_{B_k} H(X_{T_{k-1}}, s_k) \bigm| \sigma = s\bigr] \le h_{\max}\,\mathbb{P}\bigl(B_k \bigm| \sigma = s\bigr) . $$
Average over $s$: $\mathbb{E}_u[T_k - T_{k-1}] \le h_{\max}\mathbb{P}(B_k)$. Now fix the path of the walk, which visits every vertex with probability $1$. The event $B_k$ says that $s_k$ is the last of $s_1, \dots, s_k$ to be visited for the first time. The order $\sigma$ is uniform and independent of the walk, so each of $s_1, \dots, s_k$ is this last one with the same chance. So $\mathbb{P}(B_k) = 1/k$. Summing over $k$,
$$ t_{\mathrm{cov}}(u) = \sum_{k=1}^{n-1}\mathbb{E}_u[T_k - T_{k-1}] \le h_{\max}\sum_{k=1}^{n-1}\frac{1}{k} = h_{\max}H_{n-1} . $$

Part 2. For all $x \ne y$, the cover time from $x$ is at least $H(x, y)$, and the cover time from $y$ is at least $H(y, x)$. So by @thm:rwg-commute-time, $t_{\mathrm{cov}}(G) \ge \max(H(x, y), H(y, x)) \ge \frac{1}{2}C(x, y) = mR(x, y)$. Take the largest $R(x, y)$. For the upper bound, $h_{\max} \le \max_{x \ne y} C(x, y) = 2mR_{\max}$, and part 1 applies.
:::

On $K_n$ we have $h_{\max} = n - 1$, so part 1 gives the exact value $(n - 1)H_{n-1}$ of @ex:rwg-complete. The tests check both parts on all connected graphs with at most $6$ vertices.

## The lollipop graph

How large can a hitting time be on a graph with $n$ vertices? @prop:rwg-cover-upper gives $H(u, v) \le 2m(n - 1) < n^3$. The worst graphs look like a lollipop. For integers $k \ge 2$ and $l \ge 1$, the **lollipop graph** $L(k, l)$ has a clique on the vertices $0, \dots, k - 1$ and a path $k - 1, k, \dots, k + l - 1$. So it has $n = k + l$ vertices and $\binom{k}{2} + l$ edges. The clique meets the path at the vertex $k - 1$, and $z = k + l - 1$ is the far end of the path.

We use a cut edge $ab$, an edge whose removal splits $G$ into two parts. Let $A$ be the part that contains $a$, with $m_A$ edges. Then
$$ H(a, b) = 2m_A + 1 . $$ {#eq:rwg-cut-edge}
To see this, add the edge $ab$ to the part $A$; this gives a graph $G_A$ in which $b$ is a leaf. Before it reaches $b$, the walk on $G$ from $a$ stays in $A$, and it moves there as the walk on $G_A$. In $G_A$ the mean return time to $b$ is $2(m_A + 1)$ by @prop:rwg-stationary, and it is one step to $a$ plus $H(a, b)$.

::: example ex:rwg-lollipop (The lollipop with $9$ vertices)
Take $L(6, 3)$ of @fig:rwg-lollipop, with the clique $0, \dots, 5$ and the path $5, 6, 7, 8$. Start at the vertex $0$ of the clique, and aim at the far end $z = 8$. The walk first reaches the junction $5$; inside $K_6$ this takes $5$ steps on average, since each step hits $5$ with probability $\frac{1}{5}$. Then it crosses the cut edges $56$, $67$ and $78$. By @eq:rwg-cut-edge with $m_A = 15$, $16$ and $17$, these take $31$, $33$ and $35$ steps. So $H(0, 8) = 5 + 31 + 33 + 35 = 104$. The way back is fast: $H(8, 0) = 16$. As a check, $m = 18$ and $R(0, 8) = 3 + \frac{1}{3}$, by series and @ex:rwg-complete-resistance, so $C(0, 8) = 2 \cdot 18 \cdot \frac{10}{3} = 120 = 104 + 16$.
:::

::: figure fig:rwg-lollipop {fig=d15-rwg-lollipop width=0.75}
The lollipop graph $L(6, 3)$: the clique $K_6$ on the vertices $0, \dots, 5$ and the path $5, 6, 7, 8$. The walker starts at the vertex $0$ of the clique. Each edge of the path carries the mean time to cross it from left to right, $31$, $33$ and $35$, and the mean time from $0$ to $8$ is $104$.
:::

In general, the same count gives, for a start in the clique other than $k - 1$,
$$ H(0, z) = (k - 1) + \sum_{j=0}^{l-1}\bigl(k(k - 1) + 2j + 1\bigr) = (k - 1) + l\,k(k - 1) + l^2 . $$ {#eq:rwg-lollipop}
From the junction $k - 1$ the first term $k - 1$ is missing. For $n = 9$, $15$ and $30$, the best lollipops are $L(6, 3)$, $L(10, 5)$ and $L(20, 10)$, with the hitting times $104$, $484$ and $3919$. With $k$ near $2n/3$ the main term $lk^2$ is near $\frac{n}{3} \cdot \frac{4n^2}{9} = \frac{4n^3}{27}$, which is $108$, $500$ and $4000$ for these $n$.

Brightwell and Winkler proved that the largest hitting time among all connected graphs with $n$ vertices is reached by a lollipop whose clique has $\lfloor (2n + 1)/3 \rfloor$ vertices [@brightwellwinkler1990]. Our programs check this for $n \le 8$ over all connected graphs, and over all lollipops for $n \le 30$ (@exr:rwg-max-hitting).

::: check chk:rwg-commute

1. Use @thm:rwg-commute-time and @ex:rwg-network to find the commute time between $0$ and $4$ in that network.
2. Use @eq:rwg-lollipop to find the hitting time from $0$ to the far end in $L(4, 3)$ and in $L(5, 2)$.
:::
