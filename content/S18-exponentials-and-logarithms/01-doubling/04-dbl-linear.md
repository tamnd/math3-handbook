---
title: "Adding or multiplying"
---

A shop offers a young worker two plans for the first year. Plan A pays 100 coins at the end of month 1, 200 at the end of month 2, and 100 more each month. Plan B pays 1 coin at the end of month 1, 2 at the end of month 2, and twice as much each month. Plan A looks far better. Is it?

## A race between two rules

In month $n$, plan A pays $100n$ coins and plan B pays $2^{n-1}$ coins. The table compares them.

| month $n$ | 1 | 4 | 7 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| plan A: $100n$ | 100 | 400 | 700 | 1000 | 1100 | 1200 |
| plan B: $2^{n-1}$ | 1 | 8 | 64 | 512 | 1024 | 2048 |

For eleven months plan A pays more. In month 12, plan B passes it, and after that plan B moves away fast (@fig:dbl-race). In month 20 plan B pays $2^{19} = 524\,288$ coins, and plan A pays 2000.

::: figure fig:dbl-race {fig=s18-dbl-race width=0.85}
The two plans month by month. Plan A, $100n$, lies on a line. Plan B, $2^{n-1}$, starts near 0 and bends upwards. It passes plan A between months 11 and 12.
:::

Plan A adds a fixed amount at each step, so its values lie on a line, the graph of a [[linear-function]]. Plan B multiplies by a fixed factor. At the start, a factor of 2 applied to 1 adds only 1, much less than 100. But the amount that plan B adds grows with the plan itself, and the amount that plan A adds stays 100.

## The inequality of Bernoulli

Plan B wins every race of this kind. To prove it, we compare growth by the factor $1 + r$ with growth by the fixed amount $r$.

::: proposition prop:dbl-bernoulli (The inequality of Bernoulli)
Let $r \ge -1$. For every whole number $n \ge 0$,
$$ (1 + r)^n \ge 1 + nr. $$
:::

::: proof
For $n = 0$ both sides are 1. Now suppose that the inequality holds for some $n$, so $(1 + r)^n \ge 1 + nr$. Multiply both sides by $1 + r$. This number is not negative, so the inequality keeps its direction:
$$ (1 + r)^{n+1} \ge (1 + nr)(1 + r) = 1 + (n + 1)r + nr^2 \ge 1 + (n + 1)r. $$
The last step holds because $nr^2 \ge 0$. So the inequality for $n$ gives the inequality for $n + 1$. It holds for $n = 0$, so it holds for $n = 1$, then for $n = 2$, and so on for every whole number $n$.
:::

The proof climbs from each $n$ to the next, like a ladder. S20 Sequences and Series studies this kind of proof, proof by induction. @fig:dbl-bernoulli shows the inequality for $r = 0.2$: the points $(n, 1.2^n)$ lie above the line $y = 1 + 0.2n$, and touch it at $n = 0$ and $n = 1$.

::: figure fig:dbl-bernoulli {fig=s18-dbl-bernoulli width=0.8}
The inequality of Bernoulli for $r = 0.2$. The points $(n, 1.2^n)$ for $n = 0, \dots, 10$ and the line $y = 1 + 0.2n$. The points are on the line at $n = 0$ and $n = 1$, and above it after that. The gap grows with $n$.
:::

The inequality has a first use at once. It proves that every decay, and not only halving, falls below any level.

::: proposition prop:dbl-decay-small (Every decay falls below any level)
Let $0 < b < 1$ and $\varepsilon > 0$. There is a whole number $n$ with $b^n < \varepsilon$.
:::

::: proof
Write $\frac{1}{b} = 1 + r$. Then $r > 0$, because $\frac1b > 1$. By @prop:dbl-bernoulli, $\left(\frac1b\right)^n \ge 1 + nr > nr$. Choose $n$ with $nr > \frac{1}{\varepsilon}$, that is, $n > \frac{1}{r\varepsilon}$. Then $\frac{1}{b^n} > \frac{1}{\varepsilon}$, so $b^n < \varepsilon$.
:::

## Multiplying beats adding

The inequality of Bernoulli says that $(1 + r)^n$ is at least $1 + nr$, a linear rule. To beat every linear rule, we need a little more. The same ladder proves a stronger bound (@exr:dbl-bernoulli-two): for $r \ge 0$ and every whole number $n \ge 0$,
$$ (1 + r)^n \ge 1 + nr + \frac{n(n - 1)}{2} r^2. $$

::: proposition prop:dbl-wins (Growth by a factor beats growth by an amount)
Let $b > 1$, and let $c \ge 0$ and $d \ge 0$. Then $b^n > c + dn$ for every whole number $n$ with $n \ge 1 + \frac{2(c + d)}{(b - 1)^2}$.
:::

::: proof
Put $r = b - 1 > 0$. Let $n$ be as in the statement, so $n \ge 1$ and $\frac{(n - 1)r^2}{2} \ge c + d$. By the stronger bound,
$$ b^n \ge 1 + nr + n \cdot \frac{(n - 1) r^2}{2} \ge 1 + nr + n(c + d). $$
Now $n(c + d) = nc + nd \ge c + dn$, because $n \ge 1$ and $c \ge 0$. And $1 + nr > 0$. So $b^n > c + dn$.
:::

The bound in the proof is generous. For plan A and plan B we need $2^n > 200n$, and the proof gives this from $n = 401$ on, while the table shows that it holds from $n = 12$. A proof that a bound exists is still useful: it tells us that the race always ends in the same way, whatever the numbers.

::: check chk:dbl-linear
1. A row starts at 1000 and adds 50 at each step. A second row starts at 1 and multiplies by 3 at each step. At which step does the second row pass the first?
2. Check the inequality of Bernoulli for $r = 0.5$ and $n = 4$. How large is the gap?
3. The inequality of Bernoulli needs $r \ge -1$. Compute both sides for $r = -4$ and $n = 3$.
4. Is $0.9^n$ less than $0.001$ for some $n$? Use @prop:dbl-decay-small to give one such $n$.
:::
