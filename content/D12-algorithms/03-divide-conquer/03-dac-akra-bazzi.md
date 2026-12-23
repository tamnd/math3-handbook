---
title: The Akra-Bazzi theorem
---

The median of medians of Chapter 2 (@alg:srt-select) makes one call on about $n/5$ keys and one call on at most about $7n/10$ keys. Its cost satisfies $T(n) = T(n/5) + T(7n/10) + n$, up to rounding. The two parts have different sizes, so the master theorem does not apply. The levels of the recursion tree no longer have nodes of one size, and the leaves lie at different depths. M. Akra and L. Bazzi found in 1998 one formula for all such recurrences [@akra1998].

## The recurrences

The theorem is simplest for a function of a real variable $x \ge 1$, where the sizes $b_i x$ need no rounding.

::: definition def:dac-akra-bazzi-recurrence (Akra-Bazzi recurrence)
Let $k \ge 1$, let $a_1, \dots, a_k > 0$ and $0 < b_1, \dots, b_k < 1$ be constants, and let $x_0 \ge 1/b_i$ for each $i$. Let $g$ be a function from $[1, \infty)$ to $[0, \infty)$ that has a [[riemann-integral|Riemann integral]] on each interval $[1, x]$. A function $T$ on $[1, \infty)$ satisfies an Akra-Bazzi recurrence if $T$ lies between two positive constants on $[1, x_0]$ and
$$
T(x) = \sum_{i=1}^{k} a_i T(b_i x) + g(x) \qquad \text{for } x > x_0 .
$$
:::

::: lean def:dac-akra-bazzi-recurrence
:::

The condition $x_0 \ge 1/b_i$ makes $b_i x \ge 1$ for $x > x_0$, so that the recurrence only uses values of $T$ on $[1, \infty)$. The function $g$ must not change too fast, in the following sense.

::: definition def:dac-polynomial-growth (Polynomial growth)
A function $g$ from $[1, \infty)$ to $[0, \infty)$ has polynomial growth if for each $b$ with $0 < b < 1$ there are constants $c_1, c_2 > 0$ and $x_1 \ge 1/b$ with
$$
c_1 g(x) \le g(u) \le c_2 g(x) \qquad \text{whenever } x \ge x_1 \text{ and } bx \le u \le x .
$$
:::

::: lean def:dac-polynomial-growth
:::

Each function $x^c (\log x)^d$ with $c \ge 0$ and $d \ge 0$ has polynomial growth, and so has each positive constant. The function $2^x$ does not, since $2^{x/2}/2^x = 2^{-x/2}$ tends to 0.

## The exponent

The function $\varphi(p) = \sum_i a_i b_i^p$ is continuous and strictly decreasing, since each $b_i < 1$. It tends to $\infty$ as $p \to -\infty$ and to 0 as $p \to \infty$. So there is exactly one real number $p$ with $\varphi(p) = 1$. @fig:dac-akra-bazzi shows $\varphi$ for three recurrences.

::: figure fig:dac-akra-bazzi {fig=d12-dac-akra-bazzi width=0.75}
The function $\varphi(p) = \sum_i a_i b_i^p$ for three recurrences, and the line $\varphi = 1$. Each curve falls, and it crosses the line at the exponent of its recurrence: $p \approx 0.840$ for $T(n/5) + T(7n/10)$, $p = 1$ for $T(n/3) + T(2n/3)$, and $p = \log_2 3$ for $3T(n/2)$.
:::

For one part, $a b^p = 1$ gives $p = \log_{1/b} a$, the exponent of the leaves in the master theorem. In general $x^p$ is a weighted count of the leaves of the recursion tree, and the integral below adds the work $g$ of all levels.

::: theorem thm:dac-akra-bazzi (The Akra-Bazzi theorem) {lean="none: Mathlib has the Akra-Bazzi theorem only for recurrences on the natural numbers, with a sum in place of the integral"}
Let $T$ satisfy an Akra-Bazzi recurrence (@def:dac-akra-bazzi-recurrence) whose function $g$ has polynomial growth (@def:dac-polynomial-growth), and let $p$ be the real number with $\sum_i a_i b_i^p = 1$. Then
$$
T(x) = \Theta\Bigl( x^p \Bigl( 1 + \int_1^x \frac{g(u)}{u^{p+1}} \, du \Bigr) \Bigr) .
$$
:::

