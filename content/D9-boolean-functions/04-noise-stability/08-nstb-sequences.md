---
title: Noise sensitive sequences
---

A single function has some noise stability. To speak of rules that resist noise, or that lose all their information under noise, we need a sequence of functions with more and more bits. Benjamini, Kalai and Schramm introduced these words in 1999 to study percolation.

::: definition def:nstb-sensitive (Noise sensitive and noise stable sequences) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f_m \colon \{-1, 1\}^{n_m} \to \{-1, 1\}$ for $m = 1, 2, \dots$, and let $(x, y)$ be a $\rho$-correlated pair on $\{-1, 1\}^{n_m}$.

1. The sequence is *noise sensitive* if $\operatorname{Cov}(f_m(x), f_m(y)) \to 0$ as $m \to \infty$, for each $\rho \in (0, 1)$.
2. The sequence is *noise stable* if $\sup_m \operatorname{NS}_\delta[f_m] \to 0$ as $\delta \to 0$.
:::

Both $x$ and $y$ are uniform, so $\mathbb{E}[f_m(x)] = \mathbb{E}[f_m(y)] = \hat{f}_m(\emptyset)$, and by @eq:nstb-stability
$$ \operatorname{Cov}(f_m(x), f_m(y)) = \operatorname{Stab}_\rho[f_m] - \hat{f}_m(\emptyset)^2 = \sum_{k \ge 1} \rho^k W^k[f_m] . $$ {#eq:nstb-covariance}
So a noise sensitive sequence makes $f_m(y)$ almost independent of $f_m(x)$, however small the noise. Write $W^{[1, k]}[f] = \sum_{j=1}^{k} W^j[f]$ and $W^{> k}[f] = \sum_{j > k} W^j[f]$.

::: proposition prop:nstb-sensitive (Sensitivity and the weights) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $(f_m)$ be a sequence of Boolean functions.

1. It is noise sensitive if and only if $W^{[1, k]}[f_m] \to 0$ as $m \to \infty$, for each $k \ge 1$.
2. It is noise stable if and only if for each $\varepsilon > 0$ there is a $k$ with $W^{> k}[f_m] \le \varepsilon$ for all $m$.
:::

::: proof
*Part 1.* Fix $\rho \in (0, 1)$. All terms of @eq:nstb-covariance are at least $0$. If the sequence is noise sensitive, then $\rho^k W^{[1, k]}[f_m] \le \operatorname{Cov}(f_m(x), f_m(y)) \to 0$, so $W^{[1, k]}[f_m] \to 0$. Conversely, the terms with $j > k$ sum to at most $\rho^{k+1}$, since the weights sum to $1$. So the covariance is at most $W^{[1, k]}[f_m] + \rho^{k+1}$, and its upper limit as $m \to \infty$ is at most $\rho^{k+1}$. This holds for each $k$, so the limit is $0$.

*Part 2.* Suppose that the condition holds. Let $\varepsilon > 0$, and take its $k$; we may take $k \ge 1$. For $0 < \delta \le \frac{1}{2}$ and $j \ge 1$, Bernoulli's inequality gives $1 - (1 - 2\delta)^j \le 2 j \delta$. By @eq:nstb-sensitivity, with the terms $j \le k$ and $j > k$ apart,
$$ \operatorname{NS}_\delta[f_m] \le \frac{1}{2} \big( 2 k \delta + W^{> k}[f_m] \big) \le k \delta + \frac{\varepsilon}{2} \quad \text{for all } m . $$
So $\sup_m \operatorname{NS}_\delta[f_m] \le \varepsilon$ for $\delta \le \varepsilon / (2k)$. Conversely, suppose that the sequence is noise stable. Let $\varepsilon > 0$, and take $\delta \in (0, \frac{1}{2}]$ with $\operatorname{NS}_\delta[f_m] \le \frac{\varepsilon}{4}$ for all $m$. Let $k \ge \frac{1}{2\delta}$. For $j > k$, $(1 - 2\delta)^j \le e^{-2\delta j} \le e^{-1} < \frac{1}{2}$, so each such term of @eq:nstb-sensitivity is at least $\frac{1}{4} W^j[f_m]$. So $\frac{1}{4} W^{> k}[f_m] \le \operatorname{NS}_\delta[f_m] \le \frac{\varepsilon}{4}$.
:::

So a noise sensitive sequence moves its weight away from each bounded set of levels $1, \dots, k$. A noise stable sequence keeps its weight on a bounded set of levels, uniformly in $m$. A sequence with $\operatorname{Var}[f_m] = 1 - \hat{f}_m(\emptyset)^2$ bounded below by a positive number cannot be both. Here are the main examples.

1. The dictators are noise stable, and so are the majorities, by @thm:nstb-peres: $\operatorname{NS}_\delta[\mathrm{Maj}_n] \le \sqrt{3\delta/2}$ for all $n$. They are not noise sensitive, since $W^1[\mathrm{Maj}_n] \to \frac{2}{\pi}$.
2. The parities $\chi_{[m]}$ are noise sensitive, since $W^{[1, k]}[\chi_{[m]}] = 0$ for $m > k$. They are not noise stable, since $\operatorname{NS}_\delta[\chi_{[m]}] = \frac{1}{2}(1 - (1 - 2\delta)^m) \to \frac{1}{2}$.

The next two examples are increasing, like the majority. The tribes are nearly balanced, and the recursive majority is balanced. But both are noise sensitive.

::: example ex:nstb-tribes (Tribes are noise sensitive)
Let $f_w = \mathrm{Tribes}_{w, s}$ with $s = s_w$ as in @prop:infl-tribes, and let $(x, y)$ be a $\rho$-correlated pair with $0 < \rho < 1$. Let $p = 2^{-w}$ and $P = (1 - p)^s = \Pr[f_w = 1]$, by @eq:infl-tribes. One tribe is all $-1$ in both $x$ and $y$ with the probability $q = (\frac{1 + \rho}{4})^w$, by @eq:nstb-correlated. So by inclusion and exclusion, one tribe is all $-1$ in $x$ or in $y$ with the probability $2p - q$. The tribes are independent, so $f_w(x) = f_w(y) = 1$ with the probability $A = (1 - 2p + q)^s$. A short count gives $\operatorname{Cov}(f_w(x), f_w(y)) = 4A - 4P^2$, and $P^2 = (1 - 2p + p^2)^s$. Since $q \ge p^2$ and $u^s - v^s \le s(u - v)$ for $0 \le v \le u \le 1$,
$$ \begin{aligned} 0 \le \operatorname{Cov}(f_w(x), f_w(y)) &\le 4 s (q - p^2) \\ &\le 4 s p \Big( \frac{1 + \rho}{2} \Big)^w \le 4 \ln 2 \, \Big( \frac{1 + \rho}{2} \Big)^w , \end{aligned} $$
by part 1 of @prop:infl-tribes. This tends to $0$, so the tribes are noise sensitive. A program evaluates $4A - 4P^2$ at $\rho = \frac{1}{2}$:

| $w$ | $2$ | $6$ | $10$ | $14$ | $18$ |
| --- | --- | --- | --- | --- | --- |
| $\operatorname{Cov}$ | $0.376$ | $0.122$ | $0.039$ | $0.0124$ | $0.0039$ |

Each step of $4$ in $w$ divides the value by about $3$, close to $(\frac{4}{3})^4 = 3.16$.
:::

::: example ex:nstb-recursive (The recursive majority)
Let $R_h$ on $3^h$ bits be the recursive majority of @exr:infl-recursive-majority, with $R_0(x_1) = x_1$. Each $R_h$ is odd, so its mean is $0$. Let $(x, y)$ be a $\rho$-correlated pair. Let $x^{(1)}, x^{(2)}, x^{(3)}$ be the three blocks of $3^{h-1}$ bits of $x$. They have no bit in common. So the pairs $(R_{h-1}(x^{(j)}), R_{h-1}(y^{(j)}))$ of the three blocks are independent. Each has uniform values and the correlation $\operatorname{Stab}_\rho[R_{h-1}]$, so it is a correlated pair of single bits. By @ex:nstb-majority-three,
$$ \operatorname{Stab}_\rho[R_h] = \varphi(\operatorname{Stab}_\rho[R_{h-1}]) , \qquad \varphi(t) = \frac{3t + t^3}{4} . $$
For $0 < t < 1$, $0 < \varphi(t) < t$, since $\varphi(t) - t = (t^3 - t)/4$. So the values decrease to a fixed point of $\varphi$ in $[0, \rho)$. The fixed points are $0$ and $\pm 1$, so $\operatorname{Stab}_\rho[R_h] \to 0$, and the recursive majority is noise sensitive. A program gives at $\rho = 0.8$, that is $\delta = 0.1$:

| $h$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| $\operatorname{Stab}_{0.8}[R_h]$ | $0.728$ | $0.64246$ | $0.54814$ | $0.45227$ |
| $\operatorname{NS}_{0.1}[R_h]$ | $0.136$ | $0.17877$ | $0.22593$ | $0.27386$ |

The exact values for $h = 2$ are $\frac{1254799}{1953125}$ and $\frac{349163}{1953125}$.
:::

::: example ex:nstb-neither (A sequence of neither kind)
Let $f_m(x) = x_1$ if $x_2 = 1$, and $f_m(x) = x_3 x_4 \cdots x_{m+2}$ if $x_2 = -1$. Then $f_m = \frac{1}{2}(x_1 + x_1 x_2 + \chi_P - x_2 \chi_P)$ with $\chi_P = x_3 \cdots x_{m+2}$. Each of the four terms has the weight $\frac{1}{4}$, at the levels $1$, $2$, $m$ and $m + 1$. By part 1 of @prop:nstb-sensitive the sequence is not noise sensitive, since $W^1[f_m] = \frac{1}{4}$ for $m \ge 2$. By part 2 it is not noise stable, since $W^{> k}[f_m] \ge \frac{1}{2}$ for $m > k$.
:::

::: remark rem:nstb-least-stable (Is the majority the least stable halfspace?)
@ex:nstb-weighted shows a halfspace that is more stable than $\mathrm{Maj}_5$. Benjamini, Kalai and Schramm conjectured that the majority is always the least stable: for odd $n$, every linear threshold function $f$ on $n$ bits has $\operatorname{Stab}_\rho[f] \ge \operatorname{Stab}_\rho[\mathrm{Maj}_n]$ for all $\rho \in [0, 1]$. O'Donnell's book reports a counterexample with $n = 5$ by Gopi and others [@odonnell2014]. Jain gave a halfspace on $5$ bits with a smaller stability than $\mathrm{Maj}_5$ for small $\rho$ [@jain2017]. In 2026, Kamath, Kumar and Manurangsi treated halfspaces with the mean $0$ and odd $n \ge 5$ [@kamathkumarmanurangsi2026]. The conjecture holds for $\rho$ close to $1$ and fails for smaller $\rho$, and they found the border up to a small gap. By their paper, Biswas and Sarkar had proved the case $n \le 3$ in 2023. The paper of Kamath, Kumar and Manurangsi is a preprint. O'Donnell proposes a weaker form in its place: $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho$ for every halfspace $f$ and every $\rho \in [0, 1]$.
:::

One question is left: how does weight on low degrees help to find $f$ from examples? Chapter 5 answers it.

::: check chk:nstb-sequences

1. Is the sequence of the anti-dictators $-x_1$ noise stable?
2. Show from @eq:nstb-covariance that the covariance is at least $0$ for $\rho \in (0, 1)$.
3. Why must a noise sensitive and noise stable sequence have $\operatorname{Var}[f_m] \to 0$?
:::
