---
title: Walks on graphs
---

In this chapter a graph $G = (V, E)$ is finite, simple and connected, with $n \ge 2$ vertices and $m \ge 1$ edges, unless we say otherwise. The degree $d(v)$ is the number of neighbours of $v$, so $d(v) \ge 1$ and $\sum_v d(v) = 2m$. We write $x \sim y$ when $xy$ is an edge.

The [[simple-random-walk|simple random walk]] on $G$ is the Markov chain $(X_t)_{t \ge 0}$ on $V$ with the transition matrix
$$ P(x, y) = \frac{1}{d(x)} \quad \text{if } x \sim y , \qquad P(x, y) = 0 \quad \text{otherwise} . $$ {#eq:rwg-walk}
We write $\mathbb{P}_x$ and $\mathbb{E}_x$ for the walk that starts at $x$. Since $G$ is connected, the chain is irreducible.

::: definition def:rwg-hitting (Hitting and commute times) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
For a vertex $v$, the hitting time is $\tau_v = \min\{t \ge 0 : X_t = v\}$, and the return time is $\tau_v^+ = \min\{t \ge 1 : X_t = v\}$. The mean hitting time is $H(u, v) = \mathbb{E}_u \tau_v$, and the **commute time** is $C(u, v) = H(u, v) + H(v, u)$.
:::

These are the [[hitting-time|hitting times]] of @def:cmc-hitting-time, for the set $\{v\}$. So $H(v, v) = 0$, while $\mathbb{E}_v \tau_v^+ \ge 1$. All these means are finite, since the time to reach a state has a geometric tail (@lem:markov-geometric-tail). The commute time is symmetric, $C(u, v) = C(v, u)$, but $H(u, v)$ and $H(v, u)$ may differ.

By first step analysis (@thm:first-step-analysis), the function $h(x) = H(x, v)$ satisfies
$$ h(v) = 0 , \qquad h(x) = 1 + \frac{1}{d(x)} \sum_{y \sim x} h(y) \quad (x \ne v) . $$ {#eq:rwg-first-step}
On a finite connected graph, @eq:rwg-first-step has only one real solution. This follows from the next lemma, which we also use for voltages in @sec:rwg-electrical.

::: lemma lem:rwg-maximum (Maximum principle) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $G$ be a finite connected graph, perhaps with multiple edges, and let $Q$ be a transition matrix on $V$ with $Q(x, y) > 0$ if $x \sim y$ and $Q(x, y) = 0$ otherwise. Let $D$ be a set of vertices with $D \ne V$, and let $f : V \to \mathbb{R}$ satisfy $f(x) = \sum_y Q(x, y) f(y)$ for each $x \in D$. Then the largest value of $f$ on $V$ is taken at a vertex outside $D$. In particular, if $f = 0$ outside $D$, then $f = 0$ everywhere.
:::

::: proof
Let $M$ be the largest value of $f$, and let $f(x_0) = M$. If $x_0 \notin D$, we are done. Otherwise choose a shortest path $x_0, x_1, \dots, x_k$ in $G$ from $x_0$ to the set $V \setminus D$. It exists because $G$ is connected and $V \setminus D$ is not empty. Then $x_0, \dots, x_{k-1}$ lie in $D$ and $x_k \notin D$. Let $f(x_i) = M$ for some $i < k$. The value $f(x_i)$ is an average of the values $f(y)$, $y \sim x_i$, with positive weights. Each $f(y)$ is at most $M$, so each of them equals $M$. In particular $f(x_{i+1}) = M$. By induction $f(x_k) = M$, and $x_k$ lies outside $D$.

If $f = 0$ outside $D$, the largest value of $f$ is $0$. The function $-f$ satisfies the same hypotheses, so the largest value of $-f$ is also $0$. So $f = 0$.
:::

Let $h$ and $h'$ be two real solutions of @eq:rwg-first-step. Their difference $f = h - h'$ satisfies $f(x) = \frac{1}{d(x)}\sum_{y \sim x} f(y)$ for $x \ne v$, and $f(v) = 0$. With $Q = P$ and $D = V \setminus \{v\}$, the lemma gives $f = 0$. So the numbers $H(x, v)$ are the only solution of a linear system. The programs in `examples/D15/walks/` solve such systems in exact rational arithmetic.

::: proposition prop:rwg-stationary (The stationary law of the walk) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
The simple random walk on $G$ has the unique stationary law $\pi(v) = d(v)/2m$, and the mean return time to each vertex $v$ is $\mathbb{E}_v \tau_v^+ = 2m/d(v)$.
:::

::: proof
The numbers $\pi(v)$ are positive, and they sum to $1$ since $\sum_v d(v) = 2m$. For $x \sim y$ we have $\pi(x)P(x, y) = \frac{d(x)}{2m} \cdot \frac{1}{d(x)} = \frac{1}{2m}$, and this is symmetric in $x$ and $y$. For other pairs both sides of $\pi(x)P(x, y) = \pi(y)P(y, x)$ are $0$. So $\pi$ satisfies [[detailed-balance|detailed balance]], and it is stationary by @prop:detailed-balance-stationary. The chain is finite and irreducible, so its stationary law is unique (@thm:stationary-exists-unique). By @thm:cmc-positive-recurrence, an irreducible chain with a stationary law is positive recurrent, and $\pi(v)$ is the inverse of the mean return time to $v$. This is the formula of Kac. So $\mathbb{E}_v \tau_v^+ = 1/\pi(v) = 2m/d(v)$.
:::

The proof of the next bound looks at the walk on the $2m$ oriented edges.

::: proposition prop:rwg-edge-commute (Commute time across an edge) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
If $uv$ is an edge of $G$, then $C(u, v) = H(u, v) + H(v, u) \le 2m$.
:::

::: proof
Let $\vec E$ be the set of the $2m$ oriented edges. Define a chain on $\vec E$: from $(x, y)$ it moves to $(y, z)$, where $z$ is a uniform neighbour of $y$. So $Q((x, y), (y, z)) = 1/d(y)$ for $z \sim y$. If $(X_t)$ is the walk on $G$, then $(X_{t-1}, X_t)$, $t \ge 1$, is this chain.

Each oriented edge $(y, z)$ has exactly $d(y)$ predecessors $(x, y)$, one for each neighbour $x$ of $y$, and each moves to $(y, z)$ with probability $1/d(y)$. So the columns of $Q$ sum to $1$, and the uniform law on $\vec E$ is stationary. The chain is irreducible. From $(x, y)$ to $(a, b)$, follow a path in $G$ from $y$ to $a$ and then the edge from $a$ to $b$. So by @thm:cmc-positive-recurrence, the mean return time of $Q$ to each oriented edge is $2m$.

Start the edge chain at $(v, u)$. Its next states are $(X_{t-1}, X_t)$ for the walk with $X_0 = u$, since the steps after $(v, u)$ do not depend on $v$. Let $T$ be the first time $t \ge 1$ with $(X_{t-1}, X_t) = (v, u)$. This is the return time of the edge chain, so $\mathbb{E}_u T = 2m$. At the time $T - 1$ the walk is at $v$, so $T - 1 \ge \tau_v$. At the time $T > \tau_v$ the walk is at $u$. So $T \ge \tau_v + \tau_u \circ \theta_{\tau_v}$, where $\tau_u \circ \theta_{\tau_v}$ is the time from $\tau_v$ to the next visit to $u$. By the strong Markov property (@thm:mkv-strong-markov) at the stopping time $\tau_v$, the walk after $\tau_v$ is a walk from $v$. So $2m = \mathbb{E}_u T \ge \mathbb{E}_u \tau_v + \mathbb{E}_v \tau_u = H(u, v) + H(v, u)$.
:::

::: check chk:rwg-walks

1. For the star with the centre $0$ and $5$ leaves, find $\pi(0)$ and the mean return time to a leaf.
2. Use @prop:rwg-edge-commute to bound $H(0, 1)$ on $C_4$. What is the exact value?
:::
