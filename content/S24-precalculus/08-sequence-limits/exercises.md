---
title: Exercises
---

::: exercise exr:sql-terms {level=1}
Write the first five terms of each sequence, draw its dots, and say whether it seems to have a limit: (a) $a_n = \frac{n - 1}{n + 1}$; (b) $b_n = (-2)^n$; (c) $c_n = \cos(n\pi)$; (d) $d_n = \frac{n + (-1)^n}{n}$.
:::

::: exercise exr:sql-find-n {level=1}
Let $a_n = \frac{n + 2}{n}$. Compute $|a_n - 1|$, find the smallest $N$ with $|a_n - 1| < 0.01$ for every $n \ge N$, and prove that $a_n \to 1$.
:::

::: exercise exr:sql-rational {level=1}
Find the limits, or say why there is none: (a) $\frac{7n - 2}{3n + 4}$; (b) $\frac{n^2 + 1}{2n^3 - n}$; (c) $\frac{(2n + 1)^2}{n^2 + 5}$; (d) $\frac{n^3}{n^2 + 1}$.
:::

::: exercise exr:sql-cobweb-draw {level=1}
Draw the cobweb of $x_{n+1} = \frac{x_n}{2} + 1$ from $x_0 = 0$ and from $x_0 = 4$, and list the first five terms of each. Which number do both approach? Show that $x_n - 2$ is halved at each step, and conclude that $x_n \to 2$.
:::

::: exercise exr:sql-heron5 {level=1}
Use Heron's rule $x_{n+1} = \frac12\left(x_n + \frac{5}{x_n}\right)$ from $x_0 = 2$ to compute $x_1$, $x_2$ and $x_3$. How many decimals of $\sqrt5 = 2.236\,067\,977\ldots$ does each one get right?
:::

::: exercise exr:sql-sign {level=2}
Let $a_n \ge 0$ for every $n$, and let $a_n \to L$. Prove that $L \ge 0$. Use the tolerance $\varepsilon = -L$ if $L < 0$. Then deduce: if $a_n \le b_n$ for every $n$, $a_n \to A$ and $b_n \to B$, then $A \le B$. Show by an example that $a_n < b_n$ for every $n$ does not give $A < B$.
:::

::: exercise exr:sql-squeeze-use {level=2}
Use the squeeze to find the limits: (a) $\frac{2 + \sin n}{n^2}$; (b) $\frac{(-1)^n}{\sqrt{n}}$; (c) $\frac{n + \cos n}{n}$; (d) $\frac{\lfloor 10n/3 \rfloor}{n}$, where $\lfloor x \rfloor$ is the largest whole number at most $x$.
:::

::: exercise exr:sql-conjugate {level=2}
Show that $\sqrt{n^2 + n} - n \to \frac12$. Multiply and divide by $\sqrt{n^2 + n} + n$, then divide the numerator and the denominator by $n$. Why is it wrong to argue that $\sqrt{n^2 + n}$ and $n$ are both about $n$, so their difference tends to 0?
:::

::: exercise exr:sql-infinity {level=2}
Prove from the definition that $n^2 - 3n \to \infty$. Then show that $\frac{n^2 + 1}{n + 1} \to \infty$ by writing it as $n - 1 + \frac{2}{n + 1}$.
:::

::: exercise exr:sql-geometric {level=2}
Let $|r| < 1$ and $S_n = a + ar + \dots + ar^{n-1} = \frac{a(1 - r^n)}{1 - r}$. Use $r^n \to 0$ and @thm:sql-rules to prove that $S_n \to \frac{a}{1 - r}$. This is @thm:igs-sum of S20, proved again with the rules.
:::

::: exercise exr:sql-compare {level=2}
(a) Order by speed of growth: $n^3$, $3^n$, $n!$, $\sqrt{n}$, $\log_2 n$, $1.5^n$, $n^n$. (b) Find the limits of $\frac{2^n}{n^5}$, $\frac{10^n}{n!}$ and $\frac{n^2 \cdot 2^n}{3^n}$.
:::

