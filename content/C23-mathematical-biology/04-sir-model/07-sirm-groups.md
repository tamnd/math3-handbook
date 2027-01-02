---
title: The final size in groups
---

A town has active people and careful people. The active people meet more others, so they catch the infection sooner and pass it on more often. Which fraction of each group is infected in the end, and is the answer still one equation?

## The model in groups

Let the population consist of $n$ groups, and let $s_i$ and $i_i$ be the susceptible and infected fractions of group $i$. A susceptible person of group $i$ is infected at the rate $\sum_j \beta_{ij} i_j$, and an infected person of group $j$ recovers at the rate $\gamma_j$:
$$ s_i' = -s_i \sum_{j=1}^n \beta_{ij} i_j , \qquad i_i' = s_i \sum_{j=1}^n \beta_{ij} i_j - \gamma_i i_i . $$ {#eq:sirm-groups}
Here $\beta_{ij} \ge 0$ contains the contacts between the two groups and the size of group $j$. Near $s = (1, \dots, 1)$ the infected fractions solve $i' = (F - V) i$ with $F = (\beta_{ij})$ and $V = \operatorname{diag}(\gamma_1, \dots, \gamma_n)$. So the next-generation matrix of @def:sirm-next-generation is
$$ K = F V^{-1} , \qquad K_{ij} = \frac{\beta_{ij}}{\gamma_j} , \qquad R_0 = \rho(K) . $$
Let group $i$ have the fraction $\pi_i$ of the population. Then $(\pi_i/\pi_j) K_{ij}$ is the mean number of people of group $i$ whom one infected person of group $j$ infects in a population without immunity. This matrix is similar to $K$, so it has the same spectral radius. For $n = 1$ this is $R_0 = \beta/\gamma$. Let $z_i = 1 - s_i^\infty$ be the fraction of group $i$ that is infected in the end. Section 4.2 suggests the equations $z = G(z)$ with
$$ G(z)_i = 1 - \exp\Big( -\sum_{j=1}^n K_{ij} z_j \Big) \qquad (i = 1, \dots, n) . $$ {#eq:sirm-groups-map}
Call $y \in [0, 1]^n$ a supersolution if $G(y) \le y$. Inequalities between vectors hold entry by entry.

::: theorem thm:sirm-final-groups (The final size in groups) {lean="none: the proof uses the theorem of Perron and Frobenius of A2, which has no Lean proof in this handbook"}
Let $K \ge 0$ be an irreducible $n \times n$ matrix, and let $G$ be the map @eq:sirm-groups-map. The point $z = 0$ solves $z = G(z)$.

1. Every supersolution $y \ne 0$ has $y_i > 0$ for all $i$. Every solution $z \ne 0$ in $[0, 1]^n$ has $0 < z_i < 1$ for all $i$.
2. If $\rho(K) \le 1$, then $z = 0$ is the only solution in $[0, 1]^n$.
3. If $\rho(K) > 1$, there is exactly one solution $z^* \ne 0$ in $[0, 1]^n$. Every supersolution $y \ne 0$ satisfies $y \ge z^*$.
:::

Plan: irreducibility spreads a zero entry of a supersolution to all entries. The left Perron vector of $K$ excludes a solution $z \ne 0$ when $\rho(K) \le 1$. When $\rho(K) > 1$, a small multiple of the right Perron vector starts an increasing iteration. Last, the concavity of $G$ compares each supersolution with the solution that the iteration gives.

::: proof
Put $\varphi(u) = 1 - e^{-u}$. It is increasing, $\varphi(u) < u$ for $u > 0$, and $\varphi'' < 0$. As $K \ge 0$, the map $G$ is increasing: $y \le y'$ gives $G(y) \le G(y')$. By irreducibility, for all $i$ and $j$ there is a chain $i = k_0, k_1, \dots, k_l = j$ with $l \ge 1$ and $K_{k_{r-1} k_r} > 0$ for each $r$ (@def:man-irreducible). In particular each row of $K$ has a positive entry.

*Part 1.* Let $y \ne 0$ be a supersolution, and let $Z$ be the set of $i$ with $y_i = 0$. For $i \in Z$ we get $0 \le G(y)_i \le 0$, so $\sum_j K_{ij} y_j = 0$, and $y_j = 0$ whenever $K_{ij} > 0$. So $Z$ contains each $j$ with $K_{ij} > 0$ for some $i \in Z$. If $Z$ had an element $i$, a chain from $i$ to any $j$ would stay in $Z$, and so $y = 0$. So $Z$ is empty and $y > 0$. A solution $z \ne 0$ is a supersolution, so $z > 0$, and $z_i = \varphi((K z)_i) < 1$.

*Part 2.* Let $z \ne 0$ be a solution in $[0, 1]^n$. By part 1, $z > 0$, so $(K z)_i > 0$ for each $i$, and $z_i = \varphi((K z)_i) < (K z)_i$. The matrix $K^{\mathsf T}$ is irreducible too, so part 1 of @thm:man-perron-frobenius gives a $v > 0$ with $v^{\mathsf T} K = \rho(K) v^{\mathsf T}$. Then $v^{\mathsf T} z < v^{\mathsf T} K z = \rho(K) v^{\mathsf T} z$, so $\rho(K) > 1$. So for $\rho(K) \le 1$ there is no solution $z \ne 0$.

*Part 3, existence.* Let $\rho = \rho(K) > 1$, and let $w > 0$ with $K w = \rho w$, by @thm:man-perron-frobenius. The function $\varphi(u) - u + u^2/2$ is $0$ at $u = 0$ and has the derivative $e^{-u} - 1 + u \ge 0$, so $\varphi(u) \ge u - u^2/2$ for $u \ge 0$. Let $\varepsilon = 2(\rho - 1)/(\rho^2 \max_i w_i)$. Then
$$ G(\varepsilon w)_i \ge \varepsilon \rho w_i - \frac{\varepsilon^2 \rho^2 w_i^2}{2} = \varepsilon w_i \Big( \rho - \frac{\varepsilon \rho^2 w_i}{2} \Big) \ge \varepsilon w_i . $$
So $\varepsilon w \le G(\varepsilon w)$, and as $G$ is increasing, the sequence $z^{(k)} = G^k(\varepsilon w)$ increases. Its terms with $k \ge 1$ lie in $[0, 1]^n$, so it converges to some $z^*$. By continuity $G(z^*) = z^*$, and $z^* \ge \varepsilon w$, so $z^* \ne 0$.

*Part 3, comparison.* Let $y \ne 0$ be a supersolution. By part 1, $y > 0$ and $z^* > 0$. So the largest $t \ge 0$ with $t z^* \le y$ exists and is positive. Suppose that $t < 1$. For $u > 0$ the strict concavity of $\varphi$ and $\varphi(0) = 0$ give $\varphi(t u) > t \varphi(u)$. With $u = (K z^*)_i > 0$ this gives $G(t z^*)_i > t \varphi((K z^*)_i) = t z^*_i$. As $G$ is increasing and $t z^* \le y$,
$$ y \ge G(y) \ge G(t z^*) > t z^* , $$
with strict inequality in each entry. So $(t + \eta) z^* \le y$ for some $\eta > 0$, against the choice of $t$. So $t \ge 1$ and $y \ge z^*$.

*Part 3, uniqueness.* Let $z \ne 0$ be a solution. It is a supersolution, so $z \ge z^*$. The comparison used only that $z^*$ is a positive solution and that $y$ is a positive supersolution. So it also works with $z$ in the place of $z^*$ and $z^*$ in the place of $y$, and gives $z^* \ge z$. So $z = z^*$.
:::

The function `FinalGroups` of the examples computes $z^*$ by the iteration from $z = (1, \dots, 1)$. The vector $(1, \dots, 1)$ is a supersolution, so the iterates decrease. By part 3 they stay $\ge z^*$, and their limit is a solution $\ne 0$, so it is $z^*$.

::: corollary cor:sirm-final-groups (The final size as the limit of a small start) {lean="none: depends on the theorem above, which has no Lean proof here"}
Let $\beta_{ij} \ge 0$ and $\gamma_i > 0$, and let $K = (\beta_{ij}/\gamma_j)$ be irreducible. For $\delta \in [0, 1)^n$ with $\delta \ne 0$, let $(s, i)$ solve @eq:sirm-groups with $s_i(0) = 1 - \delta_i$ and $i_i(0) = \delta_i$.

1. The solution exists for all $t \ge 0$, with $s_i(t) > 0$ and $i_i(t) \ge 0$. The limits $s_i^\infty = \lim_{t \to \infty} s_i(t)$ exist and are positive, and the vector $z(\delta)$ with $z_i(\delta) = 1 - s_i^\infty$ satisfies $1 - z_i = (1 - \delta_i) \exp(-(K z)_i)$ for each $i$.
2. As $\delta \to 0$, the vector $z(\delta)$ tends to $z^*$ if $\rho(K) > 1$, and to $0$ if $\rho(K) \le 1$.
:::

::: proof
*Part 1.* The right side of @eq:sirm-groups is a polynomial, so there is a unique maximal solution. On its interval, $s_i(t) = s_i(0) \exp(-\int_0^t \sum_j \beta_{ij} i_j) > 0$. Then $i$ solves the linear system $i' = D(t) i$, where $D(t) = \operatorname{diag}(s(t)) F - V$ has entries $\ge 0$ off the diagonal. For $\varepsilon > 0$ let $u$ solve $u' = D(t) u + \varepsilon \mathbf{1}$ with $u(0) = i(0) + \varepsilon \mathbf{1}$, where $\mathbf{1} = (1, \dots, 1)$. At a first time where some $u_k$ is $0$, we would have $u_k' \le 0$, but $u_k' \ge \varepsilon > 0$ there. So $u > 0$, and Grönwall's inequality gives $u \to i$ on each bounded interval as $\varepsilon \to 0$. This is step 2 of the proof of @thm:lvco-planar-monotone, with $n$ coordinates. So $i \ge 0$. As $(s_j + i_j)' = -\gamma_j i_j \le 0$, the solution stays in the compact set where $s, i \ge 0$ and $s_j + i_j \le 1$. By @thm:exu-blowup it exists for all $t \ge 0$.

The functions $s_j$ and $s_j + i_j$ decrease and are $\ge 0$, so they have limits, and so does $i_j$. Also $\gamma_j \int_0^\infty i_j = 1 - \lim (s_j + i_j) \le 1$, so the limit of $i_j$ is $0$, and $\gamma_j \int_0^\infty i_j = 1 - s_j^\infty = z_j$. Now $(\ln s_i)' = -\sum_j \beta_{ij} i_j$ gives
$$ \ln \frac{1 - \delta_i}{s_i(t)} = \sum_{j=1}^n \beta_{ij} \int_0^t i_j \to \sum_{j=1}^n K_{ij} z_j . $$
So $s_i^\infty = (1 - \delta_i) e^{-(K z)_i} > 0$, which is part 1.

*Part 2.* Part 1 gives $1 - z_i \le e^{-(K z)_i}$, so $z(\delta)$ is a supersolution. Also $z_i(\delta) \ge \delta_i$, since $s_i$ decreases, so $z(\delta) \ne 0$. Let $\delta^{(k)} \to 0$ be a sequence such that $z(\delta^{(k)})$ converges to some $\zeta$. In the limit, part 1 gives $\zeta = G(\zeta)$. If $\rho(K) \le 1$, part 2 of @thm:sirm-final-groups gives $\zeta = 0$. If $\rho(K) > 1$, part 3 gives $z(\delta^{(k)}) \ge z^*$, so $\zeta \ge z^*$, $\zeta \ne 0$, and $\zeta = z^*$. The vectors $z(\delta)$ lie in the compact set $[0, 1]^n$, and every convergent sequence of them has the same limit. So $z(\delta)$ tends to this limit.
:::

So the first infections may all lie in one group. In the limit of a small start, the final size of each group depends only on $K$.

::: example ex:sirm-two-groups (Active and careful people)
Let the town have two halves, $\pi_1 = \pi_2 = 1/2$, with the activities $a_1 = 2$ and $a_2 = 1$. A person of group $i$ meets others at a rate proportional to $a_i$, and meets people of group $j$ in proportion to $a_j \pi_j$. With $\gamma_1 = \gamma_2$ and a suitable unit of contact rate this gives $K_{ij} = a_i a_j \pi_j$:
$$ K = \begin{pmatrix} 2 & 1 \\ 1 & 0.5 \end{pmatrix} . $$
The matrix has rank $1$ and the trace $2.5$, so $R_0 = \rho(K) = 2.5 = \sum_j a_j^2 \pi_j$. Since $(K z)_i = a_i \theta$ with $\theta = \sum_j a_j \pi_j z_j$, the solution has $z_i = 1 - e^{-a_i \theta}$, where $\theta > 0$ solves
$$ \theta = \big( 1 - e^{-2\theta} \big) + \tfrac12 \big( 1 - e^{-\theta} \big) . $$
This gives $\theta = 1.2852$, $z_1 = 0.92349$ and $z_2 = 0.72340$. In all, $0.82345$ of the town is infected. A town of equal people with the same $R_0 = 2.5$ has the final size $0.8926$ by @eq:sirm-final-size.

A numerical solution of @eq:sirm-groups with $\gamma = 1$ and a start $\delta$ only in the careful group shows the limit of @cor:sirm-final-groups:

| $\delta_2$ | $z_1(\delta)$ | $z_2(\delta)$ |
| --- | --- | --- |
| $10^{-2}$ | $0.9238$ | $0.7267$ |
| $10^{-4}$ | $0.92350$ | $0.72344$ |
| $10^{-6}$ | $0.923495$ | $0.723404$ |
:::

The active people catch the infection first and pass it on more often. When they are immune, the rest of the town meets fewer infectious people. So unequal activity lowers the final size, although it raises $R_0$. If all people had the mean activity $1.5$, then $R_0 = 2.25$, and the final size would be $0.8534$. Section 4.8 returns to this effect.

::: pitfall pit:sirm-mean-group (The final size of the average person)
The formula $1 - z = e^{-R_0 z}$ of @prop:sirm-final-equation holds for one group. With $R_0 = 2.5$ it gives $0.8926$ for the town of @ex:sirm-two-groups, while the groups give $0.82345$. Do not put the $R_0$ of a mixed population into the formula for equal people.
:::

::: check chk:sirm-groups
1. Let $K = \begin{pmatrix} 0 & k \\ k & 0 \end{pmatrix}$ with $k > 0$, for two groups that only infect each other. Find $\rho(K)$, and show that $z_1 = z_2$ solves $1 - z = e^{-k z}$.
2. Check $z_1 = 0.92349$ and $z_2 = 0.72340$ in @ex:sirm-two-groups from $\theta = 1.2852$.
3. Where does the comparison in part 3 of the proof use $G(z^*) = z^*$, and not only $G(z^*) \le z^*$?
:::
