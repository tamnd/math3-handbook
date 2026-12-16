---
title: "Zeno's runner"
---

About 2500 years ago, the Greek thinker Zeno of Elea asked questions about motion that still have names today. His book is lost, and we know his questions mainly from Aristotle and the writers after him [@huggett2024]. This section states two of them and turns them into questions about sums.

## The runner and the halves

The first question is the Dichotomy, which means "cutting in two". A runner wants to cross a track of length 1. Aristotle reports the argument in this form: the runner "must arrive at the half-way stage before it arrives at the goal" [@huggett2024, section 3.1]. Before the second half is done, the runner must cover half of it, which is $\frac14$. Then half of the rest, $\frac18$, and so on. So the run is made of infinitely many parts:
$$ \frac12 + \frac14 + \frac18 + \frac1{16} + \dots $$
Zeno asked how a runner can complete infinitely many tasks in a finite time. To him, the answer seemed to be that the runner never arrives.

Let us add the parts one at a time. Let $S_n$ be the sum of the first $n$ parts. Chapter 8 proved in @prop:dmn-halves that
$$ S_n = \frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n}. $$

| $n$ | 1 | 2 | 3 | 4 | 10 | 20 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $S_n$ | $0.5$ | $0.75$ | $0.875$ | $0.9375$ | $0.99902\dots$ | $0.99999904\dots$ |
| gap $1 - S_n$ | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ | $\frac{1}{1024}$ | $\frac{1}{1\,048\,576}$ |

No sum $S_n$ is equal to 1, since the gap $\frac1{2^n}$ is never 0. But the gap is halved at each step. After 10 parts it is less than one thousandth, and after 20 parts it is less than one millionth. The sums $S_n$ settle near 1, in the sense of Chapter 1: for every band around 1, however narrow, the sums enter it and stay inside.

## Achilles and the tortoise

The second question has a fast runner, Achilles, and a slow tortoise. Achilles runs at $10$ m/s and the tortoise moves at $1$ m/s. The tortoise starts $10$ m ahead. Zeno argued that Achilles never catches the tortoise. When Achilles reaches the place where the tortoise started, the tortoise has moved on. When he reaches that new place, the tortoise has moved on again, and so on without end [@huggett2024, section 3.2].

Let us time each stage. Achilles runs the first $10$ m in $1$ s. In that second, the tortoise moves $1$ m, and Achilles covers this metre in $0.1$ s. In that time the tortoise moves $0.1$ m, which takes Achilles $0.01$ s. Each stage takes $\frac1{10}$ of the time of the stage before it. The total time is
$$ 1 + 0.1 + 0.01 + 0.001 + \dots $$

::: example ex:inf-achilles (The time of the chase)
The first $n$ stages form a geometric series with $a = 1$ and $r = \frac1{10}$. By @thm:gsm-sum they take
$$ S_n = 1 \cdot \frac{1 - 0.1^n}{1 - 0.1} = \frac{10}{9}\left(1 - \frac1{10^n}\right) \text{ s}. $$
So $S_1 = 1$, $S_2 = 1.1$, $S_3 = 1.11$ and $S_4 = 1.111$. The gap $\frac{10}{9} - S_n = \frac{10}{9 \cdot 10^n}$ is divided by 10 at each stage, so the sums settle near $\frac{10}{9}$ s.

Algebra gives the same time in one line. After $t$ seconds Achilles is at $10t$ m and the tortoise at $10 + t$ m. They meet when $10t = 10 + t$, so at $t = \frac{10}{9}$ s $\approx 1.11$ s, at the place $\frac{100}{9}$ m $\approx 11.1$ m (@fig:inf-achilles).
:::

::: figure fig:inf-achilles {fig=s20-inf-achilles width=0.65}
The places of Achilles (steep line) and the tortoise (flat line) against time. The dots mark the ends of the first stages, at the times $1$, $1.1$ and $1.11$ s. They crowd towards the meeting point at $t = \frac{10}{9}$ s.
:::

@fig:inf-achilles shows why Zeno's argument does not stop Achilles. The infinitely many stages all happen before the time $\frac{10}{9}$ s.

## What does an endless sum mean?

We have now met two endless sums, $\frac12 + \frac14 + \dots$ and $1 + 0.1 + 0.01 + \dots$. We cannot add all the terms, since there is no last term. But we can add the first $n$ terms for each $n$, and look at the list of these finite sums. In both examples the list settles near one number, and that number is the length of the run or the time of the chase.

Not every endless sum behaves like this. The sum $1 + 1 + 1 + \dots$ grows beyond every number. The sum $1 - 1 + 1 - 1 + \dots$ gives the finite sums $1, 0, 1, 0, \dots$, which never settle. The next section turns the idea of "the finite sums settle near a number" into a definition, and the later sections study the cases where they do not.

::: check chk:inf-zeno
1. Write the first five sums $S_1, \dots, S_5$ of $\frac12 + \frac14 + \frac18 + \dots$ as fractions.
2. From which $n$ on is the gap $1 - S_n$ less than $0.0001$?
3. A tortoise starts $20$ m ahead of Minh, who runs at $10$ m/s. The tortoise moves at $1$ m/s. Write the times of the first three stages of the chase, and find the time when Minh catches the tortoise.
4. Write the first six finite sums of $2 - 2 + 2 - 2 + \dots$. Do they settle near one number?
:::
