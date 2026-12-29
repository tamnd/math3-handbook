---
title: Majority has the largest total influence among increasing functions
---

In @sec:infl-opening the majority gave each voter more power than the committees. Among all increasing rules, no rule does better: the majority has the largest total influence. The proof compares the sum of the coefficients at level 1 with the mean of $|x_1 + \dots + x_n|$.

::: theorem thm:infl-majority (Majority has the largest total influence) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $n \ge 1$.

1. Every $f \colon \{-1, 1\}^n \to [-1, 1]$ has $\sum_{i=1}^n \hat{f}(\{i\}) \le \mathbb{E}|x_1 + \dots + x_n|$. If $n$ is odd, equality holds only for $f = \mathrm{Maj}_n$.
2. Let $n$ be odd. Every increasing Boolean $f$ has $\mathbf{I}[f] \le \mathbf{I}[\mathrm{Maj}_n]$, with equality only for $f = \mathrm{Maj}_n$, and
$$ \mathbf{I}[\mathrm{Maj}_n] = n \, \frac{\binom{n-1}{(n-1)/2}}{2^{n-1}} . $$ {#eq:infl-majority-total}
3. For odd $n$, $\sqrt{n/2} \le \mathbf{I}[\mathrm{Maj}_n] \le \sqrt{n}$, and $\mathbf{I}[\mathrm{Maj}_n] / \sqrt{2n/\pi} \to 1$ as $n \to \infty$.
:::

::: proof
Write $s(x) = x_1 + \dots + x_n$. For part 1, $\sum_i \hat{f}(\{i\}) = \sum_i \mathbb{E}[f(x) x_i] = \mathbb{E}[f(x) s(x)]$. At each point, $f(x) s(x) \le |f(x)| \, |s(x)| \le |s(x)|$. So $\mathbb{E}[f s] \le \mathbb{E}|s|$. If $n$ is odd, then $s(x)$ is odd and never $0$. Equality in the mean needs equality at each point, since each point has a positive weight. At a point with $s(x) \ne 0$, $f(x) s(x) = |s(x)|$ forces $f(x) = \operatorname{sgn} s(x)$. So $f = \mathrm{Maj}_n$. Conversely $\mathrm{Maj}_n(x) s(x) = |s(x)|$ at each point, so the majority reaches equality.

For part 2, $\mathrm{Maj}_n$ is increasing. By @prop:infl-monotone, $\mathbf{I}[f] = \sum_i \hat{f}(\{i\})$ for each increasing Boolean $f$, and the same holds for $\mathrm{Maj}_n$. Part 1 gives $\mathbf{I}[f] \le \mathbb{E}|s| = \mathbf{I}[\mathrm{Maj}_n]$, with equality only for $f = \mathrm{Maj}_n$. By @prop:wcub-majority with $k = 1$, each coefficient $\widehat{\mathrm{Maj}_n}(\{i\})$ is $\binom{n-1}{m} / 2^{n-1}$, where $m = (n-1)/2$. The sum of the $n$ coefficients gives @eq:infl-majority-total. You can also see the influence directly: the coordinate $1$ is a pivotal coordinate exactly when the other $n - 1 = 2m$ coordinates have the sum $0$, and this has probability $\binom{2m}{m} / 4^m$.

For part 3, put $a_m = \binom{2m}{m} 4^{-m}$, so $\mathbf{I}[\mathrm{Maj}_n] = (2m + 1) a_m$. For $n = 1$ the value is $1$, and both bounds hold. For $m \ge 1$, @lem:markov-central-binomial gives $\frac{1}{2\sqrt{m}} \le a_m \le \frac{1}{\sqrt{2m + 1}}$. The upper bound gives $\mathbf{I}[\mathrm{Maj}_n] \le \sqrt{2m + 1} = \sqrt{n}$. The lower bound gives $\mathbf{I}[\mathrm{Maj}_n] \ge \frac{2m + 1}{2 \sqrt{m}}$, and this is at least $\sqrt{(2m+1)/2}$, since the squares compare as $\frac{(2m+1)^2}{4m} \ge \frac{2m+1}{2}$, that is, $2m + 1 \ge 2m$.

For the limit, let $r_k = k! / (\sqrt{2 \pi k} \, (k/e)^k)$, so that $r_k \to 1$ by Stirling's formula (@thm:stirling). Then

$$ a_m = \frac{(2m)!}{(m!)^2 \, 4^m} = \frac{r_{2m}}{r_m^2} \cdot \frac{\sqrt{4 \pi m} \, (2m/e)^{2m}}{2 \pi m \, (m/e)^{2m} \, 4^m} = \frac{r_{2m}}{r_m^2} \cdot \frac{1}{\sqrt{\pi m}} . $$

So $\sqrt{\pi m} \, a_m \to 1$. Then $\mathbf{I}[\mathrm{Maj}_n] / \sqrt{2n/\pi} = \sqrt{\pi m} \, a_m \cdot \frac{2m + 1}{\sqrt{m} \sqrt{2(2m+1)}}$, and the last factor is $\sqrt{(2m+1)/(2m)} \to 1$.
:::

For even $n$, part 1 still holds, but $s(x) = 0$ at some points. Equality then holds exactly when $f$ is the sign of $s$ at the other points, with any value in $[-1, 1]$ at these.

The table compares @eq:infl-majority-total with $\sqrt{2n/\pi}$. A program computes the exact fractions and the quotients.

| $n$ | $\mathbf{I}[\mathrm{Maj}_n]$ | decimal | quotient by $\sqrt{2n/\pi}$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $1.2533$ |
| $3$ | $\frac{3}{2}$ | $1.5$ | $1.0854$ |
| $5$ | $\frac{15}{8}$ | $1.875$ | $1.0509$ |
| $7$ | $\frac{35}{16}$ | $2.1875$ | $1.0362$ |
| $9$ | $\frac{315}{128}$ | $2.4609$ | $1.0281$ |
| $11$ | $\frac{693}{256}$ | $2.7070$ | $1.0230$ |
| $21$ | | $3.7001$ | $1.0120$ |
| $101$ | | $8.0385$ | $1.0025$ |
| $1001$ | | $25.2502$ | $1.00025$ |

The quotient falls towards $1$ from above. The error is about $\frac{1}{4n}$ in the last rows, since $\frac{1}{4 \cdot 101} \approx 0.0025$.

@fig:infl-total puts the majority among other functions. The parity of all $n$ bits has the largest total influence of all Boolean functions, $n$, since each coordinate is a pivotal coordinate at each point. It is not increasing. A dictator has $1$, and $\mathrm{AND}_n$ has $n 2^{1-n}$, which tends to $0$. The tribes functions of @sec:infl-tribes have a total influence of order $\ln n$.

::: figure fig:infl-total {fig=d9-infl-total width=0.9}
The total influence against $n$ for five functions. They are the parity $\chi_{[n]}$ (the line $\mathbf{I} = n$, cut at $6$) and the majority for odd $n$ with the dashed curve $\sqrt{2n/\pi}$. The others are the tribes functions of @sec:infl-tribes for $n = 4, 15, 40$ (squares), the dictator ($\mathbf{I} = 1$), and $\mathrm{AND}_n$ (hollow dots).
:::

::: check chk:infl-majority

1. Use @eq:infl-majority-total to find $\mathbf{I}[\mathrm{Maj}_7]$, and compare with the table.
2. Is the bound of part 1 an equality for $f = x_1$ and $n = 1$? For $n = 3$?
3. The committees of @sec:infl-opening are increasing. Check that their total influence $\frac{9}{4}$ is below $\mathbf{I}[\mathrm{Maj}_9]$.
:::
