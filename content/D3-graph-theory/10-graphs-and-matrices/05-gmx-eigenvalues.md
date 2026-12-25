---
title: The largest eigenvalue and interlacing
---

The largest eigenvalue $\lambda_1$ measures how dense a graph is. This section bounds $\lambda_1$, reads bipartiteness and the diameter off the spectrum, and compares the spectrum of a graph with those of its induced subgraphs.

Throughout, $\mathbf{q}_1, \dots, \mathbf{q}_n$ is an orthonormal basis of eigenvectors of $A$, with $A\mathbf{q}_i = \lambda_i\mathbf{q}_i$, and $R(\mathbf{x}) = \mathbf{x}^{\mathsf T}A\mathbf{x}/\mathbf{x}^{\mathsf T}\mathbf{x}$ is the Rayleigh quotient (@def:rayleigh-quotient). If $\mathbf{x} = \sum_i c_i\mathbf{q}_i$, then
$$ R(\mathbf{x}) = \frac{\sum_i c_i^2\lambda_i}{\sum_i c_i^2} . $$ {#eq:gmx-rayleigh-sum}
This is how @thm:rayleigh is proved. It shows more: $R(\mathbf{x}) = \lambda_1$ only if $c_i = 0$ for every $\lambda_i < \lambda_1$, that is, only if $\mathbf{x}$ is an eigenvector for $\lambda_1$. On the span of $\mathbf{q}_i, \dots, \mathbf{q}_n$ we have $R \le \lambda_i$, and on the span of $\mathbf{q}_1, \dots, \mathbf{q}_i$ we have $R \ge \lambda_i$.

## The largest eigenvalue

::: theorem thm:gmx-degree-bounds (Bounds by the degrees) {lean="none: Mathlib has the Rayleigh quotient, but not its link to the largest eigenvalue of the adjacency matrix"}
Let $G$ have the average degree $\bar d = 2m/n$ and the largest degree $\Delta$. Then $\bar d \le \lambda_1 \le \Delta$. Moreover $\lambda_1 = \bar d$ if and only if $G$ is regular.
:::

::: proof
$R(\mathbf{1}) = \mathbf{1}^{\mathsf T}A\mathbf{1}/n = 2m/n$, and $\lambda_1 \ge R(\mathbf{1})$ by @thm:rayleigh. For the upper bound, let $A\mathbf{x} = \lambda_1\mathbf{x}$ with $\mathbf{x} \ne \mathbf{0}$, and let $|x_v|$ be the largest $|x_u|$. Then
$$ \lambda_1 |x_v| = \Big| \sum_{u \sim v} x_u \Big| \le \deg(v)\, |x_v| \le \Delta |x_v| . $$
If $G$ is $k$-regular, then $\bar d = \Delta = k$. If $\lambda_1 = \bar d = R(\mathbf{1})$, then $\mathbf{1}$ is an eigenvector for $\lambda_1$, so every degree $(A\mathbf{1})_v$ is $\lambda_1$.
:::

For the star $K_{1,n-1}$, $\bar d < 2$ and $\Delta = n - 1$, but $\lambda_1 = \sqrt{n - 1}$. The next result is the theorem of Perron and Frobenius for graphs; A2 proves it for all matrices with nonnegative entries. For graphs the proof is short.

::: proposition prop:gmx-perron-graph (Perron's theorem for graphs) {lean="none: A2 has the Perron-Frobenius theorem, but its link to the sorted eigenvalues of a graph is long"}
Let $G$ be a connected graph. Then:

1. $\lambda_1$ has an eigenvector whose entries are all positive;
2. $\lambda_1$ is a simple eigenvalue;
3. $|\lambda_i| \le \lambda_1$ for every $i$.
:::

::: proof
Let $A\mathbf{x} = \lambda\mathbf{x}$ with $\mathbf{x} \ne \mathbf{0}$, and let $\mathbf{y}$ be the vector of the numbers $|x_v|$. Then
$$ |\lambda|\, \mathbf{y}^{\mathsf T}\mathbf{y} = |\mathbf{x}^{\mathsf T}A\mathbf{x}| = \Big| \sum_{u, v} a_{uv}x_ux_v \Big| \le \sum_{u, v} a_{uv}|x_u||x_v| = \mathbf{y}^{\mathsf T}A\mathbf{y} \le \lambda_1 \mathbf{y}^{\mathsf T}\mathbf{y} . $$ {#eq:gmx-perron-chain}
This proves 3. For $\lambda = \lambda_1$ all the steps are equalities, so $R(\mathbf{y}) = \lambda_1$, and $\mathbf{y}$ is an eigenvector for $\lambda_1$. If $y_v = 0$, then $0 = \lambda_1 y_v = \sum_{u \sim v} y_u$, so $y_u = 0$ for every neighbour $u$. Since $G$ is connected, $\mathbf{y} = \mathbf{0}$, which is false. So every eigenvector $\mathbf{x}$ for $\lambda_1$ has no zero entry, and this proves 1. If the eigenspace of $\lambda_1$ had dimension 2, it would contain a vector $\mathbf{x} \ne \mathbf{0}$ with $x_1 = 0$, a combination of two independent eigenvectors. This proves 2.
:::

The positive unit eigenvector for $\lambda_1$ is the [Perron vector]{.idx} of $G$. It decides when the upper bound of @thm:gmx-degree-bounds is reached: a connected graph has $\lambda_1 = \Delta$ if and only if it is regular. Let $\mathbf{x}$ be the Perron vector and $x_v$ its largest entry. Then $\lambda_1 x_v = \sum_{u \sim v} x_u \le \deg(v)\, x_v \le \Delta x_v$. If $\lambda_1 = \Delta$, then $\deg(v) = \Delta$ and $x_u = x_v$ for every neighbour $u$ of $v$. Each neighbour is again a largest entry, so by connectivity all entries are equal and all degrees are $\Delta$.

## Bipartite graphs and the diameter

::: theorem thm:gmx-bipartite-symmetric (Bipartite graphs have symmetric spectra) {lean="none: needs the multiplicities of eigenvalues and the traces of powers; the proof is long"}
A graph $G$ is bipartite if and only if its spectrum is symmetric about 0: for every $\lambda$, the multiplicities of $\lambda$ and $-\lambda$ are equal. A connected graph $G$ is bipartite if and only if $\lambda_n = -\lambda_1$.
:::

::: proof
Let $G$ be bipartite with the sides $X$ and $Y$. If $A\mathbf{x} = \lambda\mathbf{x}$, change the sign of $\mathbf{x}$ on $Y$. Each edge joins $X$ and $Y$, so the new vector $\mathbf{x}'$ satisfies $A\mathbf{x}' = -\lambda\mathbf{x}'$. The map $\mathbf{x} \mapsto \mathbf{x}'$ is linear and invertible, so the eigenspaces of $\lambda$ and $-\lambda$ have the same dimension.

If the spectrum is symmetric, then $\operatorname{tr} A^k = \sum_i \lambda_i^k = 0$ for every odd $k$. By @thm:walks, $G$ has no closed walk of odd length, so no odd cycle, and it is bipartite by @thm:bipartite-odd-cycle.

Let $G$ be connected with $\lambda_n = -\lambda_1$, and let $\mathbf{x}$ be an eigenvector for $\lambda_n$. With $\lambda = \lambda_n$, @eq:gmx-perron-chain is a chain of equalities. As in the proof of @prop:gmx-perron-graph, no entry of $\mathbf{x}$ is zero. Equality in the triangle inequality, with $\sum a_{uv}x_ux_v = \lambda_n\mathbf{x}^{\mathsf T}\mathbf{x} < 0$, means that $x_ux_v < 0$ for every edge $uv$. So the signs of $\mathbf{x}$ split $V$ into two sides with no edge inside a side.
:::

::: theorem thm:gmx-diameter (Diameter and distinct eigenvalues) {lean="none: needs the minimal polynomial of the adjacency matrix and counts of walks; the proof is long"}
A connected graph of diameter $D$ has at least $D + 1$ distinct eigenvalues.
:::

::: proof
Let $\theta_1, \dots, \theta_s$ be the distinct eigenvalues. The matrix $(A - \theta_1 I) \cdots (A - \theta_s I)$ maps each $\mathbf{q}_i$ to $\mathbf{0}$, so it is 0. Hence $A^s$ is a combination of $I, A, \dots, A^{s-1}$. Multiply by $A$ and repeat: every power $A^k$ is a combination of $I, A, \dots, A^{s-1}$. Let $u$ and $v$ be at distance $D$. By @thm:walks the entry $(u, v)$ of $A^k$ is 0 for $k < D$ and positive for $k = D$. If $s \le D$, then $A^D$ is a combination of powers whose entry $(u, v)$ is 0, which is false. So $s \ge D + 1$.
:::

The bound is sharp for $K_n$, for the Petersen graph and for the cubes $Q_d$.

## Interlacing

Deleting a vertex cannot move the eigenvalues far. The eigenvalues of $G - v$ lie in the gaps between those of $G$. This **interlacing** holds for every induced subgraph, with a shift by the number of deleted vertices.

::: theorem thm:gmx-interlacing (Interlacing) {lean="none: Mathlib has no Courant-Fischer theorem and no interlacing of eigenvalues"}
Let $H$ be an induced subgraph of $G$ with $n - k$ vertices, and let $\theta_1 \ge \dots \ge \theta_{n-k}$ be its eigenvalues. Then
$$ \lambda_i \ge \theta_i \ge \lambda_{i+k} \qquad (1 \le i \le n - k) . $$
In particular, the eigenvalues of $G - v$ interlace those of $G$: $\lambda_1 \ge \theta_1 \ge \lambda_2 \ge \theta_2 \ge \dots \ge \theta_{n-1} \ge \lambda_n$.
:::

::: proof
The adjacency matrix $B$ of $H$ is the principal submatrix of $A$ on $V(H)$. Let $\mathbf{y}_1, \dots, \mathbf{y}_{n-k}$ be an orthonormal basis of eigenvectors of $B$, and let $\mathbf{z}_j \in \mathbb{R}^n$ be $\mathbf{y}_j$ with zeros on the deleted vertices. Then $\mathbf{z}^{\mathsf T}A\mathbf{z} = \mathbf{y}^{\mathsf T}B\mathbf{y}$ for each such extension, so the quotient $R_A(\mathbf{z})$ equals $R_B(\mathbf{y})$.

The span of $\mathbf{z}_1, \dots, \mathbf{z}_i$ has dimension $i$, and on it $R_A \ge \theta_i$. The span of $\mathbf{q}_i, \dots, \mathbf{q}_n$ has dimension $n - i + 1$, and on it $R_A \le \lambda_i$. The dimensions add up to $n + 1$, so the two spans share a vector $\mathbf{z} \ne \mathbf{0}$. Then $\theta_i \le R_A(\mathbf{z}) \le \lambda_i$.

In the same way, the span of $\mathbf{z}_i, \dots, \mathbf{z}_{n-k}$, where $R_A \le \theta_i$, and the span of $\mathbf{q}_1, \dots, \mathbf{q}_{i+k}$, where $R_A \ge \lambda_{i+k}$, have dimensions that add up to $n + 1$. A common vector gives $\lambda_{i+k} \le \theta_i$.
:::

@fig:gmx-interlacing shows the path $P_5$ and the path $P_4$ that remains when an end is deleted.

::: figure fig:gmx-interlacing {fig=d3-gmx-interlacing width=0.7}
The eigenvalues of $P_5$, on the upper line, are $\pm\sqrt3$, $\pm 1$ and $0$. Those of $P_4$, on the lower line, are $\pm 1.618$ and $\pm 0.618$. Each eigenvalue of $P_4$ lies between two neighbouring eigenvalues of $P_5$.
:::

Interlacing bounds the independence number $\alpha(G)$. An independent set $S$ of size $\alpha$ induces a subgraph with $A = 0$, whose eigenvalues are all 0. With $k = n - \alpha$, @thm:gmx-interlacing gives $\lambda_\alpha \ge 0$ and $\lambda_{n - \alpha + 1} \le 0$. So $\alpha(G)$ is at most the number of eigenvalues $\ge 0$, and at most the number of eigenvalues $\le 0$. For the Petersen graph the eigenvalues $\le 0$ are the four numbers $-2$, so $\alpha \le 4$. Two outer vertices and two inner vertices can be chosen with no edge among the four, so $\alpha = 4$.

::: check chk:gmx-eigenvalues
1. Which graphs have $\lambda_1 = 0$?
2. What is the largest diameter of a connected graph with exactly three distinct eigenvalues? Name a graph that reaches it.
3. The spectrum of $C_5$ is $2$, $0.618$ twice and $-1.618$ twice. Use it to show that $C_5$ is not bipartite.
:::
