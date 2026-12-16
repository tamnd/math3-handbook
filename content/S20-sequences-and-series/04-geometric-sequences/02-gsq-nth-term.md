---
title: "The n-th term"
---

To go from the first term to the $n$-th term of a geometric sequence, we take $n - 1$ steps, and each step multiplies by $r$. This gives a formula for every term.

::: theorem thm:gsq-nth (The n-th term)
The geometric sequence with first term $a_1$ and common ratio $r$ has the $n$-th term
$$ a_n = a_1 r^{n-1} \quad \text{for every } n \ge 1. $$
More generally, $a_n = a_m r^{n-m}$ for all $m, n \ge 1$.
:::

::: proof
For $n = 1$ the formula says $a_1 = a_1 r^0$, which is true. If the formula holds for some $n$, then $a_{n+1} = r a_n = r \cdot a_1 r^{n-1} = a_1 r^n$, which is the formula for $n + 1$. So it holds for every $n$; Chapter 8 calls this a proof by induction. For the second formula, $a_m r^{n-m} = a_1 r^{m-1} r^{n-m} = a_1 r^{n-1} = a_n$ by the laws of exponents, also when $n < m$.
:::

The formula is the rule $Q_n = a b^n$ of S18 (@prop:dbl-formula), with one change: we count the terms from 1, so the first term has the exponent 0. @fig:gsq-steps shows the count of the factors.

::: figure fig:gsq-steps {fig=s20-gsq-steps width=0.9}
From $a_1$ to $a_5$ there are 4 arrows, each "times $r$". So $a_5 = a_1 r^4$, and in general $a_n = a_1 r^{n-1}$.
:::

::: example ex:gsq-terms (Terms from the formula)
Find $a_8$ for each sequence. (a) $5, 15, 45, \dots$ (b) $64, -32, 16, \dots$

(a) $a_1 = 5$ and $r = 3$, so $a_8 = 5 \cdot 3^7 = 10\,935$.

(b) $a_1 = 64$ and $r = -\frac12$, so $a_8 = 64 \cdot \left(-\frac12\right)^7 = -\frac{64}{128} = -\frac12$.
:::

## A sequence from two terms

Two terms of an arithmetic sequence fix it. For a geometric sequence the answer depends on the gap.

::: proposition prop:gsq-two-terms (Two terms)
Let $m < n$, and let $p \ne 0$ and $q \ne 0$ be numbers. A geometric sequence with $a_m = p$ and $a_n = q$ has a ratio $r$ with $r^{n-m} = \frac{q}{p}$. If $n - m$ is odd, there is exactly one such sequence. If $n - m$ is even, there are two when $\frac{q}{p} > 0$, with ratios $r$ and $-r$, and none when $\frac{q}{p} < 0$.
:::

::: proof
By @thm:gsq-nth, $q = a_n = a_m r^{n-m} = p r^{n-m}$, so $r^{n-m} = \frac{q}{p}$. Each ratio $r$ that solves this equation gives one sequence: its first term is $a_1 = \frac{p}{r^{m-1}}$, and then $a_m = p$ and $a_n = p r^{n-m} = q$. For an odd exponent $k = n - m$, the function $r \mapsto r^k$ is increasing and takes every real value once, so the equation has exactly one solution. For an even exponent, $r^k \ge 0$, and $r^k = (-r)^k$. So there is no solution when $\frac{q}{p} < 0$, and there are two solutions $\pm \sqrt[k]{q/p}$ when $\frac{q}{p} > 0$.
:::

::: example ex:gsq-two-odd (An odd gap)
A geometric sequence has $a_2 = 12$ and $a_5 = -96$. Find $a_1$ and $r$.

The gap is $5 - 2 = 3$, so $r^3 = \frac{-96}{12} = -8$ and $r = -2$. Then $a_1 = \frac{12}{-2} = -6$. The sequence is $-6, 12, -24, 48, -96, \dots$.
:::

::: example ex:gsq-two-even (An even gap)
A geometric sequence has $a_3 = 18$ and $a_7 = 1458$. Find the sequence.

The gap is 4, so $r^4 = \frac{1458}{18} = 81$, and $r = 3$ or $r = -3$. In both cases $a_1 = \frac{18}{r^2} = 2$. The two sequences are $2, 6, 18, 54, 162, \dots$ and $2, -6, 18, -54, 162, \dots$. @fig:gsq-two-answers shows both.
:::

::: figure fig:gsq-two-answers {fig=s20-gsq-two-answers width=0.6}
The two sequences of @ex:gsq-two-even, for $n = 1$ to 4. Filled dots: $r = 3$. Hollow dots: $r = -3$. They agree at $n = 1$ and $n = 3$, and have opposite signs at $n = 2$ and $n = 4$.
:::

