---
title: The number -1/12
---

## A smooth end for a divergent sum

No method of this chapter sums $1 + 2 + 3 + \cdots$ so far. Still the number $-\frac{1}{12}$ is attached to this series in many places. In this section we say exactly what is true.

The partial sum $\sum_{n \le N} n = \frac{N^2}{2} + \frac N2$ ends suddenly at $n = N$. We replace the sharp end by a smooth one. Let $\eta \colon [0, \infty) \to \mathbb{C}$ be a function with a continuous derivative (one-sided at 0), with $\eta(0) = 1$ and with *compact support*: there is an $L$ with $\eta(x) = 0$ for $x \ge L$. For $N > 0$ the finite sum
$$ \sum_{n=1}^{\infty} a_n \, \eta \Big( \frac nN \Big) $$ {#eq:smby-smooth-sum}
is a **smooth cutoff sum** of the series. This is the mean of @sec:smby-kernel with $\varepsilon = \frac1N$. For a convergent series it tends to the sum: we apply @thm:smby-cutoff-regular to the real functions $\operatorname{Re} \eta$ and $\operatorname{Re} \eta + \operatorname{Im} \eta$. Both have the value 1 at 0, and they have bounded variation, since $\eta'$ is bounded and $\eta$ has compact support. For a divergent series it need not have a limit, but we can ask how it grows.

::: theorem thm:smby-smooth-cutoff (Smooth cutoff of the sum of all n) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $\eta \colon [0, \infty) \to \mathbb{C}$ have compact support, four continuous derivatives (one-sided at 0) and $\eta(0) = 1$. Then
$$ \sum_{n=1}^{\infty} n \, \eta \Big( \frac nN \Big) = N^2 \int_0^\infty x \, \eta(x) \, dx - \frac{1}{12} + O \Big( \frac{1}{N^2} \Big) , \qquad N \to \infty . $$ {#eq:smby-smooth-cutoff}
The number $N$ need not be an integer. The constant in $O$ depends on $\eta$. For the error $\rho_N$ we have
$$ \Big| \rho_N - \frac{\eta''(0)}{240 \, N^2} \Big| \le \frac{1}{720 \, N^2} \int_0^\infty \big| 4 \eta'''(x) + x \, \eta^{(4)}(x) \big| \, dx . $$
:::

::: proof
Let $\eta(x) = 0$ for $x \ge L$, and let $b \ge NL$ be an integer. We use the Euler-Maclaurin formula in the form @eq:eums-even-form with $a = 0$, $m = 2$ and $f(x) = x \, \eta(\frac xN)$. With $u = \frac xN$ the derivatives are
$$ f'(x) = \eta(u) + u \, \eta'(u) , \qquad f'''(x) = \frac{3 \eta''(u) + u \, \eta'''(u)}{N^2} , \qquad f^{(4)}(x) = \frac{4 \eta'''(u) + u \, \eta^{(4)}(u)}{N^3} . $$
At $x = b$ the function and its derivatives up to the order 4 are 0. At $x = 0$ we have $f(0) = 0$, $f'(0) = 1$ and $f'''(0) = 3 \eta''(0) / N^2$. So the integral is $\int_0^b f(x) \, dx = N^2 \int_0^\infty u \, \eta(u) \, du$. The two corrections are
$$ T_1 = \frac{B_2}{2!} (0 - 1) = -\frac{1}{12} , \quad T_2 = \frac{B_4}{4!} \Big( 0 - \frac{3 \eta''(0)}{N^2} \Big) = \frac{\eta''(0)}{240 \, N^2} . $$
Here $B_2 = \frac16$ and $B_4 = -\frac1{30}$.

The remainder is $-\frac{1}{4!} \int_0^b \tilde B_4 f^{(4)} \, dx$. By @eq:eums-bernoulli-size, $|\tilde B_4| \le |B_4| = \frac{1}{30}$, so it is at most
$$ \frac{1}{720} \int_0^b |f^{(4)}(x)| \, dx = \frac{1}{720 \, N^2} \int_0^\infty |4 \eta'''(u) + u \, \eta^{(4)}(u)| \, du . $$
The last integral is finite, because $\eta$ has compact support.
:::

The three parts of @eq:smby-smooth-cutoff have different roles. The first part is large, and its factor $C_\eta = \int_0^\infty x \eta(x) \, dx$ depends on the cutoff. The last part tends to 0. The constant $-\frac{1}{12}$ is the same for all $\eta$. It is $\zeta(-1)$ by @prop:gz-zeta-bernoulli, and it comes from $B_2$. In the same way $\sum n^3 \eta(\frac nN)$ has the constant $\zeta(-3) = \frac{1}{120}$, see @exr:smby-zeta-3.

::: example ex:smby-cutoffs (Three cutoff functions)
Let $\eta_1(x) = (1 - x)^5$, $\eta_2(x) = (1 - x^2)^5$ and $\eta_3(x) = \exp \big( 1 - \frac{1}{1 - x^2} \big)$ for $0 \le x < 1$, and let all three be 0 for $x \ge 1$. They have four continuous derivatives on $[0, \infty)$. The factors are $C_1 = \frac{1}{42}$, $C_2 = \frac{1}{12}$ and $C_3 = 0.2018263$. The table has the sums minus $C_\eta N^2$.

| $N$ | $\eta_1$ | $\eta_2$ | $\eta_3$ |
| --- | --- | --- | --- |
| 10 | $-0.0825024$ | $-0.0837660$ | $-0.0922356$ |
| 20 | $-0.0831251$ | $-0.0834385$ | $-0.0824962$ |
| 100 | $-0.0833250$ | $-0.0833375$ | $-0.0833342$ |

All columns tend to $-\frac1{12} = -0.0833333$. The sums themselves are far apart: for $N = 100$ they are $238.01$, $833.25$ and $2018.18$. @fig:smby-parabola shows both facts.
:::

::: figure fig:smby-parabola {fig=n23-smby-parabola width=1}
(a) The smooth cutoff sums of $1 + 2 + 3 + \cdots$ against $N$ for the functions $\eta_3$, $\eta_2$ and $\eta_1$ of @ex:smby-cutoffs, from top to bottom. The dashed parabolas $C_\eta N^2 - \frac{1}{12}$ are different, but they meet the vertical axis in the same point $-\frac{1}{12}$ (dot). (b) The sums minus $C_\eta N^2$ for $2 \le N \le 12$. All three curves approach the level $-\frac{1}{12}$ (dashed), the curve of $\eta_3$ with waves of decreasing height.
:::

The exponential function $e^{-x}$ has no compact support, but here we can calculate directly. Since $\sum_{n \ge 1} n x^n = \frac{x}{(1 - x)^2}$,
$$ \sum_{n=1}^{\infty} n e^{-n/N} = \frac{1}{4 \sinh^2 \frac{1}{2N}} = N^2 - \frac{1}{12} + \frac{1}{240 \, N^2} - \cdots . $$ {#eq:smby-exponential-cutoff}
For $N = 10$ and $N = 100$ the sum minus $N^2$ is $-0.0832917$ and $-0.0833329$. So $\sum n x^n$ tends to infinity as $x \to 1-$, in agreement with @pit:smby-abel-positive, and $-\frac{1}{12}$ is the constant term of its expansion in powers of $N$.

::: pitfall pit:smby-shift (The constant belongs to the function n, not to the list 1, 2, 3, ...)
Let $\eta$ be as in @thm:smby-smooth-cutoff. Start the numbering at 0 and write the same numbers as $\sum_{n \ge 0} (n + 1)$. The cutoff is now $\eta(\frac nN)$ at the number $n + 1$. By the Euler-Maclaurin formula
$$ \sum_{n=0}^{\infty} (n + 1) \, \eta \Big( \frac nN \Big) = N^2 \int_0^\infty x \, \eta(x) \, dx + N \int_0^\infty \eta(x) \, dx + \frac{5}{12} + O \Big( \frac1N \Big) , $$
because $\sum_{n \ge 0} \eta(\frac nN) = N \int_0^\infty \eta \, dx + \frac12 + O(\frac1N)$, and $\frac12 - \frac1{12} = \frac{5}{12}$. For $\eta = e^{-x}$ and $N = 100$ the sum is $10100.4175$. So the constant term changes when we move the series by one place. A sum of a convergent series does not do that.
:::

## Why this is not a sum

Could a cleverer method give the series $1 + 2 + 3 + \cdots$ the sum $-\frac{1}{12}$? We go back to the demands of @sec:smby-opening, and we now include the domain of the method.

A summability method $M$ is *linear* if the series that it sums form a vector space and its sum is a linear function on this space. It is *stable* if, for each series, $M$ sums $a_0 + a_1 + a_2 + \cdots$ to $s$ exactly if it sums $a_1 + a_2 + a_3 + \cdots$ to $s - a_0$. A method gives a series at most one sum, by definition.

::: proposition prop:smby-no-sum (No sum for 1 + 2 + 3 + ...) {lean="none: Mathlib has no summability methods for divergent series"}
Let $M$ be a linear and stable summability method. Then $M$ gives no sum to $1 + 1 + 1 + \cdots$ and no sum to $1 + 2 + 3 + \cdots$.
:::

::: proof
Suppose that $1 + 1 + 1 + \cdots$ has the sum $t$. Without its first term it is the same series, and by stability its sum is $t - 1$. So $t = t - 1$, which is false.

Suppose that $1 + 2 + 3 + \cdots$ has the sum $s$. By stability $2 + 3 + 4 + \cdots$ has the sum $s - 1$. The difference of the two series, term by term, is $1 + 1 + 1 + \cdots$, and by linearity it has the sum $-1$. But we saw that it has no sum.
:::

The proposition does not need that $M$ is regular. It covers Abel's method, the methods of Cesàro and Euler and every other method with these two properties. The methods $(C, k)$ are stable because $A_{n+1}^k / A_n^k \to 1$. So the equation "$1 + 2 + 3 + \cdots = -\frac{1}{12}$" is false for every such notion of a sum. What is true are two other statements: $\zeta(-1) = -\frac{1}{12}$, where $\zeta$ is a holomorphic function that is not given by $\sum n^{-s}$ at $s = -1$, and @eq:smby-smooth-cutoff.

There is a well-known calculation: let $S = 1 + 2 + 3 + \cdots$, subtract $4S = 0 + 4 + 0 + 8 + \cdots$, and find $1 - 2 + 3 - 4 + \cdots = -3S$, so $S = -\frac13 \cdot \frac14 = -\frac{1}{12}$. The step with the zeros is not allowed, as in @pit:smby-zeros. For the zeta function the step is right, because $2 \cdot 2^{-s} \zeta(s) = 2 \sum (2n)^{-s}$ holds for $\operatorname{Re} s > 1$ and continues to the whole plane. At $s = -1$ it says $(1 - 4) \, \zeta(-1) = \frac14$.

::: check chk:smby-cutoff
1. Which constant does $\sum_{n \ge 1} \eta(\frac nN)$ have, for $\eta$ as in @thm:smby-smooth-cutoff? Compare it with $\zeta(0)$.
2. Is the method of Abel stable? Prove it.
3. Where does the proof of @prop:smby-no-sum fail for $1 - 2 + 3 - 4 + \cdots$?
:::
