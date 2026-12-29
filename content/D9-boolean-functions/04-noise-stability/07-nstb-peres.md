---
title: Peres's theorem for halfspaces
---

The majority is noise stable: by @thm:nstb-majority, for a small fixed $\delta$ its noise sensitivity is about $\frac{2}{\pi} \sqrt{\delta}$ for all large $n$. Many rules of real elections give the voters different weights. Peres proved that every such rule is noise stable, with a bound of the same form $C \sqrt{\delta}$ for all $n$.

::: definition def:nstb-halfspace (Linear threshold function) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
A function $f \colon \{-1, 1\}^n \to \{-1, 1\}$ is a **linear threshold function**, or a **halfspace**, if there are real numbers $a_0, a_1, \dots, a_n$ with $a_0 + a_1 x_1 + \dots + a_n x_n \ne 0$ for all $x$ in the cube and
$$ f(x) = \operatorname{sgn}(a_0 + a_1 x_1 + \dots + a_n x_n) . $$
:::

The name comes from the halfspace $\{t \in \mathbb{R}^n : a_0 + \sum_i a_i t_i > 0\}$, which holds the points where $f = 1$. Dictators, constants and the majority of an odd number of voters are halfspaces. If the sum is $0$ at some points, a small increase of $a_0$ makes it nonzero and keeps all the values, since $\operatorname{sgn} 0 = 1$. A halfspace is *unate*: in the coordinate $i$ it is increasing if $a_i > 0$, decreasing if $a_i < 0$, and constant if $a_i = 0$.

