---
title: "Elementary processes"
---

The left sums of Section 2.1 are integrals of step processes whose value on each step is known at the start of the step. This section integrates such processes against a martingale $M \in \mathbb{H}^2$ and proves the isometry that the extension of Section 2.3 needs.

::: definition def:itoi-elementary (Elementary process)
An **elementary process** is a process of the form
$$ H_t = \sum_{k=0}^{n-1} \xi_k \mathbf{1}_{(t_k, t_{k+1}]}(t), $$ {#eq:itoi-elementary}
where $0 \le t_0 < t_1 < \dots < t_n$ and each $\xi_k$ is a bounded $\mathcal{F}_{t_k}$-measurable random variable. For a continuous process $M$, the integral of $H$ against $M$ is the process
$$ (H \cdot M)_t = \sum_{k=0}^{n-1} \xi_k (M_{t \wedge t_{k+1}} - M_{t \wedge t_k}). $$ {#eq:itoi-elementary-integral}
:::

An elementary process is progressive: on $[0, t] \times \Omega$ each term with $t_k < t$ is the product of the Borel function $\mathbf{1}_{(t_k \wedge t, t_{k+1} \wedge t]}$ of $s$ and the $\mathcal{F}_t$-measurable variable $\xi_k$, and the other terms are $0$. A point added to the partition splits one term into two with the same $\xi_k$, and this does not change @eq:itoi-elementary-integral. Two elementary processes have a common partition, so the elementary processes form a vector space, and $H \cdot M$ is linear in $H$ and in $M$.

::: proposition prop:itoi-elementary-isometry (The isometry for elementary processes)
Let $M \in \mathbb{H}^2$ and let $H$ be elementary. Then $H \cdot M \in \mathbb{H}^2$, and for every $N \in \mathbb{H}^2$
$$ \langle H \cdot M, N \rangle_t = \int_0^t H_s \, d\langle M, N \rangle_s . $$ {#eq:itoi-elementary-covariation}
In particular $\langle H \cdot M \rangle = \int_0^{\cdot} H_s^2 \, d\langle M \rangle_s$, and
$$ \mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \int_0^\infty H_s^2 \, d\langle M \rangle_s . $$ {#eq:itoi-elementary-isometry}
:::

::: proof
By linearity it is enough to treat one term $Y_t = \xi (M_{t \wedge b} - M_{t \wedge a})$ with $a < b$ and $\xi$ bounded and $\mathcal{F}_a$-measurable for the first claim and for @eq:itoi-elementary-covariation.

*$Y$ is a martingale.* Let $s < t$. If $s \ge a$, then $\xi$ is $\mathcal{F}_s$-measurable, $M_{t \wedge a} = M_{s \wedge a}$, and $\mathbb{E}[M_{t \wedge b} - M_{s \wedge b} \mid \mathcal{F}_s] = 0$ because the stopped process $M^b$ is a martingale (@thm:ctm-optional-stopping). So $\mathbb{E}[Y_t - Y_s \mid \mathcal{F}_s] = 0$. If $s < a$, then $Y_s = 0$. For $t \le a$ also $Y_t = 0$, and for $t > a$ the first case with $s = a$ gives $\mathbb{E}[Y_t \mid \mathcal{F}_a] = Y_a = 0$, so $\mathbb{E}[Y_t \mid \mathcal{F}_s] = 0$. With $|\xi| \le C$ we have $Y_t^2 \le 2C^2 (M_{t \wedge b}^2 + M_{t \wedge a}^2)$, and $\mathbb{E} M_{t \wedge b}^2 \le \mathbb{E} M_\infty^2$ by Jensen's inequality for conditional expectations. Since also $Y_0 = 0$, $Y \in \mathbb{H}^2$.

*The covariation.* By @prop:qvs-covariation-properties, part 2, $\langle Y, N \rangle_t$ is the limit in probability of the sums $\sum_j (Y_{s_{j+1}} - Y_{s_j})(N_{s_{j+1}} - N_{s_j})$ over partitions of $[0, t]$ whose mesh tends to $0$. Take partitions that contain $a \wedge t$ and $b \wedge t$. The increments of $Y$ vanish outside $[a \wedge t, b \wedge t]$ and equal $\xi$ times those of $M$ inside, so the sum is $\xi$ times the sum of products of $M$ and $N$ over $[a \wedge t, b \wedge t]$. This tends to $\xi (\langle M, N \rangle_{t \wedge b} - \langle M, N \rangle_{t \wedge a}) = \int_0^t \xi \mathbf{1}_{(a, b]}(s) \, d\langle M, N \rangle_s$. Summing over the terms of $H$ gives @eq:itoi-elementary-covariation.

*The bracket and the isometry.* With $N = M$, @eq:itoi-elementary-covariation and the symmetry of the covariation give $\langle M, H \cdot M \rangle = \int H \, d\langle M \rangle$. With $N = H \cdot M$ it gives $\langle H \cdot M \rangle = \int H \, d\langle M, H \cdot M \rangle = \int H^2 \, d\langle M \rangle$, because the measure $d \int_0^s H \, d\langle M \rangle$ has the density $H$ with respect to $d\langle M \rangle$. Finally @prop:qvs-h2-bracket gives $\mathbb{E} (H \cdot M)_\infty^2 = \mathbb{E} \langle H \cdot M \rangle_\infty$, which is @eq:itoi-elementary-isometry.
:::

For $M = B$ the isometry is a direct computation. With $\Delta_k = B(t_{k+1}) - B(t_k)$,
$$ \mathbb{E} \Bigl( \sum_k \xi_k \Delta_k \Bigr)^2 = \sum_k \mathbb{E} \xi_k^2 (t_{k+1} - t_k), $$ {#eq:itoi-elementary-brownian}
because for $j < k$ the variable $\xi_j \xi_k \Delta_j$ is $\mathcal{F}_{t_k}$-measurable and $\Delta_k$ is independent of $\mathcal{F}_{t_k}$ with mean $0$. The proof uses that $\xi_k$ is known at the left end of its step. A height that looks ahead breaks the martingale property. With $\xi = \operatorname{sgn}(B_1 - B_{1/2})$ on $(1/2, 1]$, the integral is $|B_1 - B_{1/2}|$, and the mean is no longer $0$ but $1/\sqrt{\pi}$.

::: example ex:itoi-elementary (A strategy that follows the sign)
Let $H = \mathbf{1}_{(0, 1/2]} + \operatorname{sgn}(B_{1/2}) \mathbf{1}_{(1/2, 1]}$. Then $(H \cdot B)_1 = B_{1/2} + \operatorname{sgn}(B_{1/2})(B_1 - B_{1/2})$, and @eq:itoi-elementary-brownian gives $\mathbb{E} (H \cdot B)_1^2 = 1/2 + 1/2 = 1$. In fact $(H \cdot B)_1$ is $N(0, 1)$: given $\mathcal{F}_{1/2}$, the second term is $\pm (B_1 - B_{1/2})$, which is $N(0, 1/2)$ for each sign and independent of $\mathcal{F}_{1/2}$. Since $|H| = 1$ on $(0, 1]$, the bracket of $H \cdot B$ is $t$ there, and Lévy's characterization in Chapter 4 shows that $H \cdot B$ is a Brownian motion on $[0, 1]$. @fig:itoi-elementary shows one path.
:::

::: figure fig:itoi-elementary {fig=p6-itoi-elementary width=0.95}
(a) The elementary process $H = \mathbf{1}_{(0, 1/2]} + \operatorname{sgn}(B_{1/2}) \mathbf{1}_{(1/2, 1]}$ on one path with $B_{1/2} < 0$. (b) The path $B$ and the integral $H \cdot B$, which follows $B$ up to $1/2$ and its mirror image in the level $B_{1/2}$ after $1/2$.
:::

::: check chk:itoi-elementary
1. Compute $\mathbb{E} (H \cdot B)_3^2$ for $H = 2 \cdot \mathbf{1}_{(0, 1]} - \mathbf{1}_{(1, 3]}$.
2. Let $H = \xi \mathbf{1}_{(1, 2]}$ with $\xi$ bounded and $\mathcal{F}_1$-measurable. Find $\langle H \cdot B \rangle_t$ for $t \ge 0$.
:::
