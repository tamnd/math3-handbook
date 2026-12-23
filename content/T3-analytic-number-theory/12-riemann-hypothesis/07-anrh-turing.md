---
title: Checking zeros up to a height
---

A sign change of $Z(t)$ proves that there is a zero on the critical line. So a program can prove that there are *at least* 649 zeros on the line up to the height 1 000. How do we prove that there are no others? By @thm:anxf-riemann-von-mangoldt we must know the integer
$$ N(T) = 1 + \frac{\vartheta(T)}{\pi} + S(T) . $$
In Section 7.9 we followed the argument of $\zeta$ along a path. Turing found a method that needs only signs of $Z(t)$ [@turing1953]. It uses that the mean of $S(t)$ is small.

## Gram points

The function $\vartheta$ is increasing for $t \ge 7$. For $n \ge -1$ the [[gram-point|**Gram point**]] $g_n$ is the number $t \ge 7$ with $\vartheta(t) = \pi n$. Since $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$, we have
$$ \zeta(\tfrac12 + i g_n) = (-1)^n Z(g_n) . $$
Gram observed in 1903 that this number is usually positive [@gram1903]. If it is positive at $g_n$ and $g_{n+1}$, there is a zero between them. This is called *Gram's law*, but it is not a law: it first fails at $n = 126$.

| $n$ | 0 | 1 | 2 | 125 | 126 | 127 | 128 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $g_n$ | 17.8456 | 23.1703 | 27.6702 | 280.8024 | 282.4547 | 284.1045 | 285.7517 |
| $Z(g_n)$ | 2.3402 | $-1.4574$ | 2.8451 | $-7.0032$ | $-0.0276$ | $-1.4283$ | 1.9804 |

At $g_{126}$ the sign should be positive. @fig:anrh-gram shows what happens: the zero has moved a little beyond the Gram point. Among the Gram points $g_0, \dots, g_{647}$ below 1 000 there are 22 failures.

::: figure fig:anrh-gram {fig=t3-anrh-gram width=0.95}
The function $Z(t)$ with its zeros (circles) and the Gram points $g_{124}$ to $g_{129}$ (vertical dashed lines). Between $g_{125}$ and $g_{126}$ there is no zero, and between $g_{126}$ and $g_{127}$ there are two.
:::

## The integral of S(t)

