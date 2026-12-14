---
title: Exercises
---

::: exercise exr:ser-first-partial-sums {level=1}
For the series $\sum_{n=1}^\infty \frac{3}{4^n}$, compute $s_1, s_2, s_3, s_4$ as decimals, find a formula for $s_n$, and find the sum. How many terms make $s_n$ larger than $0.999$?
:::

::: exercise exr:ser-decide-basic {level=1}
Decide whether each series converges, and name the test that you use.

1. $\sum \frac{n}{3n + 1}$.
2. $\sum \frac{1}{n^2 + n + 1}$.
3. $\sum \frac{5}{2^n}$.
4. $\sum \frac{1}{\sqrt[3]{n}}$.
5. $\sum \frac{n + 1}{n^3}$.
:::

::: exercise exr:ser-ratio-basic {level=1}
Use the ratio test to decide whether each series converges: $\sum \frac{n^3}{3^n}$, $\sum \frac{4^n}{n!}$, $\sum \frac{n!}{10^n}$. For which of the three does the ratio test give no answer?
:::

::: exercise exr:ser-alternating-basic {level=1}
Show that $1 - \frac13 + \frac15 - \frac17 + \cdots$ converges. How many terms does @thm:alternating-series-test ask for to be sure of the sum within $10^{-2}$? (In Chapter 16 the sum is $\pi/4$.)
:::

::: exercise exr:ser-abs-cond {level=1}
Say for each series whether it converges absolutely, converges conditionally or diverges.

1. $\sum \frac{(-1)^n}{\sqrt{n}}$.
2. $\sum \frac{(-1)^n}{n^3}$.
3. $\sum (-1)^n \frac{n}{n^2 + 1}$.
4. $\sum (-1)^n \frac{2^n}{n^2}$.
:::

::: exercise exr:ser-telescoping-two {level=2}
Write $\frac{1}{n(n + 2)}$ as $\frac{A}{n} + \frac{B}{n + 2}$. Find $s_n$ for $\sum_{n=1}^\infty \frac{1}{n(n + 2)}$ and the sum of the series.
:::

::: exercise exr:ser-nth-root-n {level=2}
Show that $\sqrt[n]{n} \to 1$. Write $\sqrt[n]{n} = 1 + h_n$ with $h_n \ge 0$, and use the binomial theorem to show $n \ge \frac{n(n - 1)}{2} h_n^2$ for $n \ge 2$.
:::

::: exercise exr:ser-limit-comparison {level=2}
Decide whether these series converge.

1. $\sum \bigl(\sqrt{n + 1} - \sqrt{n}\bigr)$.
2. $\sum \frac{\sqrt{n + 1} - \sqrt{n}}{n}$.
3. $\sum \frac{1}{n^{1 + 1/n}}$.
:::

::: exercise exr:ser-condensation-log {level=2}
This exercise uses $\ln$, which Chapter 16 defines; use only that $\ln$ is increasing, positive on $(1, \infty)$ and that $\ln 2^k = k \ln 2$. Show with @prop:ser-condensation that $\sum_{n \ge 2} \frac{1}{n \ln n}$ diverges and that $\sum_{n \ge 2} \frac{1}{n (\ln n)^2}$ converges.
:::

::: exercise exr:ser-brackets {level=2}
Let $\sum a_n$ converge to $L$, and let $1 \le n_1 < n_2 < \cdots$. Group the terms as $b_1 = a_1 + \dots + a_{n_1}$, $b_2 = a_{n_1 + 1} + \dots + a_{n_2}$, and so on. Show that $\sum b_k$ converges to $L$. Show by an example that the converse fails.
:::

::: exercise exr:ser-error-compute {level=2 compute=true}
Use the function `AlternatingSum` of @sec:series-alternating, or your own program, on $1 - \frac13 + \frac15 - \cdots$ (whose sum is $\pi/4$ by Chapter 16).

1. How many terms does it add for the tolerances $10^{-2}$, $10^{-4}$ and $10^{-6}$? Compare the true errors with the bounds.
2. Use `RatioSum` on $\sum_{n \ge 1} \frac{1}{n^2 2^n}$ with $q = \tfrac12$ and $m = 1$. Why are these values of $q$ and $m$ valid? How many terms give the sum within $10^{-10}$?
:::

