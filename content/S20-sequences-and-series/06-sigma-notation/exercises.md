---
title: Exercises
---

::: exercise exr:sig-expand {level=1}
Write out the terms and compute: (a) $\sum_{k=1}^{5} k^3$, (b) $\sum_{k=2}^{6} (3k - 1)$, (c) $\sum_{j=0}^{4} 2^j$, (d) $\sum_{k=1}^{4} (-1)^k k$.
:::

::: exercise exr:sig-write {level=1}
Write each sum with the sign $\sum$: (a) $3 + 6 + 9 + \dots + 90$, (b) $1 + \frac12 + \frac13 + \dots + \frac{1}{50}$, (c) $1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 19 \cdot 20$, (d) $1 - \frac12 + \frac13 - \frac14 + \dots - \frac{1}{100}$.
:::

::: exercise exr:sig-count {level=1}
How many terms has each sum? (a) $\sum_{k=1}^{40} a_k$, (b) $\sum_{k=0}^{40} a_k$, (c) $\sum_{k=7}^{25} a_k$, (d) $\sum_{k=m}^{2m} a_k$ for a whole number $m \ge 1$.
:::

::: exercise exr:sig-const {level=1}
Compute (a) $\sum_{k=1}^{12} 5$, (b) $\sum_{k=3}^{10} 4$, (c) $\sum_{k=1}^{n} n$, (d) $\sum_{k=1}^{n} (n - k)$.
:::

::: exercise exr:sig-linear {level=1}
Use the rules of @sec:sig-rules and the table of @sec:sig-known. Compute (a) $\sum_{k=1}^{20} (4k - 3)$, (b) $\sum_{k=1}^{30} (7 - 2k)$, (c) $\sum_{k=11}^{30} k$.
:::

::: exercise exr:sig-shift {level=1}
Write each sum with the index from 0, then compute it: (a) $\sum_{k=1}^{10} (k - 1)^2$, (b) $\sum_{k=3}^{12} 2^{k-3}$.
:::

::: exercise exr:sig-tele-basic {level=1}
Compute (a) $\sum_{k=1}^{50} \left((k + 1)^2 - k^2\right)$, (b) $\sum_{k=1}^{30} \left(2^{k+1} - 2^k\right)$, (c) $\sum_{k=1}^{9} \left(\frac1k - \frac{1}{k + 1}\right)$.
:::

::: exercise exr:sig-true-false {level=2}
True or false? Give a reason, or a counterexample with $n = 2$.

(a) $\sum_{k=1}^{n} 3a_k = 3\sum_{k=1}^{n} a_k$. (b) $\sum_{k=1}^{n} (a_k + 1) = \sum_{k=1}^{n} a_k + 1$. (c) $\sum_{k=1}^{n} a_k^2 = \left(\sum_{k=1}^{n} a_k\right)^2$. (d) $\sum_{k=1}^{n} a_k = \sum_{k=0}^{n-1} a_{k+1}$. (e) $\sum_{k=1}^{n} a_{k+1} = \sum_{k=1}^{n} a_k + a_{n+1}$.
:::

::: exercise exr:sig-from-data {level=2}
You know that $\sum_{k=1}^{20} a_k = 50$, $\sum_{k=1}^{20} b_k = 30$ and $\sum_{k=1}^{20} a_k^2 = 400$. Find (a) $\sum_{k=1}^{20} (2a_k - 3b_k + 1)$, (b) $\sum_{k=1}^{20} (a_k + 2)^2$.
:::

::: exercise exr:sig-up-to-2n {level=2}
Show with the rules that $\sum_{k=1}^{n} 2k = n(n + 1)$. Then compute $\sum_{k=n+1}^{2n} k$, the sum of the second half of the numbers from 1 to $2n$. Check your formula with $n = 3$.
:::

::: exercise exr:sig-alternating {level=2}
(a) Show that $\sum_{k=1}^{2n} (-1)^k k = n$. Put the terms in pairs. (b) Compute $\sum_{k=1}^{100} (-1)^{k+1} k^2 = 1 - 4 + 9 - 16 + \dots - 10\,000$. Use $(2j - 1)^2 - (2j)^2 = 1 - 4j$.
:::

::: exercise exr:sig-tele-odd {level=2}
Show that $\frac{1}{(2k - 1)(2k + 1)} = \frac12\left(\frac{1}{2k - 1} - \frac{1}{2k + 1}\right)$. Use it to prove that $\sum_{k=1}^{n} \frac{1}{(2k - 1)(2k + 1)} = \frac{n}{2n + 1}$.
:::

::: exercise exr:sig-roots {level=2}
Show that $\frac{1}{\sqrt{k} + \sqrt{k + 1}} = \sqrt{k + 1} - \sqrt{k}$. Then compute $\sum_{k=1}^{99} \frac{1}{\sqrt{k} + \sqrt{k + 1}}$.
:::

::: exercise exr:sig-factorial {level=2}
Recall that $k! = 1 \cdot 2 \cdot \ldots \cdot k$. Show that $(k + 1)! - k! = k \cdot k!$, and prove that $\sum_{k=1}^{n} k \cdot k! = (n + 1)! - 1$. Check it with $n = 3$.
:::

::: exercise exr:sig-terms-from-sums {level=2}
The sums of a sequence are $\sum_{k=1}^{n} a_k = n^2(n + 1)$ for every $n \ge 1$. Find $a_1$, $a_2$ and a formula for $a_k$. Use @prop:sig-guess to check your formula.
:::

::: exercise exr:sig-tele-three {level=3}
Show that $\frac{1}{k(k + 1)(k + 2)} = \frac12\left(\frac{1}{k(k + 1)} - \frac{1}{(k + 1)(k + 2)}\right)$, and find $\sum_{k=1}^{n} \frac{1}{k(k + 1)(k + 2)}$.
:::

::: exercise exr:sig-factorial-fraction {level=3}
Find $\sum_{k=1}^{n} \frac{k}{(k + 1)!}$. Compute the sum for $n = 1, 2, 3$ first, guess a formula, and prove it.
:::

::: exercise exr:sig-k-two-k {level=3}
Let $S = \sum_{k=1}^{n} k \cdot 2^k$. Write $2S$ as a sum, shift its index, and compute $2S - S$. Show that $S = (n - 1)2^{n+1} + 2$.
:::

## Talk about it

1. Is $\sum_{k=1}^{10} k^2$ easier to read than $1 + 4 + 9 + \dots + 100$? When would you use the three dots, and when the sign?
2. Euler wrote $\Delta$ for a difference and $\Sigma$ for a sum (see the notes). Why are the Greek forms of S and D good choices? Find other signs in mathematics that come from the first letter of a word.
3. A telescoping sum folds up like a telescope. Can you find another picture for it, from a ladder, a staircase or a walk?
