---
title: "What the ratio tells"
---

An arithmetic sequence goes up, goes down or stays constant. A geometric sequence has more ways to behave, since its ratio can be positive or negative, and larger or smaller than 1 in size. @fig:gsq-six-cases shows the six cases, all with the first term 1.

::: figure fig:gsq-six-cases {fig=s20-gsq-six-cases width=0.9}
The first terms of $a_n = r^{n-1}$ for six ratios. (a) $r = 1.5$: up, faster and faster. (b) $r = 1$: constant. (c) $r = 0.6$: down towards 0. (d) $r = -0.6$: signs change, sizes shrink. (e) $r = -1$: the terms 1 and $-1$ in turn. (f) $r = -1.5$: signs change, sizes grow.
:::

## Up or down

::: proposition prop:gsq-monotone (Up or down)
Let $a_n$ be a geometric sequence with $a_1 > 0$ and ratio $r$.

1. If $r > 1$, the sequence is increasing.
2. If $0 < r < 1$, the sequence is decreasing.
3. If $r = 1$, the sequence is constant.
4. If $r < 0$, the terms are positive and negative in turn, so the sequence is neither increasing nor decreasing.

For $a_1 < 0$ the same holds with "increasing" and "decreasing" exchanged.
:::

::: proof
By @thm:gsq-nth, $a_{n+1} - a_n = a_1 r^{n} - a_1 r^{n-1} = a_1 r^{n-1}(r - 1)$. If $r > 0$, then $r^{n-1} > 0$, so the difference has the sign of $a_1(r - 1)$ for every $n$. For $a_1 > 0$ it is positive when $r > 1$, negative when $r < 1$ and 0 when $r = 1$. If $r < 0$, then $r^{n-1}$ is positive for odd $n$ and negative for even $n$, so the terms $a_1 r^{n-1}$ change sign at each step, and go up and down in turn. For $a_1 < 0$ every sign of $a_1(r - 1)$ turns around.
:::

## How large, how small

The size of a term is $|a_n| = |a_1| \cdot |r|^{n-1}$, so $|r|$ decides whether the terms grow or shrink. S18 used the inequality of Bernoulli to show that every decay falls below any level (@prop:dbl-decay-small). The same tool gives the full picture.

::: theorem thm:gsq-size (Large terms and small terms)
Let $a_n$ be a geometric sequence with ratio $r$.

1. If $|r| > 1$, then for every number $L$ there is an $N$ such that $|a_n| > L$ for every $n \ge N$.
2. If $|r| < 1$, then for every number $\varepsilon > 0$ there is an $N$ such that $|a_n| < \varepsilon$ for every $n \ge N$.
:::

::: proof
1. Write $|r| = 1 + h$ with $h > 0$. By @prop:dbl-bernoulli, $|r|^{n-1} \ge 1 + (n - 1)h > (n - 1)h$. So $|a_n| > |a_1|(n - 1)h$. Choose a whole number $N$ with $N - 1 > \frac{L}{|a_1| h}$. For every $n \ge N$ we get $|a_n| > |a_1|(N - 1)h > L$.

2. Write $\frac{1}{|r|} = 1 + h$ with $h > 0$. By @prop:dbl-bernoulli, $\frac{1}{|r|^{n-1}} \ge 1 + (n - 1)h > (n - 1)h$, so $|a_n| < \frac{|a_1|}{(n - 1)h}$ for $n \ge 2$. Choose a whole number $N \ge 2$ with $N - 1 > \frac{|a_1|}{h \varepsilon}$. For every $n \ge N$ we get $|a_n| < \frac{|a_1|}{(N - 1)h} < \varepsilon$.
:::

The second part says that the terms get as close to 0 as we wish and stay that close, though no term is 0. @fig:gsq-hops shows this for $r = -\frac12$.

::: figure fig:gsq-hops {fig=s20-gsq-hops width=1}
The sequence $16, -8, 4, -2, 1, -\frac12, \frac14, \dots$ with $r = -\frac12$ on a number line. Each arc goes to the other side of 0, and the terms close in on 0 from both sides.
:::

::: example ex:gsq-bound (The bound of the proof and the true answer)
Let $a_n = 10 \cdot (-0.8)^{n-1}$. From which $n$ on is $|a_n| < 0.001$?

The proof uses $\frac{1}{0.8} = 1.25 = 1 + 0.25$, so $h = 0.25$. It asks for $N - 1 > \frac{10}{0.25 \cdot 0.001} = 40\,000$, so $N = 40\,002$ is enough. Logarithms give the true answer: $0.8^{n-1} < 0.0001$ when $n - 1 > \frac{\log 0.0001}{\log 0.8} \approx 41.3$, that is, from $n = 43$ on. The bound of the proof is far too large, but it needs no logarithms, and it works for every ratio and level.
:::

## The bouncing ball again

Does the ball of the opening ever stop? In the model the heights $2 \cdot 0.75^k$ are never 0, so it bounces forever, though by @thm:gsq-size the bounces soon get smaller than a grain of sand. A real ball stops because the model fails for tiny bounces. Does the ball then travel an endless distance? No: Chapter 11 shows that the distance is 14 m.

## Factors beat steps

S18 proved that growth by a factor beats every linear rule (@prop:dbl-wins). In the language of sequences: if $a_n$ is geometric with $a_1 > 0$ and $r > 1$, and $b_n$ is any arithmetic sequence, then $a_n > b_n$ for every $n$ from some $N$ on.

::: example ex:gsq-race (A race)
Sara saves 1000 each year. Tom starts with 1 and doubles the savings each year. After $n$ years Sara has $1000n$ and Tom has $2^{n-1}$. Who has more after 10 years, and after 15 years?

After 10 years Sara has $10\,000$ and Tom $2^9 = 512$. After 15 years Sara has $15\,000$ and Tom $2^{14} = 16\,384$. Tom passes Sara in year 15. Check: in year 14, Sara has $14\,000$ and Tom only $2^{13} = 8192$.
:::

::: check chk:gsq-ratio-sign
1. Is the sequence $a_n = -3 \cdot 2^n$ increasing or decreasing?
2. Describe the terms of $a_n = 5 \cdot (-1.2)^n$ and of $b_n = 5 \cdot (-0.9)^n$.
3. Use logarithms: from which $n$ on is $0.95^n < 0.01$?
4. A geometric sequence has $a_1 = 4$ and $a_2 = 3$. Is $a_{100}$ more or less than 0.0001?
:::
