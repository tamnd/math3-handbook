---
title: The bracket of a continuous local martingale
---

For a partition $\pi$ given by $0 = t_0 < t_1 < \cdots < t_m$ and a process $M$, let
$$ Q_s(M, \pi) = \sum_{k=1}^m \big( M_{t_k \wedge s} - M_{t_{k-1} \wedge s} \big)^2 , $$ {#eq:qvs-sums-process}
the sum of the squared increments along $\pi$ up to the time $s$. For $s = t_m$ it is $Q(M, \pi)$ of @eq:qvs-sums. As a function of $s$ it is a continuous adapted process when $M$ is.

::: theorem thm:qvs-bracket (The bracket)
Let $M$ be a continuous local martingale.

1. There is exactly one continuous increasing adapted process $\langle M \rangle$ with $\langle M \rangle_0 = 0$ such that $M^2 - \langle M \rangle$ is a continuous local martingale.
2. For each $t$ and each sequence of partitions $\pi_n$ of $[0, t]$ with mesh tending to $0$,
$$ \sup_{s \le t} \big\lvert Q_s(M, \pi_n) - \langle M \rangle_s \big\rvert \to 0 \quad \text{in probability.} $$ {#eq:qvs-bracket-limit}
3. If $M$ is a bounded martingale, then $M^2 - \langle M \rangle$ is a martingale, and the convergence in @eq:qvs-bracket-limit holds in $L^2$.
:::

The process $\langle M \rangle$ is the **quadratic variation process** of $M$, or its bracket.

::: proof
*Uniqueness.* If $A$ and $A'$ both have the properties of part 1, then $A - A' = (M^2 - A') - (M^2 - A)$ is a continuous local martingale. It is also a process of finite variation, as a difference of two increasing processes, and its value at time $0$ is $0$. By @thm:qvs-fv-constant, $A = A'$.

*Step 1: a bounded martingale with $M_0 = 0$.* Let $\lvert M_t \rvert \le C$ for all $t$, and fix $K > 0$. For a partition $\pi$ of $[0, K]$ with the points $t_k$, put $\Delta_k = M_{t_k} - M_{t_{k-1}}$ and
$$ X^\pi_s = \sum_{k=1}^m M_{t_{k-1}} \big( M_{t_k \wedge s} - M_{t_{k-1} \wedge s} \big), \qquad 0 \le s \le K . $$
Each term is a bounded $\mathcal{F}_{t_{k-1}}$-measurable variable times the increment of the martingale $M$ over $[t_{k-1}, t_k] \cap [0, s]$, so by the tower rule $X^\pi$ is a continuous martingale on $[0, K]$. The identity $b^2 - a^2 = 2a(b - a) + (b - a)^2$, applied to each term of $M_s^2 = \sum_k (M_{t_k \wedge s}^2 - M_{t_{k-1} \wedge s}^2)$, gives
$$ M_s^2 = 2 X^\pi_s + Q_s(M, \pi) . $$ {#eq:qvs-square-split}
For $j < k$ the variable $\Delta_j$ is $\mathcal{F}_{t_{k-1}}$-measurable and $\mathbb{E}[\Delta_k \mid \mathcal{F}_{t_{k-1}}] = 0$. So the increments are orthogonal, and also $\mathbb{E}\big[\sum_{k > j} \Delta_k^2 \bigm| \mathcal{F}_{t_j}\big] = \mathbb{E}[(M_K - M_{t_j})^2 \mid \mathcal{F}_{t_j}] \le 4C^2$.

We first bound $Q = Q_K(M, \pi)$ in $L^2$. Write $Q^2 = \sum_k \Delta_k^4 + 2 \sum_j \Delta_j^2 \sum_{k > j} \Delta_k^2$. Conditioning the $j$-th term of the second sum on $\mathcal{F}_{t_j}$ gives at most $4C^2 \Delta_j^2$, and $\Delta_k^4 \le 4C^2 \Delta_k^2$. Since $\mathbb{E}[\sum_k \Delta_k^2] = \mathbb{E}[M_K^2] \le C^2$,
$$ \mathbb{E}[Q_K(M, \pi)^2] \le 4C^4 + 8C^4 = 12 C^4 . $$ {#eq:qvs-q-bound}

Now let $\pi$ and $\pi'$ be two partitions of $[0, K]$, and let $s_0 < s_1 < \cdots < s_r$ be the points of $\pi \cup \pi'$. For each $j$ let $a_j$ be the largest point of $\pi$ and $a'_j$ the largest point of $\pi'$ that are at most $s_{j-1}$. Each piece of $\pi$ is a union of pieces $(s_{j-1}, s_j]$, so
$$ X^\pi_s - X^{\pi'}_s = \sum_{j=1}^r \big( M_{a_j} - M_{a'_j} \big) \big( M_{s_j \wedge s} - M_{s_{j-1} \wedge s} \big) . $$
This is a martingale of the same kind, with orthogonal terms. Doob's inequality for $p = 2$ (@prop:ctm-doob), the orthogonality, the Cauchy-Schwarz inequality and @eq:qvs-q-bound for the partition $\pi \cup \pi'$ give
$$ \mathbb{E}\Big[\sup_{s \le K} \lvert X^\pi_s - X^{\pi'}_s \rvert^2\Big] \le 4 \, \mathbb{E}\big[ D \, Q_K(M, \pi \cup \pi') \big] \le 4 \sqrt{12} \, C^2 \, \big(\mathbb{E}[D^2]\big)^{1/2} , $$
where $D = \max_j (M_{a_j} - M_{a'_j})^2$. Since $\lvert a_j - a'_j \rvert \le \lvert \pi \rvert + \lvert \pi' \rvert$, the uniform continuity of the paths on $[0, K]$ gives $D \to 0$ as $\lvert \pi \rvert + \lvert \pi' \rvert \to 0$. As $D \le 4C^2$, dominated convergence gives $\mathbb{E}[D^2] \to 0$.

So for partitions $\pi_n$ of $[0, K]$ with mesh tending to $0$, the martingales $X^{\pi_n}$ form a Cauchy sequence for the norm $\lVert X \rVert = (\mathbb{E} \sup_{s \le K} \lvert X_s \rvert^2)^{1/2}$. Choose $n_1 < n_2 < \cdots$ with $\lVert X^{\pi_{n_{i+1}}} - X^{\pi_{n_i}} \rVert \le 2^{-i}$. Then $\mathbb{E} \sum_i \sup_{s \le K} \lvert X^{\pi_{n_{i+1}}}_s - X^{\pi_{n_i}}_s \rvert < \infty$, so almost surely $X^{\pi_{n_i}}$ converges uniformly on $[0, K]$. Its limit $Y$ (set to $0$ on the null set where it fails) is continuous and adapted, by the usual conditions, and by Fatou's lemma $\lVert X^{\pi_n} - Y \rVert \to 0$. For $s < t \le K$, $X^{\pi_n}_t \to Y_t$ and $X^{\pi_n}_s \to Y_s$ in $L^2$, and conditional expectation is continuous on $L^2$, so $Y$ is a martingale on $[0, K]$. Two sequences of partitions give the same $Y$, because the sequence that alternates between them is again a sequence with mesh tending to $0$.

Put $A_s = M_s^2 - 2Y_s$ for $s \le K$. It is continuous and adapted with $A_0 = 0$, $M^2 - A = 2Y$ is a martingale on $[0, K]$, and by @eq:qvs-square-split $\mathbb{E} \sup_{s \le K} \lvert Q_s(M, \pi_n) - A_s \rvert^2 \to 0$. Take $\pi_n$ with the points $jK 2^{-n}$. If $s < t$ are points of $\pi_m$, they are points of $\pi_n$ for $n \ge m$, and $Q_t(M, \pi_n) - Q_s(M, \pi_n)$ is a sum of squares, so $A_t \ge A_s$ almost surely. This holds for all such $s, t$ at once, and by continuity $A$ is increasing on $[0, K]$ almost surely; on the null set where it fails we set $A = 0$.

If $K < K'$ and $\pi$ is a partition of $[0, K']$ that has $K$ as a point, then $Q_s(M, \pi)$ for $s \le K$ depends only on the points up to $K$, which form a partition of $[0, K]$. So the processes built on $[0, K]$ and on $[0, K']$ agree on $[0, K]$, and they define one continuous increasing adapted process $A$ on $[0, \infty)$ with $M^2 - A$ a martingale. Call this process $\langle M \rangle$; by the uniqueness shown at the start of the proof it is the only one with these properties. A partition of $[0, t]$ with $t \le K$ extends by points between $t$ and $K$ to a partition of $[0, K]$ with no larger mesh, and $Q_s$ for $s \le t$ does not change. This proves part 2 in $L^2$ for this $M$.

*Step 2: a continuous local martingale.* Let $N = M - M_0$, and let $T_n$ be the times of @lem:qvs-reduce, so that $N^{T_n}$ is a martingale bounded by $n$ with the start $0$. Let $A^n = \langle N^{T_n} \rangle$ from Step 1. Stopping the martingale $(N^{T_{n+1}})^2 - A^{n+1}$ at $T_n$ gives the martingale $(N^{T_n})^2 - (A^{n+1})^{T_n}$ (@lem:qvs-stopped), so $(A^{n+1})^{T_n} = A^n$ by uniqueness. Hence there is one continuous increasing adapted process $A$ with $A^{T_n} = A^n$ for all $n$, and $N^2 - A$ is a continuous local martingale with the localizing sequence $(T_n)$. Let $S_n = T_n$ on $\{\lvert M_0 \rvert \le n\}$ and $S_n = 0$ on $\{\lvert M_0 \rvert > n\}$. These are stopping times with $S_n \uparrow \infty$, and $(2 M_0 N)^{S_n} = 2 M_0 \mathbf{1}_{\{\lvert M_0 \rvert \le n\}} N^{T_n}$ is a martingale, since the factor is bounded and $\mathcal{F}_0$-measurable. So $2 M_0 N$ is a continuous local martingale, and so is
$$ M^2 - A = (N^2 - A) + 2 M_0 N + M_0^2 . $$
This proves part 1. For part 3, if $\lvert M \rvert \le C$ then $T_n = \infty$ for $n > 2C$, the three terms are martingales, and $Q(M, \pi) = Q(N, \pi)$, so Step 1 gives the $L^2$ convergence.

For part 2, fix $t$, $\varepsilon > 0$ and $\delta > 0$, and choose $n$ with $\mathbb{P}(T_n \le t) < \delta$. On $\{T_n > t\}$ we have $Q_s(M, \pi) = Q_s(N^{T_n}, \pi)$ and $\langle M \rangle_s = A^n_s$ for all $s \le t$. Hence
$$ \mathbb{P}\Big(\sup_{s \le t} \lvert Q_s(M, \pi_k) - \langle M \rangle_s \rvert > \varepsilon\Big) \le \delta + \mathbb{P}\Big(\sup_{s \le t} \lvert Q_s(N^{T_n}, \pi_k) - A^n_s \rvert > \varepsilon\Big) , $$
and the last term tends to $0$ as $k \to \infty$ by Step 1.
:::

The proof shows also that $\langle M \rangle = \langle M - M_0 \rangle$ and $\langle (M - M_0)^{T_n} \rangle = \langle M \rangle^{T_n}$ for the times of @lem:qvs-reduce. @exr:qvs-stopped-bracket proves $\langle M^\tau \rangle = \langle M \rangle^\tau$ for every stopping time $\tau$.

For a Brownian motion, $B_t^2 - t$ is a martingale (@prop:brown-martingales), and $t$ is continuous, increasing and $0$ at $0$. By uniqueness,
$$ \langle B \rangle_t = t . $$ {#eq:qvs-bracket-brownian}
This is the limit of @thm:brown-quadratic-variation, which @thm:qvs-bracket now gives for every continuous local martingale, in probability and uniformly on $[0, t]$. @fig:qvs-bracket-convergence shows the convergence on one path.

::: figure fig:qvs-bracket-convergence {fig=p6-qvs-bracket-convergence width=0.95}
The sums $Q_s(B, \pi_n)$ of @eq:qvs-sums-process on one Brownian path, as functions of $s \in [0, 1]$, for the partitions of $[0, 1]$ into $n = 4$, $16$, $64$ and $1024$ equal pieces. Within a piece the sum is the total of the earlier pieces plus the square of the distance that the path has moved since the start of the piece. As $n$ grows the curves approach the bracket $\langle B \rangle_s = s$ (dashed line).
:::

::: corollary cor:qvs-bracket-zero (A bracket that does not grow)
Let $M$ be a continuous local martingale and $T$ a stopping time (on $\{T = \infty\}$, $\langle M \rangle_T = \lim_{t \to \infty} \langle M \rangle_t$, which exists in $[0, \infty]$ since $\langle M \rangle$ is increasing). Then $\langle M \rangle_T = 0$ almost surely if and only if, almost surely, $M_t = M_0$ for all $t \le T$.
:::

::: proof
If $M$ is constant on $[0, T]$, then $Q_{s \wedge T}(M, \pi) = 0$ for every partition, and @eq:qvs-bracket-limit gives $\langle M \rangle_{T \wedge t} = 0$ for each $t$, so $\langle M \rangle_T = 0$. Conversely, let $\langle M \rangle_T = 0$, and let $N = M - M_0$ and $T_n$ be as in @lem:qvs-reduce. By part 3 of @thm:qvs-bracket and the remark after the proof, $(N^{T_n})^2 - \langle M \rangle^{T_n}$ is a martingale with the start $0$. Optional stopping at the bounded time $T \wedge t$ (@thm:ctm-optional-stopping) gives
$$ \mathbb{E}\big[N_{T_n \wedge T \wedge t}^2\big] = \mathbb{E}\big[\langle M \rangle_{T_n \wedge T \wedge t}\big] = 0 . $$
So $M_{T_n \wedge T \wedge t} = M_0$ almost surely. Let $n \to \infty$, take all rational $t$ and use continuity.
:::

In particular a continuous local martingale with $\langle M \rangle = 0$ is constant.

::: check chk:qvs-bracket
1. Find $\langle 2B + 3 \rangle_t$.
2. Let $\tau = \inf\{t : \lvert B_t \rvert = 1\}$. Use @lem:qvs-stopped to find $\langle B^\tau \rangle_t$.
:::
