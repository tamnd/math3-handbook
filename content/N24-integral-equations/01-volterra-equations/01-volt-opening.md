---
title: Lamps that burn out
---

Let the first bulb start at the time 0. A bulb that starts at the time $s$ fails before the time $s + x$ with the probability $\int_0^x f(y) \, dy$, and the lives of different bulbs are independent. Here
$$ f(t) = t e^{-t} , \qquad \int_0^\infty f(t) \, dt = 1 , \qquad \int_0^\infty t f(t) \, dt = 2 . $$
How often does somebody replace a bulb? Let $h(t)$ be the rate of replacements at the time $t$. In a short time from $t$ to $t + \Delta$ there is a replacement with a probability of about $h(t) \Delta$.

There are two ways to have a replacement near $t$. The first bulb fails near $t$, and this has the rate $f(t)$. Or a bulb that started at an earlier time $s$ fails near $t$. Bulbs start at the rate $h(s)$, and such a bulb fails with the rate $f(t - s)$. We add over all $s$:
$$ h(t) = f(t) + \int_0^t f(t - s) h(s) \, ds . $$ {#eq:volt-lamps}

This argument is not a proof, and @sec:volt-link-ode-renewal connects it with the renewal process of P4. But @eq:volt-lamps is now a clear problem: the function $f$ is given, and $h$ is unknown.

The equation can be solved step by step. The integral needs $h$ only on $[0, t]$. So a program can start with $h(0) = f(0) = 0$ and find the next value from the values before it (@alg:volt-trapezoid). With the step $0.0025$ it gives this table.

| $t$ | 0.5 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $f(t)$ | 0.3033 | 0.3679 | 0.2707 | 0.1494 | 0.0733 |
| $h(t)$ | 0.3161 | 0.4323 | 0.4908 | 0.4988 | 0.4998 |

For this $f$ there is a formula too. The function $h(t) = \frac12 (1 - e^{-2t})$ solves @eq:volt-lamps, as you can check with an integration, and it has the values of the table.

The formula hides the reason. The limit is $\frac12$, and the mean life is 2. In a long time $L$ about $L/2$ bulbs fail, so the *mean* rate must be close to $\frac12$. This does not show that the rate itself has a limit. If each bulb lived exactly 2 units, all replacements would be at the times $2, 4, 6, \dots$ for ever, and no rate would exist. If the life is almost constant, we expect waves in $h$. Do they always die out?

They do if the life has a density with a finite mean, in a sense that @thm:volt-renewal makes exact. On the way there we need answers to three questions about equations like @eq:volt-lamps.

1. Is there always a solution, and is there only one? (@sec:volt-resolvent and @sec:volt-weak)
2. How large is the solution, if the data are large or a little wrong? (@sec:volt-comparison)
3. When does it stay bounded for all times? (@sec:volt-convolution and @sec:volt-paley-wiener)

::: check chk:volt-opening
1. Let the life have the density $f(t) = \frac12 e^{-t/2}$. Guess $h$ from the limit, and check @eq:volt-lamps.
2. Show that $h \ge f$ if $f \ge 0$ and $h \ge 0$. Say in words why this must be so.
3. In the table $f$ and $h$ are almost equal for small $t$. Why?
:::