::: exercise exr:sql-nth-root {level=3}
Prove that $n^{1/n} \to 1$. Write $n^{1/n} = 1 + d_n$ with $d_n \ge 0$, and keep one term of the [[binomial-theorem-school|binomial theorem]] for $(1 + d_n)^n$ to show that $n \ge \frac{n(n - 1)}{2}\,d_n^2$ for $n \ge 2$.
:::

::: exercise exr:sql-nested {level=3}
Let $x_1 = 1$ and $x_{n+1} = \sqrt{2 + x_n}$. Prove by induction that $1 \le x_n < x_{n+1} < 2$ for every $n$. Use @thm:sql-monotone and @ex:sql-fixed to find the limit. What changes if $x_1 = 3$?
:::

::: exercise exr:sql-e-squared {level=3}
Use @prop:sql-e-limit and the rules to find the limits of $\left(1 + \frac1n\right)^{2n}$ and $\left(1 + \frac{1}{2n}\right)^{n}$. For the second, first show that $a_{2n} \to e$, where $a_n = \left(1 + \frac1n\right)^n$.
:::

::: exercise exr:sql-fibonacci {level=3}
Let $F_n$ be the [[fibonacci-sequence|Fibonacci numbers]] and $r_n = \frac{F_{n+1}}{F_n}$, so $r_1 = 1$, $r_2 = 2$, $r_3 = 1.5$. Show that $r_{n+1} = 1 + \frac{1}{r_n}$ and $r_n \ge 1$. Let $\varphi = \frac{1 + \sqrt5}{2}$, the [[golden-number|golden number]], so that $\varphi = 1 + \frac{1}{\varphi}$. Prove that $|r_{n+1} - \varphi| \le \frac{|r_n - \varphi|}{\varphi}$, and conclude that $r_n \to \varphi$.
:::

::: exercise exr:sql-outside {level=3}
A regular polygon with $n$ sides around the unit circle, touching it at the midpoints of its sides, has half the perimeter $q_n = n\tan\frac{\pi}{n}$. Compute $q_6$ and $q_{96}$. Prove that $q_n \to \pi$, using @prop:sql-pi and @prop:sql-inside. Archimedes found $\pi < 3\frac17$ from $q_{96}$. Check that $q_{96} < 3\frac17$.
:::

::: exercise exr:sql-cesaro {level=4}
Let $a_n \to 0$ and $m_n = \frac{a_1 + a_2 + \dots + a_n}{n}$. Prove that $m_n \to 0$. Then show that $a_n \to L$ gives $m_n \to L$, and give an example where $m_n$ has a limit but $a_n$ has none.
:::

::: exercise exr:sql-sine-button {level=4}
Press the sine button again and again: $x_{n+1} = \sin x_n$, with any $x_0$. Prove that $x_n \to 0$. Use $0 < \sin x < x$ for $0 < x \le 1$, which follows from @thm:nfo-sinc. Starting from $x_0 = 1$, the terms are $x_{10} = 0.463$ and $x_{100} = 0.169$. Compare this speed with the cosine button of @prop:sql-cos, and explain the difference from the proofs.
:::

## Talk about it

1. A friend says: "$0.999\ldots$ never reaches 1, it only gets closer and closer." Use the definition of a limit, and the sequence $1 - 10^{-n}$, to explain what the decimal $0.999\ldots$ means and why it equals 1.
2. Are the first million terms of a sequence enough to know its limit? Discuss @pit:sql-table and the ladder of growth.
3. Why does the definition of a limit say "for every $\varepsilon$" first and "there is an $N$" second? What would the definition mean with the order changed: "there is an $N$ such that for every $\varepsilon$"?

Project: Use a spreadsheet to compare four ways of computing $\sqrt{10}$: Heron's rule from $x_0 = 3$, the rule $x_{n+1} = \frac{10}{x_n}$, the rule $x_{n+1} = \frac{x_n + 10}{x_n + 1}$, and bisection of the interval $[3, 4]$. For each, record the number of correct decimals after 1, 2, 5 and 10 steps. Draw the cobwebs of the recursive rules, and explain from the pictures which rules converge, which do not, and why Heron's rule is the fastest.
