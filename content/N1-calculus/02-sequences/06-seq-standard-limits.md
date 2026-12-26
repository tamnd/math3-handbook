---
title: Standard limits
---

A few limits come back in every later chapter. Each proof below bounds the error by a simple sequence that tends to 0. The tools are Bernoulli's inequality $(1 + h)^n \ge 1 + nh$ for $h \ge -1$, and the binomial theorem, both from F1, Chapter 7.

## Powers of $n$

We know $1/n \to 0$ and $1/\sqrt{n} \to 0$ (@ex:seq-limit-proofs). The same argument gives $1/\sqrt[k]{n} \to 0$ for each integer $k \ge 1$: given $\varepsilon$, take $N > 1/\varepsilon^k$. Since $0 < 1/n^k \le 1/n$, also $1/n^k \to 0$.

## Geometric sequences

::: proposition prop:geometric-sequence-limit (Geometric sequences)
Let $r \in \mathbb{R}$.

1. If $\lvert r \rvert < 1$, then $r^n \to 0$.
2. If $r = 1$, then $r^n \to 1$.
3. If $r = -1$ or $\lvert r \rvert > 1$, then $(r^n)$ diverges.
:::

::: proof
1. If $r = 0$ there is nothing to prove. Otherwise $1/\lvert r \rvert > 1$, so $1/\lvert r \rvert = 1 + h$ with $h > 0$. Bernoulli's inequality gives $(1 + h)^n \ge 1 + nh > nh$, and so
$$ \lvert r^n - 0 \rvert = \frac{1}{(1 + h)^n} < \frac{1}{nh} . $$
The right side tends to 0 by @thm:limit-algebra, and the squeeze theorem gives $\lvert r^n \rvert \to 0$, so $r^n \to 0$.

2. The sequence is constant.

3. For $r = -1$ this is @ex:seq-alternating-diverges. If $\lvert r \rvert > 1$, write $\lvert r \rvert = 1 + h$ with $h > 0$. Then $\lvert r^n \rvert \ge 1 + nh$, which is larger than any given $M$ once $n > M/h$. So $(r^n)$ is unbounded, and it diverges by @prop:convergent-bounded.
:::

::: lean prop:geometric-sequence-limit
:::

The bound $1/(nh)$ in the proof is far from sharp. For $r = 0.5$ we have $h = 1$, and at $n = 10$ the bound is $0.1$ while $0.5^{10} \approx 0.00098$. A weak bound is enough, since it tends to 0. @fig:seq-geometric-sequences shows the three kinds of behaviour.

::: figure fig:seq-geometric-sequences {fig=n1-geometric-sequences width=1}
Geometric sequences $r^n$ for $n = 0$ to 30. (a) For $r = 0.5$ the terms halve at each step and tend to 0. (b) For $r = -0.8$ the sign changes at each step and the terms tend to 0 from both sides, more slowly. (c) For $r = 1.1$ the terms grow without bound; $1.1^{30} \approx 17.4$.
:::

## Roots

::: proposition prop:seq-root-of-constant (Roots of a constant)
If $c > 0$, then $\sqrt[n]{c} \to 1$.
:::

::: proof
If $c = 1$ the sequence is constant. Let $c > 1$. Then $\sqrt[n]{c} > 1$, so $\sqrt[n]{c} = 1 + h_n$ with $h_n > 0$. Bernoulli's inequality gives
$$ c = (1 + h_n)^n \ge 1 + n h_n , \qquad \text{so} \qquad 0 < h_n \le \frac{c - 1}{n} . $$
By the squeeze theorem $h_n \to 0$, and so $\sqrt[n]{c} = 1 + h_n \to 1$. If $0 < c < 1$, then $1/c > 1$ and $\sqrt[n]{c} = 1/\sqrt[n]{1/c} \to 1/1 = 1$ by part 4 of @thm:limit-algebra.
:::

::: lean prop:seq-root-of-constant
:::

For $c = 1000$ the bound says $\sqrt[n]{1000} \le 1 + 999/n$, which is weak; in fact $\sqrt[10]{1000} \approx 1.995$ and $\sqrt[100]{1000} \approx 1.072$.

::: proposition prop:seq-nth-root-n (The $n$-th root of $n$)
$\sqrt[n]{n} \to 1$.
:::

::: proof
For $n \ge 2$ we have $\sqrt[n]{n} > 1$, so $\sqrt[n]{n} = 1 + h_n$ with $h_n > 0$. Bernoulli's inequality only gives $h_n \le (n - 1)/n$, which does not tend to 0. We use one more term of the binomial theorem. All terms of the expansion are positive, so
$$ n = (1 + h_n)^n \ge 1 + n h_n + \binom{n}{2} h_n^2 > \frac{n (n - 1)}{2} h_n^2 . $$
Divide by $n(n - 1)/2$: $h_n^2 < 2/(n - 1)$, so $0 < h_n < \sqrt{2/(n - 1)}$. The right side tends to 0, as $1/\sqrt{n}$ does, so $h_n \to 0$ by the squeeze theorem.
:::

::: lean prop:seq-nth-root-n
:::

The sequence in @fig:seq-nth-root-n falls slowly: $\sqrt[50]{50} \approx 1.081$ and $\sqrt[1000]{1000} \approx 1.0069$. @exr:seq-nth-root-amgm gives a second proof, by the inequality of arithmetic and geometric means.

::: figure fig:seq-nth-root-n {fig=n1-nth-root-n width=1}
The sequence $\sqrt[n]{n}$ for $n = 1$ to 50. It rises from 1 to its largest value $\sqrt[3]{3} \approx 1.442$ at $n = 3$ and then falls toward 1. The dashed curve is the bound $1 + \sqrt{2/(n - 1)}$ of the proof.
:::

## Powers against exponentials

A power of $n$ grows, and so does $r^n$ for $r > 1$, but the exponential grows faster.

::: proposition prop:seq-power-over-exp (Powers against exponentials)
Let $k$ be a natural number and $r > 1$. Then $n^k / r^n \to 0$.
:::

::: proof
Write $r = 1 + h$ with $h > 0$. For $n > k + 1$ the binomial theorem gives, keeping one term,
$$ r^n = (1 + h)^n \ge \binom{n}{k + 1} h^{k+1} = \frac{n (n - 1) \cdots (n - k)}{(k + 1)!} h^{k+1} . $$
For $n \ge 2k$ each of the $k + 1$ factors $n - j$ with $j \le k$ is at least $n/2$, so $r^n \ge (n/2)^{k+1} h^{k+1} / (k + 1)!$. Then
$$ 0 < \frac{n^k}{r^n} \le \frac{2^{k+1} (k + 1)!}{h^{k+1}} \cdot \frac{1}{n} , $$
a constant times $1/n$. The squeeze theorem gives $n^k / r^n \to 0$.
:::

::: lean prop:seq-power-over-exp
:::

The early terms can mislead. For $n^2 / 2^n$ the terms are $0.5, 1, 1.125, 1, 0.78, \dots$; at $n = 10$ the term is about $0.098$ and at $n = 20$ about $0.00038$. For $n^{10}/1.1^n$ the terms grow for a long time: the largest is near $n = 105$, about $7.3 \times 10^{15}$, before the exponential wins.

::: check chk:seq-standard-limits
1. Find $\lim (2^n + 3^n)/(4^n)$ and $\lim (5^n + n)/(5^n - n)$.
2. Use Bernoulli's inequality to find an $N$ with $0.9^n < 0.01$ for all $n \ge N$.
3. Which is larger for $n = 10$: $n^3$ or $1.5^n$? And for $n = 30$?
:::
