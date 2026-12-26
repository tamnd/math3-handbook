---
title: Karamata's method
---

## From a power series to sums

Hardy and Littlewood proved in 1914 that the condition $n a_n \ge -C$ is enough to go back from the Abel means to convergence. Their proof used derivatives of $f$ of high order. In 1930 Jovan Karamata found a proof in two pages [@karamata1930]. Its idea is to look at one sum with terms $d_n \ge 0$ and to change the weights $x^n$ into other weights.

::: theorem thm:taub-karamata (Karamata's theorem for power series) {lean="none: Mathlib has no Tauberian theorem for power series with nonnegative terms"}
Let $d_n \ge 0$ for all $n \ge 0$, let $D(x) = \sum_{n \ge 0} d_n x^n$ converge for $0 \le x < 1$, and let $(1 - x) D(x) \to A$ as $x \to 1-$. Then
$$ \frac1N \sum_{n=0}^{N} d_n \to A \qquad (N \to \infty) . $$
:::

The hypothesis is about the weights $x^n$, and the conclusion is about weights that are 1 for $n \le N$ and 0 for $n > N$. Let $x = e^{-1/N}$. Then $n \le N$ if and only if $x^n \ge \frac1e$. So the sharp cut is a function of $x^n$: we have
$$ \sum_{n=0}^{N} d_n = \sum_{n=0}^{\infty} d_n x^n g(x^n) , \qquad g(t) = \begin{cases} 1/t & \text{for } \frac1e \le t \le 1 , \\ 0 & \text{for } 0 \le t < \frac1e . \end{cases} $$ {#eq:taub-cut}
If $g$ were a polynomial, the theorem would follow at once from the hypothesis. The function $g$ has a jump, so no sequence of polynomials tends to it uniformly. But we need only one-sided bounds, and an integral that is close. @fig:taub-karamata shows two such polynomials.

::: figure fig:taub-karamata {fig=n23-taub-karamata width=0.85}
The function $g$ (thick) jumps from 0 to $e$ at $t = \frac1e$. The polynomials $p \le g \le P$ have the degree 10. Their integrals over $[0, 1]$ are $0.710$ and $1.340$, and the integral of $g$ is 1.
:::

::: proof
The proof has two steps. First we find polynomials below and above $g$ whose integrals are close. Then we use the hypothesis for each power $t^m$, and the condition $d_n \ge 0$ carries the inequalities over to the sums.

*Step 1. For each $\varepsilon > 0$ there are polynomials $p$ and $P$ with $p \le g \le P$ on $[0, 1]$ and $\int_0^1 (P - p) \, dt \le \varepsilon$.* Let $0 < \eta \le \frac14$. The function $G_+$ is equal to $g$ outside the interval $[\frac1e - \eta, \frac1e]$, and on this interval it goes linearly from 0 to $e$. The function $G_-$ is equal to $g$ outside $[\frac1e, \frac1e + \eta]$, and on this interval it goes linearly from 0 to $g(\frac1e + \eta)$. Both are continuous, and $G_- \le g \le G_+$, because $g$ is decreasing on $[\frac1e, 1]$. The areas are
$$ \int_0^1 (G_+ - g) \, dt = \frac{e \eta}{2} , \qquad \int_0^1 (g - G_-) \, dt \le e \eta . $$
By @thm:weierstrass-approximation there are polynomials $P$ and $p$ with $|P - (G_+ + \eta)| \le \eta$ and $|p - (G_- - \eta)| \le \eta$ on $[0, 1]$. Then $p \le G_- \le g \le G_+ \le P$. Moreover $P - G_+ \le 2\eta$ and $G_- - p \le 2\eta$. The integral of $P - p$ is at most $\frac{e\eta}{2} + e\eta + 4\eta \le 9 \eta$, and we take $\eta \le \frac\varepsilon9$.

*Step 2.* For $m \ge 0$ the substitution $y = x^{m+1}$ gives
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n (x^n)^m = \frac{1 - x}{1 - x^{m+1}} \cdot (1 - y) D(y) \to \frac{A}{m + 1} = A \int_0^1 t^m \, dt \qquad (x \to 1-) . $$
So $(1 - x) \sum d_n x^n q(x^n) \to A \int_0^1 q(t) \, dt$ for each polynomial $q$. Now let $p$ and $P$ be as in step 1, and let $x = e^{-1/N}$. Since $d_n x^n \ge 0$, @eq:taub-cut gives
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n p(x^n) \le \big( 1 - e^{-1/N} \big) \sum_{n=0}^{N} d_n \le (1 - x) \sum_{n=0}^{\infty} d_n x^n P(x^n) . $$
As $N \to \infty$ the left side tends to $A \int_0^1 p \, dt$ and the right side to $A \int_0^1 P \, dt$. Both limits lie within $A \varepsilon$ of $A \int_0^1 g \, dt = A$. Since $\varepsilon$ is arbitrary, the middle tends to $A$. Finally $N (1 - e^{-1/N}) \to 1$.
:::

The hypothesis $d_n \ge 0$ is used once, and it cannot be left out. For $d_n = (-1)^n n$ we have $(1 - x) D(x) = -\frac{(1 - x) x}{(1 + x)^2} \to 0$, but the sums up to $N$ divided by $N$ are close to $\frac12$ and $-\frac12$ in turn.

::: example ex:taub-one-sided (Polynomials on both sides of a jump)
For small degrees we can find polynomials by hand. Let
$$ p(t) = \frac{t (e t - 1)}{e - 1} , \qquad P(t) = t \big( 1 + e + e^2 - e (e + 1) t \big) . $$
On $[0, \frac1e]$ we have $p \le 0 = g$. On $[\frac1e, 1]$ the function $t \, p(t)$ increases to $1$, so $p(t) \le \frac1t$. On $[0, \frac1e]$ we have $P \ge 0$. On $[\frac1e, 1]$ the function $t P(t)$ first rises and then falls, and it is 1 at both ends, so $P(t) \ge \frac1t$. The integrals are
$$ \int_0^1 p \, dt = \frac{1}{e - 1} \Big( \frac e3 - \frac12 \Big) = 0.2363 , \qquad \int_0^1 P \, dt = \frac{1 + e + e^2}{2} - \frac{e (e + 1)}{3} = 2.1846 . $$
So under the hypotheses of @thm:taub-karamata the numbers $\frac1N \sum_{n \le N} d_n$ lie between $0.236 A$ and $2.185 A$ in the limit. This already shows the right order of growth. Higher degrees improve the factors. The table has the best integrals for each degree, from a numerical optimization.

| Degree | largest $\int p$ | smallest $\int P$ |
| --- | --- | --- |
| $2$ | $0.236$ | $2.185$ |
| $4$ | $0.435$ | $1.801$ |
| $6$ | $0.584$ | $1.538$ |
| $8$ | $0.656$ | $1.422$ |
| $10$ | $0.710$ | $1.340$ |
| $12$ | $0.741$ | $1.298$ |

The integrals tend to 1, but slowly. The method proves the limit, and it says little about the rate.
:::

## The theorem of Hardy and Littlewood

::: theorem thm:taub-hardy-littlewood (Hardy-Littlewood Tauberian theorem) {lean="none: Mathlib has Abel's theorem on power series and no converse of it"}
Let $a_0, a_1, \dots$ be real numbers such that $f(x) = \sum_{n \ge 0} a_n x^n$ converges for $0 \le x < 1$ and $f(x) \to s$ as $x \to 1-$. Let $C$ be a constant with $n a_n \ge -C$ for all $n \ge 1$. Then $\sum_{n \ge 0} a_n$ converges and its sum is $s$.
:::

::: proof
We may take $C \ge 0$. By @thm:taub-tauber-second it is enough to show that the means of the numbers $n a_n$ tend to 0. The numbers $d_n = n a_n + C$ are not negative, so @thm:taub-karamata gives their means, if we know the limit of $(1 - x) \sum d_n x^n$. For this we need $(1 - x) f'(x)$, and we find its limit first.

*Step 1. We have $(1 - x) f'(x) \to 0$ as $x \to 1-$.* For $0 \le x < 1$,
$$ f''(x) = \sum_{n=2}^{\infty} (n - 1) \, n a_n \, x^{n-2} \ge -C \sum_{n=2}^{\infty} (n - 1) x^{n-2} = - \frac{C}{(1 - x)^2} . $$ {#eq:taub-second-derivative}
Let $0 < \eta < 1$. We apply Taylor's formula (@thm:taylor-lagrange) at $x$ with the steps $\eta (1 - x)$ and $-\eta (1 - x)$.

For $x' = x + \eta (1 - x)$ there is $\xi$ between $x$ and $x'$ with
$$ f(x') = f(x) + \eta (1 - x) f'(x) + \tfrac12 \eta^2 (1 - x)^2 f''(\xi) . $$
Since $1 - \xi \ge (1 - \eta) (1 - x)$, @eq:taub-second-derivative gives $(1 - x)^2 f''(\xi) \ge - \frac{C}{(1 - \eta)^2}$. So
$$ (1 - x) f'(x) \le \frac{f(x') - f(x)}{\eta} + \frac{C \eta}{2 (1 - \eta)^2} . $$
For $x'' = x - \eta (1 - x)$, which is positive for $x$ close to 1, there is $\xi$ between $x''$ and $x$ with
$$ f(x'') = f(x) - \eta (1 - x) f'(x) + \tfrac12 \eta^2 (1 - x)^2 f''(\xi) . $$
Now $1 - \xi \ge 1 - x$, so $(1 - x)^2 f''(\xi) \ge -C$ and
$$ (1 - x) f'(x) \ge \frac{f(x) - f(x'')}{\eta} - \frac{C \eta}{2} . $$
As $x \to 1-$ with fixed $\eta$, also $x', x'' \to 1-$, and the two quotients tend to 0. So the upper limit of $(1 - x) f'(x)$ is at most $\frac{C \eta}{2 (1 - \eta)^2}$, and the lower limit is at least $-\frac{C\eta}{2}$. Since $\eta$ is arbitrary, the limit is 0.

*Step 2. The means of $n a_n$ tend to 0.* Let $d_n = n a_n + C$ for $n \ge 0$, so $d_0 = C$. Then $d_n \ge 0$, and
$$ (1 - x) \sum_{n=0}^{\infty} d_n x^n = (1 - x) x f'(x) + C \to C \qquad (x \to 1-) . $$
@thm:taub-karamata gives $\frac1n \sum_{k=0}^{n} d_k \to C$. Therefore
$$ \frac1n \sum_{k=1}^{n} k a_k = \frac1n \sum_{k=0}^{n} d_k - C \, \frac{n + 1}{n} \to 0 . $$

*Step 3.* By @thm:taub-tauber-second the series $\sum a_n$ converges to $s$.
:::

This is the **Hardy-Littlewood Tauberian theorem**. It has no hypothesis on how fast $f(x)$ tends to $s$, and it gives no rate for $s_n \to s$. The condition is one-sided. For $C = 0$, when all $a_n$ with $n \ge 1$ are not negative, the theorem is easy: the partial sums increase, and $\sum_{n \le N} a_n x^n \le f(x)$ shows that they are bounded. The strength of the theorem is that terms of both signs are allowed, if the negative ones are not larger than $\frac Cn$ in size.

Three years earlier Littlewood had proved the theorem with a condition from both sides, and for complex terms.

::: corollary cor:taub-littlewood (Littlewood's theorem) {lean="none: Mathlib has Abel's theorem on power series and no converse of it"}
Let $a_0, a_1, \dots$ be complex numbers such that $f(x) = \sum_{n \ge 0} a_n x^n$ converges for $0 \le x < 1$ and $f(x) \to s$ as $x \to 1-$. Let $C$ be a constant with $n |a_n| \le C$ for all $n \ge 1$. Then $\sum_{n \ge 0} a_n$ converges and its sum is $s$.
:::

::: proof
For real $x$ the real part of $f(x)$ is $\sum (\operatorname{Re} a_n) x^n$, and it tends to $\operatorname{Re} s$. Since $n \operatorname{Re} a_n \ge -C$, @thm:taub-hardy-littlewood gives $\sum \operatorname{Re} a_n = \operatorname{Re} s$. The imaginary parts have the same proof.
:::

Is there a weaker bound than $\frac Cn$ that still works? Littlewood showed that there is none: if $\varphi(n) \to \infty$, no matter how slowly, then the condition $n |a_n| \le \varphi(n)$ is not enough. @exr:taub-littlewood-best leads to the proof.

::: check chk:taub-karamata
1. Let $d_n = 1 + (-1)^n$. Find the limit $A$ in @thm:taub-karamata, and check the conclusion.
2. Which sign must $p(0)$ have for a polynomial $p \le g$ on $[0, 1]$, and which value can $P(1)$ not go below?
3. Does @thm:taub-hardy-littlewood apply to the series with $a_n = \frac{(-1)^n}{\sqrt n}$ for $n \ge 1$? Does the series converge?
:::