::: theorem thm:nstb-peres (Peres's theorem) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f$ be a linear threshold function, let $0 < \delta \le \frac{1}{2}$ and $m = \lfloor 1/\delta \rfloor$. Then
$$ \operatorname{NS}_\delta[f] \le \frac{1}{\sqrt{m}} \le \sqrt{\frac{3\delta}{2}} . $$ {#eq:nstb-peres}
:::

The proof follows this plan.

1. $\operatorname{NS}_\delta$ increases with $\delta$, so it is enough to bound $\operatorname{NS}_{1/m}$.
2. Put the $n$ bits into $m$ random groups, with random signs, and flip one whole group. This makes a correlated pair with $\delta = \frac{1}{m}$.
3. With the groups and signs fixed, $f$ becomes a halfspace $g$ of $m$ bits, and the flip of one group is the flip of one bit of $g$.
4. So $\operatorname{NS}_{1/m}[f]$ is a mean of $\frac{1}{m} \mathbf{I}[g]$, and the total influence of an increasing function of $m$ bits is at most $\sqrt{m}$.
5. Compare $\frac{1}{\sqrt{m}}$ with $\sqrt{\delta}$.

::: proof
*Step 1.* By @eq:nstb-sensitivity, $\operatorname{NS}_\delta[f] = \frac{1}{2} \sum_k (1 - (1 - 2\delta)^k) W^k[f]$. For $0 \le \delta \le \frac{1}{2}$, the number $1 - 2\delta$ lies in $[0, 1]$ and decreases with $\delta$, so each term increases with $\delta$. Since $m \le 1/\delta$, we have $\delta \le \frac{1}{m} \le \frac{1}{2}$, and $\operatorname{NS}_\delta[f] \le \operatorname{NS}_{1/m}[f]$.

*Step 2.* Take independent random objects: a map $\pi \colon [n] \to [m]$ with independent values $\pi(i)$, uniform on $[m]$; a uniform $z \in \{-1, 1\}^n$; a uniform $w \in \{-1, 1\}^m$; and a uniform $J \in [m]$. Let $w'$ be $w$ with the coordinate $J$ changed. Put $x_i = z_i w_{\pi(i)}$ and $x'_i = z_i w'_{\pi(i)}$. So $x'$ is $x$ with all the bits of the group $\pi^{-1}(J)$ changed, as in @fig:nstb-groups.

We show that $(x, x')$ is a $(1 - \frac{2}{m})$-correlated pair. Fix $w$ and $J$. Then the pairs $(z_i, \pi(i))$ are independent for different $i$, and so are the pairs $(x_i, x'_i)$, which are functions of them. Given $\pi(i)$, the bit $x_i = z_i w_{\pi(i)}$ is uniform, since $z_i$ is. So $x_i$ is independent of $\pi(i)$, and $x'_i = -x_i$ exactly when $\pi(i) = J$, an event of probability $\frac{1}{m}$. This law does not depend on $w$ and $J$. So $\Pr[x_i = a, x'_i = b]$ is $\frac{1}{2}(1 - \frac{1}{m})$ for $b = a$ and $\frac{1}{2m}$ for $b = -a$. These are the numbers of @eq:nstb-correlated with $\rho = 1 - \frac{2}{m}$, so
$$ \operatorname{NS}_{1/m}[f] = \Pr[f(x) \ne f(x')] . $$

*Step 3.* Let $f(x) = \operatorname{sgn}(a_0 + \sum_i a_i x_i)$. Fix $\pi$ and $z$, and let $g(w) = f(x)$. Then
$$ g(w) = \operatorname{sgn} \Big( a_0 + \sum_{j=1}^m b_j w_j \Big) , \qquad b_j = \sum_{i \colon \pi(i) = j} a_i z_i . $$
The sum is never $0$, since it is the sum of $f$ at the point $x$ of the cube. So $g$ is a halfspace on $m$ bits, and $f(x') = g(w')$. Since $w$ and $J$ are uniform and independent of $\pi$ and $z$,
$$ \Pr[f(x) \ne f(x') \mid \pi, z] = \frac{1}{m} \sum_{j=1}^m \Pr[g(w) \ne g(w^{\oplus j})] = \frac{1}{m} \mathbf{I}[g] , $$
where $w^{\oplus j}$ is $w$ with the coordinate $j$ changed.

*Step 4.* Let $\sigma_j = -1$ if $b_j < 0$ and $\sigma_j = 1$ otherwise. The function $g^+(w) = g(\sigma_1 w_1, \dots, \sigma_m w_m) = \operatorname{sgn}(a_0 + \sum_j |b_j| w_j)$ is increasing. The map $w \mapsto (\sigma_j w_j)_j$ is a bijection of the cube, and it takes the pairs $w$, $w^{\oplus j}$ to pairs of the same form. So $\operatorname{Inf}_j[g^+] = \operatorname{Inf}_j[g]$. By @prop:infl-monotone and part 1 of @thm:infl-majority,
$$ \mathbf{I}[g] = \sum_{j=1}^m \hat{g^+}(\{j\}) \le \mathbb{E}|w_1 + \dots + w_m| \le \sqrt{\mathbb{E}[(w_1 + \dots + w_m)^2]} = \sqrt{m} , $$
by @thm:cauchy-schwarz-expectation and $\mathbb{E}[w_j w_k] = 0$ for $j \ne k$. With Step 3, $\Pr[f(x) \ne f(x') \mid \pi, z] \le m^{-1/2}$. Take the mean over $\pi$ and $z$, and use Steps 1 and 2. This gives the first bound of @eq:nstb-peres.

*Step 5.* From $m \le 1/\delta < m + 1$ we get $\delta > \frac{1}{m + 1} \ge \frac{2}{3m}$, where the last step is $3m \ge 2m + 2$, true for $m \ge 2$. So $\frac{1}{m} < \frac{3\delta}{2}$, and the second bound follows.
:::

::: figure fig:nstb-groups {fig=d9-nstb-groups width=0.9}
The random groups in the proof of @thm:nstb-peres, with $n = 12$ bits and $m = 4$ groups. The map $\pi$ puts each bit in one group, and the random signs $z_i$ are shown under the bits. Changing the group bit $w_3$ changes every bit of group 3 at once, so the halfspace sees only the four group bits.
:::

The constant $\sqrt{3/2} \approx 1.22$ is not the best one for small $\delta$. Step 4 bounds $\mathbf{I}[g]$ by $\mathbb{E}|w_1 + \dots + w_m|$, which is about $\sqrt{2m/\pi}$ for large $m$. So for small $\delta$ the bound is about $\sqrt{2/\pi} \, \sqrt{\delta} \approx 0.80 \sqrt{\delta}$ [@odonnell2014, Remark 5.36]. For the majority, with a small fixed $\delta$ and all large $n$, the value is about $\frac{2}{\pi} \sqrt{\delta} \approx 0.64 \sqrt{\delta}$.

::: example ex:nstb-weighted (A weighted vote)
Five voters have the weights $3, 2, 2, 1, 1$, and $f(x) = \operatorname{sgn}(3 x_1 + 2 x_2 + 2 x_3 + x_4 + x_5)$. The weights sum to $9$, an odd number, so the sum is never $0$. A program computes the coefficients of $f$. The mean is $0$, and the weights at the levels 1, 3 and 5 are $\frac{45}{64}$, $\frac{9}{32}$ and $\frac{1}{64}$. The influences are $\frac{5}{8}$, $\frac{3}{8}$, $\frac{3}{8}$, $\frac{1}{8}$ and $\frac{1}{8}$, so voter 1 has the most power. At $\delta = \frac{1}{10}$, $\operatorname{NS}_{1/10}[f] = \frac{14419}{100000} = 0.14419$. The bound @eq:nstb-peres gives $10^{-1/2} = 0.31623$.

The majority $\mathrm{Maj}_5$ has the same weight $\frac{45}{64}$ at level 1, but $\operatorname{NS}_{1/10}[\mathrm{Maj}_5] = \frac{15571}{100000} = 0.15571$. So this weighted vote is more stable than the majority of the same five voters. It also gives a circle less often: under impartial culture its result is rational with probability $\frac{605}{648}$, and for $\mathrm{Maj}_5$ the value is $\frac{67}{72} = \frac{603}{648}$.
:::

::: check chk:nstb-peres

1. Is the parity $\chi_{[2]} = x_1 x_2$ a halfspace? Use its values at the four points.
2. What does @eq:nstb-peres give for $\delta = \frac{1}{4}$?
3. In Step 2, why must the signs $z_i$ be random?
:::