::: theorem thm:anrh-turing (Bound for the integral of the argument)
For $14 \le T_1 < T_2$
$$ \Big| \int_{T_1}^{T_2} S(t) \, dt \Big| \le 2 + \tfrac15 \log T_2 . $$ {#eq:anrh-turing}
:::

::: proof
*Step 1: Littlewood's lemma.* For $T \ge 14$ let $J(T) = \int_{1/2}^\infty \log|\zeta(\sigma + iT)| \, d\sigma$. In @eq:anrh-littlewood-real take $f = \zeta$, $a = \frac12$, and let $b \to \infty$. Then
$$ \pi \int_{T_1}^{T_2} S(t) \, dt = J(T_2) - J(T_1) , $$ {#eq:anrh-turing-j}
first if no zero has the height $T_1$ or $T_2$, and then in general, because both sides are continuous. So it is enough to show for all $T \ge 14$ that are not heights of zeros
$$ - \tfrac12 \log T - 3.37 \le J(T) \le \tfrac18 \log T + 2.70 . $$ {#eq:anrh-turing-bounds}
Since $\frac{3.37 + 2.70}{\pi} < 2$ and $\frac58 \cdot \frac1\pi < \frac15$, this proves the theorem.

*Step 2: the upper bound.* On $\sigma \ge 1$ the integral is at most $\int_1^\infty \log \zeta(\sigma) \, d\sigma < 1.798$. For $\sigma = 1 - u$ with $0 < u \le \frac12$ use @thm:anzf-zeta-em with $K = 0$ and the integer $N$ with $T \le N < T + 1$. The sum is at most $\frac{N^u}{u}$. The other three terms are at most $0.072 N^u$, $0.036 N^u$ and $0.057 N^u$. So $|\zeta(s)| \le 1.085 \, \frac{N^u}{u}$, and
$$ \int_{1/2}^1 \log|\zeta(\sigma + iT)| \, d\sigma \le \tfrac18 \log(T + 1) + \tfrac12 \log 1.085 + \tfrac12 (1 + \log 2) < \tfrac18 \log T + 0.897 . $$

*Step 3: a shift by 1.* Put $s = \sigma + iT$. We have
$$ -J(T) = \int_{1/2}^{3/2} \log \Big| \frac{\zeta(s + 1)}{\zeta(s)} \Big| \, d\sigma - \int_{3/2}^{5/2} \log|\zeta(s)| \, d\sigma - \int_{3/2}^\infty \log|\zeta(s)| \, d\sigma . $$
The Euler product gives $-\log|\zeta(s)| \le \log \frac{\zeta(\sigma)}{\zeta(2\sigma)}$ for $\sigma > 1$. So the last two terms are together less than $1.218$. In the first one insert the function $\xi$ of @eq:anzf-xi:
$$ \log \Big| \frac{\zeta(s + 1)}{\zeta(s)} \Big| = \log \Big| \frac{\xi(s + 1)}{\xi(s)} \Big| - \log \Big| \frac{s + 1}{s - 1} \Big| + \tfrac12 \log \pi - \log \Big| \frac{\Gamma(\frac{s + 1}{2})}{\Gamma(\frac s2)} \Big| . $$
The second term is negative. By @thm:anzf-product and @eq:anzf-b-sum the first one is $\sum_\rho \log \big| \frac{s + 1 - \rho}{s - \rho} \big|$.

*Step 4: one zero.* We claim that for each $\rho$
$$ \int_{1/2}^{3/2} \log \Big| \frac{s + 1 - \rho}{s - \rho} \Big| \, d\sigma \le 2 \operatorname{Re} \frac{1}{\frac32 + iT - \rho} . $$ {#eq:anrh-turing-zero}
Let $a = \beta_\rho - \frac12$, $c = 1 - a$, $q = (T - \gamma_\rho)^2$ and $f(v) = \frac{v}{v^2 + q}$. The logarithm is $\int_0^1 f(\sigma + w - \beta_\rho) \, dw$. So the left side is $\int_{-a}^{2 - a} k(v + a) f(v) \, dv$ with $k(w) = \min(w, 2 - w)$, and the right side is $2 f(c)$. For $v > 0$ we have $f(v) \le f(c) \max(\frac vc, \frac cv)$.

The part $v \ge c$ contributes at most $f(c) \int_0^1 (1 - y)(1 + \frac yc) \, dy = f(c) \big( \frac12 + \frac{1}{6c} \big)$. If $a \ge 0$, the function $f$ is odd, so the part $|v| \le a$ is $\int_0^a 2v f(v) \, dv \le 2ac \, f(c)$. The part from $a$ to $c$ is at most $f(c) \int_a^c (v + a) \frac cv \, dv$. These two bounds have the sum $f(c) \big( c + ac \log \frac ca \big)$. Since $c = 1 - a \le 1$, this is at most $f(c) (1 - a - a \log a) \le f(c)(1 + e^{-2})$. With $c \ge \frac12$ the total is below $1.97 f(c)$. If $a = -b < 0$, then the part up to $c = 1 + b$ is at most $f(c) \int_b^c (v - b) \frac cv \, dv = f(c) \big( c - bc \log \frac cb \big) \le f(c)$, because $\log \frac cb \ge \log 3 > 1$. The total is at most $\frac53 f(c)$.

*Step 5: the sum over the zeros.* The real part of @eq:anzf-log-derivative at $s_1 = \frac32 + iT$, with @eq:anzf-b-sum, is
$$ \sum_\rho \operatorname{Re} \frac{1}{s_1 - \rho} = \operatorname{Re} \frac{\zeta'}{\zeta}(s_1) + \operatorname{Re} \frac{1}{s_1 - 1} - \tfrac12 \log \pi + \tfrac12 \operatorname{Re} \frac{\Gamma'}{\Gamma} \Big( \frac74 + \frac{iT}{2} \Big) . $$
Here $\operatorname{Re} \frac{\zeta'}{\zeta}(s_1) \le -\frac{\zeta'}{\zeta}(\frac32) < 1.506$. The derivative of @eq:anzf-stirling shows that $\frac{\Gamma'}{\Gamma}(z)$ differs from $\log z - \frac{1}{2z}$ by at most $\frac14 \int_0^\infty \frac{dx}{|x + z|^3} \le \frac{1}{4|z|^2}$ if $\operatorname{Re} z > 0$. For $z = x + \frac{iT}{2}$ with $x > 0$ this gives
$$ \log \frac T2 - \frac{2x + 1}{T^2} \le \operatorname{Re} \frac{\Gamma'}{\Gamma}(z) \le \log \frac T2 + \frac{2x^2 + 1}{T^2} . $$ {#eq:anrh-turing-digamma}
The upper bound with $x = \frac74$ bounds the sum. The lower bound with $x \le \frac54$, integrated over a segment of length $\frac12$, shows that the last term in Step 3 is at most $-\frac12 \log \frac T2 + \frac{2}{T^2}$. Together
$$ -J(T) \le 2 \cdot 1.506 + 1.218 + \tfrac12 \log \frac{T}{2\pi} + \frac{11}{T^2} < \tfrac12 \log T + 3.37 . $$
:::

The lower bound in @eq:anrh-turing-digamma with $x = \frac14$ also shows that $\vartheta'(t) > 0$ for $t \ge 7$. Turing's own constants for $168\pi < T_1 < T_2$ were $2.07$ and $0.128$. Lehman corrected the proof and got $1.7$ and $0.114$ [@lehman1970], and Trudgian has $2.067$ and $0.059$ [@trudgian2011].

## Turing's method

::: corollary cor:anrh-turing-method (Upper bound for the number of zeros)
Let $14 \le x_0 < x_1 < \dots < x_m$, and let $Z$ have opposite signs at each two neighbors $x_{j-1}, x_j$. Then
$$ N(x_0) \le \frac{1}{x_m - x_0} \Big( 2 + \tfrac15 \log x_m + \int_{x_0}^{x_m} \Big( 1 + \frac{\vartheta(t)}{\pi} \Big) \, dt - \sum_{j=1}^m (x_m - x_j) \Big) . $$ {#eq:anrh-turing-method}
:::

::: proof
Each interval $(x_{j-1}, x_j)$ contains a zero. So $N(t) \ge N(x_0) + \#\{ j \ge 1 : x_j \le t \}$ on $[x_0, x_m]$, and $\int_{x_0}^{x_m} N(t) \, dt \ge (x_m - x_0) N(x_0) + \sum_j (x_m - x_j)$. On the other hand $N(t) = 1 + \frac{\vartheta(t)}{\pi} + S(t)$. Now use @thm:anrh-turing.
:::

If zeros up to $x_0$ were missed, then $S(t)$ would be larger by a whole number on a long interval, and its integral would be too large. In this way a few zeros above $x_0$ prove a statement about all zeros below it.

::: algorithm alg:anrh-turing (Proof that a list of zeros is complete)
**Input:** a height $T \ge 14$, and $K$ disjoint intervals in $(0, T)$ with proved sign changes of $Z$.

1. Choose $x_0 = T < x_1 < \dots < x_m$ such that error bounds prove alternating signs of $Z(x_j)$.
2. Compute the right side $U$ of @eq:anrh-turing-method.
3. If $U < K + 1$, return "complete". If not, add more points $x_j$ above $x_m$ and go to step 2.

**Output:** "complete" proves that $N(T) = K$, that all zeros with $0 < \gamma_\rho \le T$ lie on the critical line, and that they are simple.
:::

The output is correct because $K \le N(T) \le U < K + 1$. The largest computation of this kind is by Platt and Trudgian, who used interval arithmetic [@platttrudgian2021]. Their result of 2021 is: *the lowest $12\,363\,153\,437\,138$ zeros, up to the height $3\,000\,175\,332\,800$, have the real part $\frac12$.*

::: check chk:anrh-turing
1. Find $N(g_n)$ if $S(g_n) = 0$.
2. A program finds 648 sign changes up to 1 000, and @eq:anrh-turing-method gives $U = 649.65$. What do we know?
3. Why does a longer interval $[x_0, x_m]$ give a better bound?
:::
