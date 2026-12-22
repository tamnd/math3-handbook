---
title: Hereditary discrepancy
---

A system can have discrepancy 0 for a reason that is easy to break. Take any system $(T_1, \dots, T_m)$ on $[n]$, and let $S_i = T_i \cup \{j + n : j \in T_i\}$ on $[2n]$. Give the copy $j + n$ of each point the opposite color; then every sum is 0. If we delete the copies, the old system comes back, with its own discrepancy.

For a system $\mathcal{S} = (S_1, \dots, S_m)$ on $X$ and a nonempty set $J \subseteq X$, the restriction $\mathcal{S}|_J$ is the system $(S_1 \cap J, \dots, S_m \cap J)$ on $J$.

::: definition def:dsc-hereditary (Hereditary and linear discrepancy)
Let $\mathcal{S} = (S_1, \dots, S_m)$ be a set system on $[n]$, with $n, m \ge 1$. The **hereditary discrepancy** of $\mathcal{S}$ is
$$ \operatorname{herdisc}(\mathcal{S}) = \max_{J} \operatorname{disc}(\mathcal{S}|_J) , $$
the maximum over all nonempty sets $J \subseteq [n]$. The **linear discrepancy** of $\mathcal{S}$ is
$$ \operatorname{lindisc}(\mathcal{S}) = \max_{w \in [-1, 1]^n} \; \min_{x \in \{-1, 1\}^n} \; \max_i \Bigl\lvert \sum_{j \in S_i} (x_j - w_j) \Bigr\rvert . $$ {#eq:dsc-lindisc}
:::

::: lean def:dsc-hereditary
:::

The maximum over $w$ exists: the minimum over the finitely many $x$ is a continuous function of $w$ on the closed cube $[-1, 1]^n$.

The linear discrepancy asks how well we can round a vector $w$ with entries in $[-1, 1]$ to a vector of signs, with a small error on every set. The choice $w = 0$ gives $\operatorname{disc}(\mathcal{S}) \le \operatorname{lindisc}(\mathcal{S})$, and $J = [n]$ gives $\operatorname{disc}(\mathcal{S}) \le \operatorname{herdisc}(\mathcal{S})$. In the example above, $\operatorname{disc} = 0$ but $\operatorname{herdisc}$ is at least the discrepancy of the old system.

::: example ex:dsc-herdisc-intervals (Intervals again)
Let $\mathcal{S}$ be the intervals of $[n]$ of @ex:dsc-intervals, and let $J = \{j_1 < j_2 < \dots < j_k\}$. Each interval of $[n]$ meets $J$ in a set of consecutive points $j_a, \dots, j_b$, or in no point. The coloring that alternates along $j_1, j_2, \dots$ gives each such set the sum 0 or $\pm 1$. A one-point interval has the sum $\pm 1$ under every coloring, so $\operatorname{herdisc}(\mathcal{S}) = 1$.
:::

## Rounding with hereditary discrepancy

Lovász, Spencer and Vesztergombi proved that a small hereditary discrepancy gives a good rounding of every vector [@lovaszspencervesztergombi1986]. The proof rounds one binary digit at a time.

::: theorem thm:dsc-lindisc (Lovász, Spencer and Vesztergombi) {lean="none: a rounding argument over binary digits; the proof is long"}
Every set system $\mathcal{S}$ on $[n]$, with $n, m \ge 1$, has $\operatorname{lindisc}(\mathcal{S}) \le 2 \operatorname{herdisc}(\mathcal{S})$.
:::

::: proof
Let $H = \operatorname{herdisc}(\mathcal{S})$, and for $x \in \{-1, 1\}^n$ and $w \in [-1, 1]^n$ write $E(x, w) = \max_i \lvert \sum_{j \in S_i} (x_j - w_j) \rvert$. Let $D_k$ be the set of vectors in $[-1, 1]^n$ whose entries are integer multiples of $2^{-k}$. We prove by induction on $k$: each $w \in D_k$ has an $x$ with $E(x, w) \le (2 - 2^{-k}) H$.

For $k = 0$ the entries of $w$ are $-1$, $0$ or $1$. Let $x_j = w_j$ where $w_j = \pm 1$, and let $J$ be the set of the $j$ with $w_j = 0$. If $J$ is empty, then $E(x, w) = 0$. Otherwise color $J$ by a coloring of $\mathcal{S}|_J$ with discrepancy at most $H$. Then $\sum_{j \in S_i} (x_j - w_j) = x(S_i \cap J)$, so $E(x, w) \le H$.

Let $k \ge 1$ and $w \in D_k$. Let $J$ be the set of the $j$ such that $w_j$ is an odd multiple of $2^{-k}$. If $J$ is empty, then $w \in D_{k-1}$, and the claim for $k - 1$ gives it for $k$. Otherwise let $z$ be a coloring of $\mathcal{S}|_J$ with discrepancy at most $H$, and let $z_j = 0$ for $j \notin J$. Let $w' = w + 2^{-k} z$. Each $w_j$ with $j \in J$ lies strictly between $-1$ and $1$, so $\lvert w_j \rvert \le 1 - 2^{-k}$, and $w'$ is in $[-1, 1]^n$. Its entries are even multiples of $2^{-k}$, so $w' \in D_{k-1}$. By the claim for $k - 1$, some $x$ has $E(x, w') \le (2 - 2^{-k+1}) H$. Then
$$ \sum_{j \in S_i} (x_j - w_j) = \sum_{j \in S_i} (x_j - w_j') + 2^{-k} z(S_i \cap J) , $$
so $E(x, w) \le (2 - 2^{-k+1}) H + 2^{-k} H = (2 - 2^{-k}) H$.

Now let $w \in [-1, 1]^n$ be any vector, and let $k \ge 0$. Rounding each entry to a nearest multiple of $2^{-k}$ gives $w^{(k)} \in D_k$ with $\lvert w_j - w^{(k)}_j \rvert \le 2^{-k}$. By the claim some $x$ has $E(x, w) \le E(x, w^{(k)}) + n 2^{-k} \le 2H + n 2^{-k}$. There are only $2^n$ vectors $x$, so one of them works for infinitely many $k$. This $x$ has $E(x, w) \le 2H$. So the minimum in @eq:dsc-lindisc is at most $2H$ for each $w$.
:::

For the intervals of @ex:dsc-herdisc-intervals the theorem gives $\operatorname{lindisc} \le 2$.

## Arithmetic progressions

An arithmetic progression in $[n]$ is a set $\{a, a + d, \dots, a + (k - 1) d\} \subseteq [n]$ with $k \ge 1$ and $d \ge 1$. Let $\mathcal{P}_n$ be the system of all arithmetic progressions in $[n]$, each set listed once.

::: proposition prop:dsc-progressions (Progressions and a random coloring) {lean="none: rests on thm:dsc-random"}
For each $n \ge 1$ the system $\mathcal{P}_n$ has at most $n^3$ sets, and $\operatorname{disc}(\mathcal{P}_n) \le \sqrt{6 n \ln(2n)}$.
:::

::: proof
There are $n$ sets with one point. A progression with $k \ge 2$ points has a first point $a \le n$, a step $d \le n - 1$ and a number $k \le n$ of points, and these three numbers determine it. So $\lvert \mathcal{P}_n \rvert \le n + n^2 (n - 1) \le n^3$. @thm:dsc-random with $m \le n^3$ gives the bound $\sqrt{2 n \ln(2 n^3)}$. Since $2 n^3 \le (2n)^3$, this is at most $\sqrt{6 n \ln(2n)}$.
:::

For $n = 4$ there are 13 progressions, and for $n = 5$ there are 22 (@exr:dsc-progression-count). @fig:dsc-progressions shows a random coloring of $[64]$ and its worst progression.

::: figure fig:dsc-progressions {fig=d4-dsc-progressions width=1}
A uniform random coloring of $[64]$ (seed 3), with dark cells for $+1$ and light cells for $-1$. The dots mark the worst of the 7888 arithmetic progressions in $[64]$, the progression $25, 27, \dots, 61$ with 19 points and the sum 13. The bounds of @prop:dsc-progressions are $\sqrt{2 n \ln(2m)} = 35.17$ with $m = 7888$, and $\sqrt{6 n \ln(2n)} = 43.16$.
:::

A random coloring is far from the truth here. Roth proved a lower bound of a smaller order.

::: proposition prop:dsc-roth (Roth) {lean="none: Roth's lower bound uses Fourier analysis; the proof is long"}
There is a constant $c > 0$ such that $\operatorname{disc}(\mathcal{P}_n) \ge c \, n^{1/4}$ for every $n \ge 1$.
:::

We state this result without proof [@roth1964]. Roth's proof uses Fourier analysis on the integers. Matoušek and Spencer proved in 1996 that $\operatorname{disc}(\mathcal{P}_n) \le C n^{1/4}$ for a constant $C$ [@matousekspencer1996]. Their proof uses partial colorings, as in @sec:dsc-partial. So $\operatorname{disc}(\mathcal{P}_n)$ is of order $n^{1/4}$.

::: check chk:dsc-hereditary
1. Let $\mathcal{S}$ be the system of one set $S_1 = [n]$. Find $\operatorname{herdisc}(\mathcal{S})$.
2. In the proof of @thm:dsc-lindisc for $k = 1$, let $n = 3$, $S_1 = [3]$ and $w = (1/2, 1/2, 0)$. Find $J$, a coloring $z$, the vector $w'$, and a final $x$ with $E(x, w) \le 3H/2$.
3. List the 13 arithmetic progressions in $[4]$.
:::
