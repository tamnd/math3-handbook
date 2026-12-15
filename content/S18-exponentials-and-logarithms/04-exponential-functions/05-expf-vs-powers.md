---
title: "The race against the powers"
---

The opening picture showed $y = 2^x$ and $y = x^2$ crossing three times. Between $x = 2$ and $x = 4$ the parabola is higher: $3^2 = 9$ is more than $2^3 = 8$. After $x = 4$ the exponential function leads. Does the parabola ever catch up again? In this section we prove that it does not, and that every exponential function with a base above 1 beats every power of $x$ in the end.

## The doubling beats the square

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 100 | 400 |
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 1024 | 1 048 576 |

The table suggests that $2^n > n^2$ from $n = 5$ on. A table cannot check every $n$, but a ladder can, as in the proof of the inequality of Bernoulli.

::: proposition prop:expf-square (The doubling beats the square)
For every whole number $n \ge 5$, $2^n > n^2$.
:::

::: proof
The first rung: $2^5 = 32 > 25 = 5^2$. The step from one rung to the next: let $n \ge 5$ with $2^n > n^2$. Then
$$ 2^{n+1} = 2 \cdot 2^n > 2n^2 = n^2 + n^2 \ge n^2 + 5n > n^2 + 2n + 1 = (n + 1)^2, $$
since $n^2 \ge 5n$ for $n \ge 5$, and $5n > 2n + 1$. So the inequality climbs from each rung to the next, and it holds for every $n \ge 5$. @fig:expf-ladder shows the first rungs.
:::

::: figure fig:expf-ladder {fig=s18-expf-ladder width=0.8}
The values $n^2$ (light bars) and $2^n$ (dark bars) for $n = 1$ to $8$. The bars are equal at $n = 2$ and $n = 4$, and the square is ahead at $n = 3$. From $n = 5$ on the dark bar is the taller one, and the gap grows at each step.
:::

The proposition is about whole numbers. Between them we need one more idea, because the curves are not ladders.

::: proposition prop:expf-square-real (The doubling beats the square on the real line)
For every real number $x \ge 5$, $2^x > x^2$.
:::

::: proof
First let $x \ge 6$, and let $n$ be the whole number with $n \le x < n + 1$. We show $2^n > (n + 1)^2$ for $n \ge 6$ with a ladder. The first rung is $2^6 = 64 > 49$. If $2^n > (n + 1)^2$, then $2^{n + 1} > 2(n + 1)^2$, and $2(n + 1)^2 - (n + 2)^2 = n^2 - 2 > 0$. So $2^x \ge 2^n > (n + 1)^2 > x^2$, by the rule of order.

For $5 \le x < 6$, split the interval into two halves. For $5 \le x \le 5.5$ we get $2^x \ge 2^5 = 32 > 30.25 = 5.5^2 \ge x^2$. For $5.5 \le x < 6$ we get $2^x \ge 2^{5.5} = 32\sqrt{2} > 45 > 36 > x^2$.
:::

The same method of halves proves the inequality for $4.75 \le x \le 5$ as well, but near $x = 4$ the two curves come so close that we need the tools of N1 Calculus. The graphs in @fig:expf-race show the result: after the crossing at 4, the two curves never meet again.

::: figure fig:expf-race {fig=s18-expf-race width=0.9}
The race. (a) $y = 2^x$ and $y = x^2$ for $-2 \le x \le 6$, with the crossings at about $-0.767$, at 2 and at 4. (b) The race up to $x = 12$, with $y = x^3$ as well. The cube leads from about $x = 1.37$ to about $x = 9.94$, and then $2^x$ passes it for good.
:::

## Every base, every power

A base close to 1, such as $1.1$, grows slowly. At $x = 10$ the power $1.1^{10} \approx 2.59$ is far below $10^2 = 100$. Still the exponential function wins in the end.

::: theorem thm:expf-beats-powers (Exponential growth beats every power)
Let $b > 1$, and let $k \ge 1$ be a whole number. Then $b^n > n^k$ for every large enough whole number $n$.
:::

::: proof
Let $c = b^{1/k}$. Then $c > 1$, by @thm:expf-shape. By @prop:dbl-wins, growth by the factor $c$ beats growth by an amount: there is a whole number $N$ with $c^n > n$ for every $n \ge N$. Both sides are positive, so raising them to the power $k$ keeps the order (@prop:rexp-base-order). So $b^n = \left(c^n\right)^k > n^k$ for every $n \ge N$.
:::

The proof gives a bound for $N$ from @prop:dbl-wins. For $b = 1.1$ and $k = 2$ it gives a large number, and the true crossing comes earlier: $1.1^x$ passes $x^2$ at about $x = 95.7$. @fig:expf-slow shows this race. For a long time the slow exponential function seems to lose, and then it wins.

::: figure fig:expf-slow {fig=s18-expf-slow width=0.75}
The slow race between $y = 1.1^x$ and $y = x^2$ for $0 \le x \le 110$. The parabola leads for a long time. At about $x = 95.7$ the curve $1.1^x$ passes it, and after that it leads for ever.
:::

::: pitfall pit:expf-fast (Exponential means fast)
Ben says: "Exponential growth is fast growth." But $1.001^x$ grows little in 100 steps: by about 10 %, less than the linear $1 + 0.002x$. The word exponential says where the variable sits, not how fast the quantity grows at the start. What @thm:expf-beats-powers promises is that it wins in the end.
:::

This is the reason why a doubling quantity runs out of room. A population, a debt or an epidemic that grows by a fixed factor overtakes every linear and every polynomial growth, however slowly it starts.

::: check chk:expf-vs-powers
1. Check with numbers that $2^n > n^2$ fails for $n = 3$ and holds for $n = 5$, $6$ and $7$.
2. Prove with a ladder that $3^n > n^3$ for every whole number $n \ge 4$.
3. In the proof of @thm:expf-beats-powers for $b = 4$ and $k = 2$, what is $c$?
4. Which is larger, $1.01^{1000}$ or $1000^2$? Use a calculator.
:::
