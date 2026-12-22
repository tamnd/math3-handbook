---
title: Between the zeros
---

We want to integrate $\frac{\zeta'}{\zeta}(s)$ along horizontal segments through the critical strip. Such a segment must not come too close to a zero. Among the 649 heights up to $1000$ no interval of length $1$ contains more than two. The largest gap, $6.89$, is between the first two, and later gaps are smaller. In general an interval of length $1$ contains few zeros.

::: lemma lem:anxf-unit-interval (Zeros in an interval of length one)
For $T \ge 2$, with a sum over all nontrivial zeros of $\zeta(s)$,
$$ \sum_\rho \frac{1}{1 + (T - \gamma_\rho)^2} = O(\log T) . $$ {#eq:anxf-unit-interval}
So $O(\log T)$ zeros have a height with $|\gamma_\rho - T| \le 1$, and in particular $N(T + 1) - N(T) = O(\log T)$.
:::

::: proof
Take the real part of @eq:anzf-log-derivative at $s = 2 + iT$. The terms $B$ and $\sum_\rho \operatorname{Re} \frac1\rho$ cancel by @eq:anzf-b-sum. The left side is bounded, since $|\frac{\zeta'}{\zeta}(s)| \le -\frac{\zeta'}{\zeta}(2)$. The term with $\Gamma$ is $-\frac12 \log T + O(1)$ by @eq:anzf-digamma. Hence
$$ \sum_\rho \operatorname{Re} \frac{1}{2 + iT - \rho} = \tfrac12 \log T + O(1) . $$
Each term is $\frac{2 - \beta_\rho}{(2 - \beta_\rho)^2 + (T - \gamma_\rho)^2} \ge \frac{1}{4 + (T - \gamma_\rho)^2} \ge \frac14 \cdot \frac{1}{1 + (T - \gamma_\rho)^2}$. A zero with $|\gamma_\rho - T| \le 1$ adds at least $\frac12$ to the sum @eq:anxf-unit-interval.
:::

::: proposition prop:anxf-local-sum (The local sum)
Let $-1 \le \sigma \le 2$ and $|t| \ge 2$, and let $s = \sigma + it$ not be a zero of $\zeta$. Then with an absolute constant
$$ \frac{\zeta'}{\zeta}(s) = \sum_{|t - \gamma_\rho| \le 1} \frac{1}{s - \rho} + O(\log|t|) . $$ {#eq:anxf-local-sum}
:::

::: proof
By conjugation we may take $t > 0$. Let $s_0 = 2 + it$, and subtract @eq:anzf-log-derivative at $s_0$ from the same formula at $s$. The value $\frac{\zeta'}{\zeta}(s_0)$ is bounded. The numbers $\frac s2 + 1$ and $\frac{s_0}{2} + 1$ have real parts at least $\frac12$, so the two terms with $\Gamma$ are $O(\log t)$. The terms with the pole are bounded. What is left is
$$ \sum_\rho \Big( \frac{1}{s - \rho} - \frac{1}{s_0 - \rho} \Big) . $$
If $|t - \gamma_\rho| > 1$, then the term is $\frac{s_0 - s}{(s - \rho)(s_0 - \rho)}$. Its size is at most $\frac{3}{(t - \gamma_\rho)^2} \le \frac{6}{1 + (t - \gamma_\rho)^2}$. By @lem:anxf-unit-interval these terms add to $O(\log t)$. There are $O(\log t)$ zeros with $|t - \gamma_\rho| \le 1$, and for them $|\frac{1}{s_0 - \rho}| \le 1$. So we may leave out these fractions too.
:::

::: lemma lem:anxf-good-heights (Good heights)
1. Every interval $[T, T + 1]$ with $T \ge 2$ contains a number $T_1$ such that
$$ \frac{\zeta'}{\zeta}(\sigma + it) = O(\log^2 T) \qquad \text{for } t = \pm T_1 \text{ and } \sigma \ge -1 . $$ {#eq:anxf-good-heights}
2. Let $\sigma \le -1$, and let $|s + 2k| \ge \frac12$ for all integers $k \ge 1$. Then $\frac{\zeta'}{\zeta}(s) = O(\log 2|s|)$.

All constants are absolute.
:::

::: proof
*Part 1.* By @lem:anxf-unit-interval the interval contains at most $m$ heights with $m = O(\log T)$. Cut it into $m + 1$ equal parts. One of the open parts contains no height, and we take its center as $T_1$. Then $|T_1 - \gamma_\rho| \ge \frac{1}{2(m + 1)}$ for every zero. For $-1 \le \sigma \le 2$ the sum in @eq:anxf-local-sum has $O(\log T)$ terms, each at most $2(m + 1)$. For $\sigma \ge 2$ the function is bounded, and for $t = -T_1$ we use conjugation.

*Part 2.* The functional equation @eq:anzf-factor gives
$$ \frac{\zeta'}{\zeta}(s) = \log 2\pi + \frac\pi2 \cot \frac{\pi s}{2} - \frac{\Gamma'}{\Gamma}(1 - s) - \frac{\zeta'}{\zeta}(1 - s) . $$ {#eq:anxf-left}
Here $\operatorname{Re}(1 - s) \ge 2$, so the last term is bounded, and the term with $\Gamma$ is $O(\log 2|s|)$. The cotangent is bounded, because $s$ has a distance of at least $\frac12$ from every even integer.
:::

The first part is a statement about a good choice of $T_1$, and it says nothing about a given $T$. If $T$ is very near to the height of a zero, then $\frac{\zeta'}{\zeta}$ is large on the segment. The next section shows that the step from $T_1$ back to $T$ costs little.

The same results hold for characters, and the constants do not depend on $q$.

::: remark rem:anxf-local-l (The same for characters)
Let $\chi$ be a primitive character modulo $q > 1$ with the parity $a$, and let $\mathcal{L} = \log(q(|t| + 2))$ as in @eq:anch-script-l. For the nontrivial zeros of $L(s, \chi)$ and every real $t$
$$ \sum_\rho \frac{1}{1 + (t - \gamma_\rho)^2} = O(\mathcal{L}) . $$ {#eq:anxf-unit-interval-l}
For $-\frac12 \le \sigma \le 2$ and every $t$, if $s$ is not a zero and $s \neq 0$,
$$ \frac{L'}{L}(s, \chi) = \frac{1 - a}{s} + \sum_{|t - \gamma_\rho| \le 1} \frac{1}{s - \rho} + O(\mathcal{L}) . $$ {#eq:anxf-local-sum-l}
The proofs are the same, with @cor:anch-log-derivative in place of @eq:anzf-log-derivative. Now $t$ can also be small, since there is no pole at $1$. But for $a = 0$ the term with $\Gamma(\frac s2)$ has a pole at $s = 0$: $\frac{\Gamma'}{\Gamma}(\frac s2) = \frac{\Gamma'}{\Gamma}(\frac s2 + 1) - \frac2s$. This gives the fraction $\frac{1 - a}{s}$.
:::

::: check chk:anxf-local
1. Deduce from @prop:anxf-s-bound that $N(T + 1) - N(T) = O(\log T)$.
2. In @prop:anxf-local-sum, why is it not possible to let the sum run over all zeros without a second fraction?
3. Where does the proof of part 2 of @lem:anxf-good-heights fail at $s = -4$?
:::
