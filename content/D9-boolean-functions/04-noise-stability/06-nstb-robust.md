---
title: Almost no circles
---

Arrow's theorem asks for no circle at all. A designer of voting rules can accept a small chance of a circle. Is a rule with few circles close to a dictator? The formula of Kalai gives a first answer: such a rule has almost all its weight at level 1.

::: proposition prop:nstb-robust (Few circles force weight at level 1) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ decide each of the three pairs. Under impartial culture,

1. $\Pr[\text{rational}] \le \frac{7}{9} + \frac{2}{9} W^1[f]$;
2. so if the result is rational with probability at least $1 - \varepsilon$, then $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$;
3. and then, with $\ell(x) = \sum_{i=1}^n \hat{f}(\{i\}) x_i$, $\Pr[f(x) \ne \operatorname{sgn} \ell(x)] \le \frac{9}{2} \varepsilon$.
:::

::: proof
*Part 1.* For $k \ne 1$, $(-\frac{1}{3})^k \ge -\frac{1}{27}$: for even $k$ the number is positive, and for odd $k \ge 3$ its absolute value is at most $\frac{1}{27}$. So by @eq:nstb-stability and Parseval's identity $\sum_k W^k[f] = 1$,
$$ \operatorname{Stab}_{-1/3}[f] \ge -\frac{1}{3} W^1[f] - \frac{1}{27} \big( 1 - W^1[f] \big) . $$
Put this into @eq:nstb-kalai: $\Pr[\text{rational}] \le \frac{3}{4} + \frac{1}{4} W^1[f] + \frac{1}{36} (1 - W^1[f]) = \frac{7}{9} + \frac{2}{9} W^1[f]$.

*Part 2.* By part 1, $1 - \varepsilon \le \frac{7}{9} + \frac{2}{9} W^1[f]$. Multiply by $\frac{9}{2}$ and subtract $\frac{7}{2}$.

*Part 3.* If $f(x) \ne \operatorname{sgn} \ell(x)$, then $f(x)$ and $\ell(x)$ lie on two sides of $0$, or $\ell(x) = 0$. In each case $|f(x) - \ell(x)| \ge 1$. So $\mathbf{1}[f(x) \ne \operatorname{sgn} \ell(x)] \le (f(x) - \ell(x))^2$. The function $f - \ell$ has the coefficients of $f$ outside level 1, so by Parseval's identity $\mathbb{E}[(f - \ell)^2] = 1 - W^1[f] \le \frac{9}{2} \varepsilon$ by part 2.
:::

So a rule with few circles agrees with a linear threshold function (@def:nstb-halfspace), the sign of its level-1 part, except on a set of probability at most $\frac{9}{2} \varepsilon$. A program checks part 1 for all $256$ Boolean functions on $3$ bits. Is such an $f$ also close to a dictator or to an anti-dictator? Yes. Chapter 6 proves the theorem of Friedgut, Kalai and Naor: a Boolean $f$ with $W^1[f] \ge 1 - \varepsilon$ agrees with $x_i$ or $-x_i$, for some $i$, except on a set of probability $O(\varepsilon)$.

Part 1 also bounds the rules that treat all voters alike. The next corollary compares them with @cor:nstb-guilbaud.

::: corollary cor:nstb-alike (Rules that treat the voters alike) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
For each $n \ge 1$, let $f_n \colon \{-1, 1\}^n \to \{-1, 1\}$ have all the coefficients $\hat{f}_n(\{i\})$ equal, and let $f_n$ decide each of the three pairs. Under impartial culture,
$$ \limsup_{n \to \infty} \Pr[\text{rational}] \le \frac{7}{9} + \frac{4}{9\pi} = 0.91925 \ldots $$
:::

::: proof
Let $s_n = x_1 + \dots + x_n$. All the coefficients at level 1 are equal to $c = \frac{1}{n} \sum_i \hat{f}_n(\{i\})$, so $W^1[f_n] = n c^2 = \frac{1}{n} (\sum_i \hat{f}_n(\{i\}))^2$. By part 1 of @thm:infl-majority, $|\sum_i \hat{f}_n(\{i\})| \le \mathbb{E}|s_n|$: apply it to $f_n$ and to $-f_n$. For odd $n$, the majority gives equality there, since $\mathrm{Maj}_n(x) \, s_n = |s_n|$. Also $\widehat{\mathrm{Maj}_n}(\{i\}) = \operatorname{Inf}_i[\mathrm{Maj}_n]$ by @prop:infl-monotone, so $\mathbb{E}|s_n| = \mathbf{I}[\mathrm{Maj}_n]$. For even $n$, $x_{n+1}$ has the mean $0$ and is independent of $s_n$, so $\mathbb{E}|s_n| \le \mathbb{E}|s_{n+1}|$ by @thm:jensen applied to the convex function $t \mapsto |s_n + t|$. By part 3 of @thm:infl-majority, $(\mathbb{E}|s_n|)^2 / n \to \frac{2}{\pi}$ through the odd $n$. For even $n$, $(\mathbb{E}|s_n|)^2 / n \le \frac{n + 1}{n} (\mathbb{E}|s_{n+1}|)^2 / (n + 1)$, which has the same limit. So $\limsup_n W^1[f_n] \le \frac{2}{\pi}$, and part 1 of @prop:nstb-robust gives the bound.
:::

So such rules can beat the majority, $0.91226$, by at most $0.007$ in the limit. Chapter 10 proves a sharper bound under another condition. If every voter has a small influence, the probability of a rational result is at most $0.91226$ plus a small error.

::: check chk:nstb-robust

1. For $f = \mathrm{Maj}_3$, compare $\frac{7}{9} + \frac{2}{9} W^1[f]$ with $\frac{17}{18}$.
2. A rule gives a circle with probability $\frac{1}{100}$. What does part 2 say about $W^1[f]$?
3. Why does part 3 not say that $f$ is close to a dictator?
:::