::: exercise exr:ser-mertens-check {level=2 compute=true}
Let $a_n = \frac{(-1)^n}{n + 1}$ and $b_n = \frac{1}{2^n}$ for $n \ge 0$, so that $\sum a_n = \ln 2$ (Chapter 16) and $\sum b_n = 2$. Compute with a program the terms $c_n$ of the Cauchy product and the partial sums $C_N = c_0 + \dots + c_N$ for $N = 10, 100, 1000$. Compare with $2 \ln 2 \approx 1.386294$. Which result of the chapter predicts that $C_N$ converges, although $\sum a_n$ converges only conditionally?
:::

::: exercise exr:ser-root-stronger {level=3}
1. Let $a_n = 2^{-n + (-1)^n}$. Show that the ratios $a_{n+1}/a_n$ have no limit, but that $\sqrt[n]{a_n} \to \tfrac12$. Does $\sum a_n$ converge?
2. Let $a_n > 0$ with $a_{n+1}/a_n \to q$, where $0 < q < \infty$. Show that $\sqrt[n]{a_n} \to q$. So whenever the ratio test decides, the root test decides the same way.
:::

::: exercise exr:ser-rearrange-infinity {level=3}
Find a rearrangement of $1 - \frac12 + \frac13 - \frac14 + \cdots$ whose partial sums tend to $\infty$. Prove that each term appears exactly once and that the partial sums tend to $\infty$.
:::

::: exercise exr:ser-pos-neg-parts {level=3}
For a real number $x$ let $x^+ = \max(x, 0)$ and $x^- = \max(-x, 0)$, so that $x = x^+ - x^-$ and $|x| = x^+ + x^-$. Show that $\sum a_n$ converges absolutely exactly when $\sum a_n^+$ and $\sum a_n^-$ both converge, and that then $\sum a_n = \sum a_n^+ - \sum a_n^-$. Show that for a conditionally convergent series both $\sum a_n^+$ and $\sum a_n^-$ diverge.
:::

::: exercise exr:ser-sqrt-terms {level=3}
Let $a_n \ge 0$ and let $\sum a_n$ converge. Show that $\sum \frac{\sqrt{a_n}}{n}$ converges. Show by an example that $\sum \sqrt{a_n}$ can diverge.
:::

::: exercise exr:ser-n-an {level=3}
Let $(a_n)$ be decreasing with $a_n \ge 0$, and let $\sum a_n$ converge. Show that $n a_n \to 0$. Show by an example that the condition "decreasing" is needed.
:::

::: exercise exr:ser-primes {level=4 source=aigner2018}
Let $p_1 = 2, p_2 = 3, p_3 = 5, \dots$ be the primes. Show that $\sum_i \frac{1}{p_i}$ diverges by the following counting argument of Erdős. Suppose the series converges. Then there is a $k$ with $\sum_{i > k} \frac{1}{p_i} < \frac12$. Call the primes $p_1, \dots, p_k$ small and the others big, and fix a large $N$.

1. Show that at most $N/2$ of the numbers $1, \dots, N$ have a big prime factor.
2. Write each number $n \le N$ with only small prime factors as $n = m^2 r$ with $r$ a product of distinct small primes. Show that there are at most $2^k \sqrt{N}$ such numbers.
3. Find an $N$ for which parts 1 and 2 contradict each other.
:::

## Talk about it

- Discuss with a partner what it means to add infinitely many numbers. Is $0.999\ldots = 1$ a fact about numbers or a choice of definition?
- The harmonic series diverges, but a computer that adds its terms in floating point stops growing at some point. Discuss why, and what this says about numerical evidence for convergence.
- Discuss why the order of the terms matters for $1 - \frac12 + \frac13 - \cdots$ but not for $1 - \frac14 + \frac19 - \cdots$. Use @fig:ser-rearrangement.
- Explain to a friend, with @fig:ser-harmonic-blocks, why $1 + \frac12 + \frac13 + \cdots$ grows past any bound although its terms tend to 0.
- A small project: write a program that runs the greedy rule of @thm:riemann-rearrangement for a target $c$ that the user chooses, and draw the partial sums. How many terms are needed to stay within $0.01$ of $c = 2$? Compare with $c = -1$.