This statement is the **Akra-Bazzi theorem** [@akra1998]. The form here, with polynomial growth, is the one of [@cormen2022, Section 4.7].

::: proof
Write $I(x) = \int_1^x g(u) u^{-p-1} \, du$ and $F(x) = x^p (1 + I(x))$. The first step bounds the defect of $F$ in the recurrence. Let $x > x_0$. Then $b_i x \ge 1$ and $I(b_i x) = I(x) - J_i(x)$, where $J_i(x) = \int_{b_i x}^x g(u) u^{-p-1} \, du$. With $\sum_i a_i b_i^p = 1$,
$$
\sum_{i=1}^{k} a_i F(b_i x) = x^p \sum_{i=1}^{k} a_i b_i^p \bigl( 1 + I(x) - J_i(x) \bigr) = F(x) - E(x) ,
$$
where $E(x) = x^p \sum_i a_i b_i^p J_i(x)$. Let $b = \min_i b_i$, and take $c_1, c_2$ and $x_1$ for this $b$ in @def:dac-polynomial-growth. We may assume $x_0 \ge x_1$. A larger $x_0$ keeps the hypotheses, since $g$ is bounded on bounded intervals, and so the recurrence keeps $T$ between two positive constants on $[1, x_1]$. For $u$ in $[b_i x, x]$ we have $c_1 g(x) \le g(u) \le c_2 g(x)$, and $u^{-p-1}$ lies between $x^{-p-1}$ and $(b_i x)^{-p-1}$. The interval has the length $(1 - b_i)x$. So $J_i(x)$ lies between two positive constants times $g(x)/x^p$, and there are constants $0 < d_1 \le d_2$ with
$$
d_1 g(x) \le E(x) \le d_2 g(x) \qquad \text{for } x > x_0 .
$$

Now cut $[1, \infty)$ into the intervals $[1, x_0]$, $(x_0, x_0/\beta]$, $(x_0/\beta, x_0/\beta^2]$ and so on, where $\beta = \max_i b_i$. For $x$ in one of these intervals after the first, each $b_i x \le \beta x$ lies in an earlier interval. So we can prove $c F(x) \le T(x) \le C F(x)$ for all $x \ge 1$ by induction over the intervals. On $[1, x_0]$, $T$ lies between two positive constants, and so does $F$, since $1 \le 1 + I(x) \le 1 + I(x_0)$. So the bounds hold on $[1, x_0]$ for a small enough $c > 0$ and a large enough $C$. We also take $c \le 1/d_2$ and $C \ge 1/d_1$. For $x > x_0$ the induction gives
$$
T(x) \le C \sum_{i=1}^{k} a_i F(b_i x) + g(x) = C F(x) - C E(x) + g(x) \le C F(x) - (C d_1 - 1) g(x) \le C F(x) ,
$$
and in the same way $T(x) \ge c F(x) + (1 - c d_2) g(x) \ge c F(x)$.
:::

## Floors, ceilings and small changes

An algorithm calls itself on integer sizes, such as $\lfloor n/5 \rfloor$ and $\lceil 7n/10 \rceil + 6$. The theorem still holds for a function $T$ on the integers with
$$
T(n) = \sum_{i=1}^{k} a_i T(b_i n + h_i(n)) + g(n) ,
$$
where $b_i n + h_i(n)$ is an integer less than $n$ and the change $h_i(n)$ is small. Floors and ceilings, with $|h_i(n)| \le 1$, are allowed [@cormen2022, Section 4.7]. The library of Lean proves the theorem with changes $h_i(n)$ that grow more slowly than $n/(\log n)^2$, which covers changes by a constant. It uses a sum in place of the integral, as the Lean section at the end of the chapter shows. The proof follows the one above, with more care for the changes. In practice, we solve the recurrence without rounding and use the result for the rounded one.

::: check chk:dac-akra-bazzi
1. Find $p$ for $T(x) = 4T(x/2) + x$, and for $T(x) = T(x/2) + T(x/2) + 1$.
2. Does $g(x) = x^2 \log x$ have polynomial growth? Does $g(x) = x^{\log x}$?
3. Is $p$ larger or smaller than 1 for $T(x) = T(x/2) + T(x/3) + T(x/6) + x$?
:::
