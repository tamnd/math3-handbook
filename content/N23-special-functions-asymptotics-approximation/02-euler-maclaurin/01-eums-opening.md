---
title: Six digits from ten terms
---

## A sum that converges slowly

By @eq:gz-zeta-even the sum of all $1/k^2$ is $\pi^2/6 = 1.6449340668$. Suppose that we do not know this, and that we add ten terms:
$$ S_{10} = \sum_{k=1}^{10} \frac{1}{k^2} = 1.5497677312 . $$
The error is $0.0952$, so even the second digit is wrong. An error below $10^{-6}$ by addition needs a million terms, because the terms that we leave out have a sum of about $1/N$ after $N$ terms.

But we can say much more about what is missing. The sum $\sum_{k > N} 1/k^2$ is close to $\int_N^\infty x^{-2} \, dx = \frac1N$. This suggests the first correction $\frac{1}{10}$. Next we use trapezoids as in @fig:eums-staircase, and this suggests the correction $-\frac12 \cdot \frac{1}{N^2} = -\frac{1}{200}$. The third correction in the table below is $\frac{1}{6 N^3} = \frac{1}{6000}$. Where it comes from is the question of this chapter.

In this chapter the *error* of an approximation is always the exact value minus the approximation. So a positive error means that the approximation is too small.

::: example ex:eums-basel (Ten terms and their corrections)
We start with $S_{10}$ and add the corrections one after another. The error is $\frac{\pi^2}{6}$ minus the number in the second column.

| Correction | Sum so far | Error |
| --- | --- | --- |
| none | $1.549767731167$ | $9.5 \cdot 10^{-2}$ |
| $+ 1/10$ | $1.649767731167$ | $-4.8 \cdot 10^{-3}$ |
| $- 1/200$ | $1.644767731167$ | $1.66 \cdot 10^{-4}$ |
| $+ 1/6000$ | $1.644934397833$ | $-3.3 \cdot 10^{-7}$ |
| $- 1/(30 \cdot 10^5)$ | $1.644934064500$ | $2.3 \cdot 10^{-9}$ |
| $+ 1/(42 \cdot 10^7)$ | $1.644934066881$ | $-3.3 \cdot 10^{-11}$ |

Ten terms and five corrections give ten correct decimals. The denominators $6, 30, 42$ are those of the Bernoulli numbers $B_2 = \frac16$, $B_4 = -\frac1{30}$ and $B_6 = \frac1{42}$, and the signs agree too.
:::

The table shows another fact. Each error is a little smaller in absolute value than the next correction, and it has the same sign. So the next correction tells us the size of the error, although we do not know the exact value. In @thm:eums-sign-of-error we prove this for a large class of functions.

## A calculation with symbols

There is an old calculation that finds all the corrections at once. It goes back to Lagrange, and it is not a proof. Let $D$ be the operator $f \mapsto f'$. Taylor's formula says
$$ f(x + 1) = f(x) + f'(x) + \frac{f''(x)}{2!} + \cdots = \Big( 1 + D + \frac{D^2}{2!} + \cdots \Big) f(x) = e^D f(x) . $$
So the difference $f(x + 1) - f(x)$ is $(e^D - 1) f(x)$. A sum is the inverse of a difference. Therefore we look for the operator $\frac{1}{e^D - 1}$, and we expand it as if $D$ were a number (@eq:laur-bernoulli):
$$ \frac{1}{e^D - 1} = \frac1D \cdot \frac{D}{e^D - 1} = \frac1D - \frac12 + \frac{B_2}{2!} D + \frac{B_4}{4!} D^3 + \cdots . $$ {#eq:eums-symbols}
The operator $\frac1D$ is integration. The next term is $-\frac12 f$, and then come the odd derivatives. For $f(x) = 1/x^2$ the odd derivative of order $2j - 1$ is $-(2j)! \, x^{-2j-1}$. The sum over $k > N$ has $N$ as its lower end, so the derivative enters with a minus sign. The correction with $B_{2j}$ is $-\frac{B_{2j}}{(2j)!} \cdot \big( -(2j)! \, N^{-2j-1} \big) = B_{2j} / N^{2j+1}$. These are the corrections of the table.

The calculation finds the formula, but it says nothing about the error. It cannot be right as an equation between numbers: for $f(x) = 1/x^2$ the series $\sum_j B_{2j} / N^{2j+1}$ diverges for every $N$, because $|B_{2j}|$ grows like $(2j)!/(2\pi)^{2j}$. @fig:eums-corrections shows what this means in practice. With $N = 3$ the errors decrease at first, and after nine corrections they grow. With $N = 10$ the same must happen, but much later.

::: figure fig:eums-corrections {fig=n23-eums-corrections width=0.85}
The sum of $1/k^2$ from $N$ terms, with the corrections $\frac1N$, $-\frac{1}{2N^2}$ and $m$ further corrections $B_{2j}/N^{2j+1}$, $1 \le j \le m$. The absolute value of the error against $m$, on a logarithmic scale, for $N = 3$ (circles) and $N = 10$ (dots). For $N = 3$ the smallest error is at $m = 9$, and it is $2.3 \cdot 10^{-8}$.
:::

So we need a formula with a remainder. We must see how large the remainder is, and when it is time to stop. The first step is a closer look at the Bernoulli numbers. The remainder will be an integral with a periodic function, and this function is built from polynomials that have the Bernoulli numbers as their values at 0.

::: check chk:eums-opening
1. From the table, how many correct decimals does the sum with the corrections $\frac1{10}$, $-\frac1{200}$ and $\frac1{6000}$ have?
2. Use @eq:eums-symbols to find the correction with $B_2$ for the sum $\sum_{k > N} k^{-3}$.
3. For $f(x) = x^2$ only finitely many terms of @eq:eums-symbols are not 0. What does the calculation give for $f(0) + f(1) + \dots + f(n - 1)$?
:::
