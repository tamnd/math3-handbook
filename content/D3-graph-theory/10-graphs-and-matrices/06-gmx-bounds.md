---
title: Coloring and independence from the spectrum
---

The chromatic number and the independence number are hard to compute, but the eigenvalues are easy to compute and bound both. The section ends with a spectral form of Turán's theorem.

## An upper bound on the chromatic number

The greedy algorithm colors every graph with $\Delta + 1$ colors. H. S. Wilf replaced $\Delta$ by $\lambda_1$, which is never larger [@wilf1967].

::: theorem thm:gmx-wilf (Wilf's bound) {lean="none: needs the Rayleigh quotient for the largest eigenvalue and critical subgraphs; the proof is long"}
Every graph $G$ satisfies $\chi(G) \le 1 + \lambda_1(G)$.
:::

::: proof
By the theorem of Szekeres and Wilf (@thm:vcol-szekeres-wilf), $\chi(G) \le 1 + \max_H \delta(H)$, over the induced subgraphs $H$ of $G$. For each such $H$, the smallest degree is at most the average degree, which is at most $\lambda_1(H)$ by @thm:gmx-degree-bounds. By @thm:gmx-interlacing with $i = 1$, $\lambda_1(H) \le \lambda_1(G)$.
:::

For $K_n$ and for odd cycles the bound is exact: $\lambda_1 = n - 1$ and $\lambda_1 = 2$. For the star $K_{1,n-1}$ it gives $1 + \sqrt{n - 1}$, much better than $\Delta + 1 = n$, but still far from $\chi = 2$.

## Lower bounds

A coloring with $k$ colors splits $V$ into $k$ independent sets. A. J. Hoffman showed that the eigenvalues limit how well this can work [@hoffman1970].

::: theorem thm:gmx-hoffman (Hoffman's bound) {lean="none: rests on the interlacing of eigenvalues, which is not in Mathlib"}
Every graph $G$ with at least one edge satisfies
$$ \chi(G) \ge 1 - \frac{\lambda_1}{\lambda_n} . $$
:::

::: proof
Since $\operatorname{tr} A = 0$ and $A \ne 0$, $\lambda_n < 0$. By @eq:gmx-perron-chain, $\lambda_1$ has a unit eigenvector $\mathbf{x}$ with $x_v \ge 0$ for all $v$. Let $V_1, \dots, V_k$ be the color classes of a coloring with $k = \chi(G)$ colors. Let $S$ be the $n \times k$ matrix whose column $j$ is $\mathbf{x}$ on $V_j$ and 0 elsewhere. Drop the zero columns; $k' \le k$ columns remain. They have disjoint supports, so $S^{\mathsf T}S$ is a diagonal matrix $E$ with positive entries. The matrix $Q = SE^{-1/2}$ has orthonormal columns, and $C = Q^{\mathsf T}AQ$ is symmetric of size $k'$.

Each $V_j$ is independent, so the diagonal entries of $C$ are 0, and $\operatorname{tr} C = 0$. Let $\mathbf{w} = E^{1/2}\mathbf{1}$. Then $Q\mathbf{w} = S\mathbf{1} = \mathbf{x}$, so $C\mathbf{w} = Q^{\mathsf T}A\mathbf{x} = \lambda_1 Q^{\mathsf T}Q\mathbf{w} = \lambda_1\mathbf{w}$. So $\lambda_1$ is an eigenvalue of $C$. For a unit vector $\mathbf{y}$, the vector $Q\mathbf{y}$ is a unit vector too, and $\mathbf{y}^{\mathsf T}C\mathbf{y} = (Q\mathbf{y})^{\mathsf T}A(Q\mathbf{y}) \ge \lambda_n$ by @thm:rayleigh. So the other $k' - 1$ eigenvalues of $C$ are at least $\lambda_n$, and
$$ 0 = \operatorname{tr} C \ge \lambda_1 + (k' - 1)\lambda_n . $$
Divide by $-\lambda_n > 0$: $k \ge k' \ge 1 - \lambda_1/\lambda_n$.
:::

For a bipartite graph $\lambda_n = -\lambda_1$, and the bound is 2. For the Petersen graph it is $1 + 3/2$, so $\chi \ge 3$. Brooks's theorem (@thm:vcol-brooks) gives $\chi \le 3$, so $\chi = 3$.

For a regular graph, a short argument bounds the independence number. This is the **ratio bound**, also due to Hoffman.

::: theorem thm:gmx-ratio-bound (The ratio bound) {lean="none: needs the Rayleigh quotient on the sorted eigenvalues of a graph; the proof is long"}
Let $G$ be $k$-regular on $n$ vertices, with at least one edge. Then
$$ \alpha(G) \le \frac{n\,(-\lambda_n)}{k - \lambda_n} . $$ {#eq:gmx-ratio-bound}
:::

::: proof
Let $S$ be an independent set with $s$ vertices, and let $\mathbf{x} = \mathbf{1}_S - \frac{s}{n}\mathbf{1}$, where $\mathbf{1}_S$ is 1 on $S$ and 0 elsewhere. Since $S$ is independent, $\mathbf{1}_S^{\mathsf T}A\mathbf{1}_S = 0$. Since $G$ is $k$-regular, $A\mathbf{1} = k\mathbf{1}$. So
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = 0 - 2\frac{s}{n} \cdot ks + \frac{s^2}{n^2} \cdot kn = -\frac{ks^2}{n} , \qquad \mathbf{x}^{\mathsf T}\mathbf{x} = s - \frac{s^2}{n} = \frac{s(n - s)}{n} . $$
By @thm:rayleigh, $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge \lambda_n\mathbf{x}^{\mathsf T}\mathbf{x}$. So $-ks \ge \lambda_n(n - s)$, that is, $s(k - \lambda_n) \le -\lambda_n n$.
:::

The Petersen graph has $n = 10$, $k = 3$ and $\lambda_n = -2$. The ratio bound gives $\alpha \le 20/5 = 4$, and $\alpha = 4$. For $C_7$, $\lambda_7 = 2\cos(6\pi/7) \approx -1.80$, and the bound $3.32$ gives $\alpha \le 3$, which is exact. Since $\chi \ge n/\alpha$, the ratio bound gives $\chi \ge 1 - k/\lambda_n$ for a regular graph, Hoffman's bound once more.

## A spectral Turán theorem

Turán's theorem (@thm:tur-turan) bounds the number of edges of a graph without $K_{r+1}$. Wilf proved $\lambda_1 \le n\left(1 - \frac1\omega\right)$, where $\omega$ is the clique number, with the Motzkin-Straus theorem (@thm:tur-motzkin-straus) [@wilf1986]. V. Nikiforov proved the stronger bound $\lambda_1^2 \le 2m\left(1 - \frac1\omega\right)$ [@nikiforov2002]. We state both without proof. Since $\lambda_1 \ge 2m/n$, each of them gives $m \le \left(1 - \frac1\omega\right)\frac{n^2}{2}$, the bound of Turán's theorem.

::: check chk:gmx-bounds
1. Compute the ratio bound for the cube $Q_3$, with $\lambda_8 = -3$. Is it exact?
2. Hoffman's bound for $K_{p,q}$ is 2. What does Wilf's bound give?
3. Show that Wilf's bound and Hoffman's bound agree for $K_n$.
:::