## Is a number a term?

A number $x$ is a term of the sequence when $a_1 r^{n-1} = x$ for a whole number $n \ge 1$.

::: example ex:gsq-is-term (Is it a term?)
Are 1536 and 1000 terms of $3, 6, 12, 24, \dots$?

Here $a_n = 3 \cdot 2^{n-1}$. From $3 \cdot 2^{n-1} = 1536$ we get $2^{n-1} = 512 = 2^9$, so $n = 10$, and 1536 is the 10th term. From $3 \cdot 2^{n-1} = 1000$ we get $2^{n-1} = \frac{1000}{3}$, which is not a whole number. A power $2^k$ with $k \ge 0$ is a whole number, so 1000 is not a term.
:::

## The first term past a level

A [[logarithm]] finds an exponent. So it tells us when the terms of a geometric sequence first pass a level.

::: example ex:gsq-million (Past a million)
Which is the first term of $3, 6, 12, \dots$ that is more than one million?

We need $3 \cdot 2^{n-1} > 10^6$, that is, $2^{n-1} > \frac{10^6}{3}$. The logarithm with base 10 is increasing, so the inequality keeps its direction: $(n - 1) \log 2 > 6 - \log 3$. Divide by $\log 2 > 0$: $n - 1 > \frac{6 - \log 3}{\log 2} \approx 18.35$. The first whole number $n$ with $n > 19.35$ is $n = 20$. Check: $a_{19} = 3 \cdot 2^{18} = 786\,432$ and $a_{20} = 1\,572\,864$.
:::

The opening ball falls below 1 cm in the same way, with a trap.

::: example ex:gsq-ball-cm (Below 1 cm)
After which bounce does the ball rise less than 1 cm?

After bounce $k$ the ball rises $h_k = 2 \cdot 0.75^k$ m. We need $2 \cdot 0.75^k < 0.01$, that is, $0.75^k < 0.005$. Take logarithms: $k \log 0.75 < \log 0.005$. Now $\log 0.75 \approx -0.1249$ is negative. Division by a negative number turns the inequality around: $k > \frac{\log 0.005}{\log 0.75} \approx 18.42$. So the first such bounce is bounce 19. Check: $h_{18} \approx 0.0113$ m and $h_{19} \approx 0.0085$ m.
:::

::: pitfall pit:gsq-log-sign (The logarithm of a ratio below 1)
For $0 < r < 1$, $\log r$ is negative, so dividing by it turns the inequality around. If you forget, the example above gives $k < 18.42$, as if the early bounces were the low ones.
:::

## Logarithms turn ratios into steps

The logarithm turns products into sums. So it turns a geometric sequence into an arithmetic one.

::: proposition prop:gsq-log (The logarithms of a geometric sequence)
Let $a_n$ be a geometric sequence with positive terms and ratio $r$. Then $\log a_n$ is an arithmetic sequence with common difference $\log r$. Conversely, if $b_n$ is an arithmetic sequence with common difference $d$, then $10^{b_n}$ is a geometric sequence with ratio $10^d$.
:::

::: proof
The terms are positive, so the logarithms exist, and $\log a_{n+1} - \log a_n = \log \frac{a_{n+1}}{a_n} = \log r$ for every $n$. Conversely, $\frac{10^{b_{n+1}}}{10^{b_n}} = 10^{b_{n+1} - b_n} = 10^d$ for every $n$, and no power of 10 is 0.
:::

@fig:gsq-log-line shows this for $a_n = 3 \cdot 2^{n-1}$. The points $(n, \log a_n)$ lie on a line with slope $\log 2 \approx 0.301$, as Chapter 2 found for every arithmetic sequence.

::: figure fig:gsq-log-line {fig=s20-gsq-log-line width=0.65}
The points $(n, \log a_n)$ for $a_n = 3 \cdot 2^{n-1}$ and $n = 1$ to 20. They lie on a line with slope $\log 2 \approx 0.301$, which crosses the level $\log 10^6 = 6$ between $n = 19$ and $n = 20$.
:::

::: check chk:gsq-nth-term
1. Find $a_6$ for the geometric sequence $\frac{1}{4}, \frac12, 1, \dots$.
2. A geometric sequence has $a_4 = 40$ and $a_6 = 10$. Find the possible ratios and first terms.
3. A geometric sequence has $a_1 = 5$ and $a_3 = -20$. Why does no such sequence exist?
4. Which is the first term of $1, 1.1, 1.21, \dots$ that is more than 100?
:::
