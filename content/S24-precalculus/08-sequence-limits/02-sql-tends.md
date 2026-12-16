---
title: "What it means to tend to a number"
---

"The terms close in on 1" is a description, not a definition. We need a test that a sequence passes or fails, without a picture and without a table. It is the test that S20 used for the sum of a series in @def:inf-sum. From some point on, every term must be within a given tolerance of the limit, however small the tolerance is.

## The definition

::: definition def:sql-limit (The limit of a sequence)
A number $L$ is the **limit of a sequence** $a_1, a_2, a_3, \dots$ if for every tolerance $\varepsilon > 0$ there is a whole number $N$ such that
$$ |a_n - L| < \varepsilon \quad \text{for every } n \ge N. $$
Then we say that the sequence *tends to* $L$, or *converges to* $L$, and we write
$$ \lim_{n \to \infty} a_n = L \qquad \text{or} \qquad a_n \to L. $$
A sequence that has a limit is *convergent*, and one that has none is *divergent*.
:::

The symbol $\varepsilon$ is the Greek letter epsilon. By @sec:ieq-absolute, the inequality $|a_n - L| < \varepsilon$ says that $a_n$ lies in the open interval from $L - \varepsilon$ to $L + \varepsilon$. In a picture of dots, this interval is a horizontal band around the height $L$. The definition says: for every band around $L$, however thin, the dots from some index on all lie inside it. The index $N$ may depend on $\varepsilon$, and a thinner band usually needs a larger $N$. The sign $\infty$ in $\lim_{n \to \infty}$ is not a number. It is part of the phrase "as $n$ grows without end".

It helps to think of the definition as a game between two players. One player chooses a tolerance $\varepsilon$, as small as she likes. The other must answer with an $N$ that works. The limit is $L$ if the second player can always answer.

::: example ex:sql-one-over-n (The sequence 1/n)
We prove that $\frac{1}{n} \to 0$. Let $\varepsilon > 0$. Choose a whole number $N > \frac{1}{\varepsilon}$. For every $n \ge N$,
$$ \left|\frac1n - 0\right| = \frac1n \le \frac1N < \varepsilon. $$
For $\varepsilon = 0.001$ the answer $N = 1001$ works, and for $\varepsilon = 10^{-6}$ the answer $N = 1\,000\,001$ works.
:::

In the same way, $\frac{1}{\sqrt n} \to 0$: choose $N > \frac{1}{\varepsilon^2}$, so that $\sqrt{n} \ge \sqrt N > \frac{1}{\varepsilon}$ for $n \ge N$. And a constant sequence $a_n = c$ tends to $c$, with $N = 1$ for every $\varepsilon$.

::: example ex:sql-rational (A quotient that tends to 2)
Let $a_n = \frac{2n + 1}{n + 3}$. The first terms are $0.75$, $1$, $1.17$, $1.29$, and for large $n$ the numerator is about twice the denominator. We prove that $a_n \to 2$. First compute the distance to 2:
$$ a_n - 2 = \frac{2n + 1 - 2(n + 3)}{n + 3} = -\frac{5}{n + 3}, \qquad \text{so} \qquad |a_n - 2| = \frac{5}{n + 3}. $$
Let $\varepsilon > 0$. Then $\frac{5}{n + 3} < \varepsilon$ exactly when $n + 3 > \frac{5}{\varepsilon}$. So any whole number $N > \frac{5}{\varepsilon} - 3$ works. For $\varepsilon = 0.1$ we need $n > 47$, so $N = 48$, as @fig:sql-band shows.
:::

::: figure fig:sql-band {fig=s24-sql-band width=0.9}
The terms $a_n = \frac{2n + 1}{n + 3}$ and the band from $1.9$ to $2.1$. The term $a_{47} = 1.9$ is on the edge of the band, and every term from $N = 48$ on lies inside it.
:::

The method of the example works for many sequences. Write $|a_n - L|$ in a short form, bound it from above by an expression that is easy to make small, and solve for $n$. The $N$ need not be the smallest one that works. Any $N$ that works is a correct answer, and a larger one is often easier to find.

::: pitfall pit:sql-closer (Getting closer is not enough)
The terms of $\frac1n$ get closer to $-1$ at every step, since $\frac1n + 1$ decreases. Yet $-1$ is not the limit: the distance to $-1$ never falls below 1. The definition asks that the distance falls below every tolerance, not that it shrinks. Also, the limit need not be approached step by step. The sequence $\frac{1 + (-1)^n}{n}$ is $0, 1, 0, \frac12, 0, \frac13, \dots$, and it tends to 0, although it moves away from 0 at every even step and reaches 0 at every odd one.
:::

## A limit is unique

Could a sequence close in on two numbers at once? The picture says no: two different heights have bands that do not meet, and the dots cannot lie in both. The triangle inequality makes this a proof.

::: proposition prop:sql-unique (A sequence has at most one limit)
If $a_n \to L$ and $a_n \to M$, then $L = M$.
:::

::: proof
Suppose that $L \ne M$, and let $\varepsilon = \frac{|L - M|}{2} > 0$. There is an $N_1$ with $|a_n - L| < \varepsilon$ for $n \ge N_1$, and an $N_2$ with $|a_n - M| < \varepsilon$ for $n \ge N_2$. Take $n$ larger than both. By @thm:ieq-triangle,
$$ |L - M| = |(L - a_n) + (a_n - M)| \le |a_n - L| + |a_n - M| < 2\varepsilon = |L - M|, $$
which is impossible. So $L = M$.
:::

So we may speak of *the* limit. The same argument shows that some sequences have none.

::: example ex:sql-alternating (The sequence (-1) to the n has no limit)
Suppose that $(-1)^n \to L$. Take $\varepsilon = 1$. From some $N$ on, every term is within 1 of $L$. Among these terms are 1 and $-1$, so $|1 - L| < 1$ and $|-1 - L| < 1$. Then by @thm:ieq-triangle
$$ 2 = |(1 - L) + (L + 1)| \le |1 - L| + |L + 1| < 2, $$
which is impossible. So $(-1)^n$ is divergent.
:::

## A convergent sequence is bounded

A sequence is *bounded* if there is a number $B$ with $|a_n| \le B$ for every $n$, so that all its dots lie in one band around the axis.

::: proposition prop:sql-bounded (Convergent sequences are bounded)
Every convergent sequence is bounded.
:::

::: proof
Let $a_n \to L$. Take $\varepsilon = 1$: there is an $N$ with $|a_n - L| < 1$ for $n \ge N$. For these $n$, @thm:ieq-triangle gives $|a_n| \le |a_n - L| + |L| < 1 + |L|$. Only the finitely many terms $a_1, \dots, a_{N-1}$ remain. Let $B$ be the largest of the numbers $|a_1|, \dots, |a_{N-1}|$ and $1 + |L|$. Then $|a_n| \le B$ for every $n$.
:::

The converse is false: $(-1)^n$ is bounded by 1 and has no limit. But the proposition gives a quick test for divergence. The sequence $\sqrt{n}$ is not bounded, so it has no limit.

::: check chk:sql-tends
1. For $a_n = \frac{3}{n}$, find an $N$ such that $|a_n| < 0.01$ for every $n \ge N$.
2. Prove that $\frac{n}{n + 1} \to 1$. For $\varepsilon = 0.05$, which is the smallest $N$ that works?
3. Does the sequence $1, 0, 1, 0, \dots$ have a limit? Use the argument of @ex:sql-alternating.
4. Give a bounded sequence that has no limit, and an unbounded one.
:::
