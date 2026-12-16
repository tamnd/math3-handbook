---
title: Using the theorem
---

To use @thm:dac-akra-bazzi, find the exponent $p$, compute the integral, and multiply by $x^p$. The exponent is often found by a guess, such as $p = 1$, and the sign of $\varphi(p) - 1$ tells on which side of the guess the true $p$ lies. For $g(x) = x^c$ the integral splits into three cases, and these are the three cases of the master theorem.

::: example ex:dac-median-recurrence
The median of medians: $T(x) = T(x/5) + T(7x/10) + x$. At $p = 1$, $\varphi(1) = \frac15 + \frac{7}{10} = \frac{9}{10} < 1$, and $\varphi$ decreases, so $p < 1$. A numerical solution gives $p \approx 0.840$. Then
$$
\int_1^x \frac{u}{u^{p+1}} \, du = \int_1^x u^{-p} \, du = \frac{x^{1-p} - 1}{1 - p} ,
$$
and $x^p (1 + (x^{1-p} - 1)/(1 - p)) = \Theta(x)$. So $T(x) = \Theta(x)$. The proof of @thm:srt-linear-select in Chapter 2 needed a guess $T(n) \le Cn$ and an induction. The theorem gives the order with no guess, and the exact value of $p$ does not matter, only the fact $p < 1$.
:::

::: example ex:dac-third-recurrence
$T(x) = T(x/3) + T(2x/3) + x$. Here $\varphi(1) = \frac13 + \frac23 = 1$, so $p = 1$, and
$$
\int_1^x \frac{u}{u^2} \, du = \ln x .
$$
So $T(x) = \Theta(x(1 + \ln x)) = \Theta(x \log x)$. In the recursion tree the leaves lie at depths between $\log_3 x$ and $\log_{3/2} x$. The levels down to depth $\log_3 x$ are full and have the work $x$ each, and no level has more. So the tree gives the same order here, but for most recurrences with unequal parts the levels are not this simple.
:::

::: example ex:dac-master-case
One part, $T(x) = aT(x/b) + x^c$ with $a \ge 1$, $b > 1$ and $c \ge 0$. Here $a b^{-p} = 1$, so $p = \log_b a$. The integral is $\int_1^x u^{c-p-1} \, du$. If $c < p$, it is at most $1/(p - c)$, and $T(x) = \Theta(x^p)$. If $c = p$, it is $\ln x$, and $T(x) = \Theta(x^p \log x)$. If $c > p$, it is $(x^{c-p} - 1)/(c - p)$, and $T(x) = \Theta(x^c)$. These are the three cases of @thm:master-theorem, now for all real $x$ and all real $c \ge 0$.
:::

For other $g$ the integral gives results that the master theorem cannot give. For $T(x) = 2T(x/2) + x/(1 + \ln x)$ we have $p = 1$, and $\int_1^x du/(u(1 + \ln u)) = \ln(1 + \ln x)$, so $T(x) = \Theta(x \log \log x)$.

::: pitfall pit:dac-akra-limits (Where the theorem does not apply)
The theorem needs a fixed number $k$ of parts, constant fractions $b_i < 1$, coefficients $a_i > 0$ and a function $g$ of polynomial growth. It says nothing on these recurrences:

1. $T(n) = T(n - 1) + n$, the worst case of quicksort: the part $n - 1$ is not a constant fraction of $n$, and $T(n) = \Theta(n^2)$ by a sum.
2. $T(n) = \sqrt{n} \, T(\sqrt{n}) + n$: the number of parts grows with $n$. Put $S(n) = T(n)/n$; then $S(n) = S(\sqrt{n}) + 1$, and $T(n) = \Theta(n \log \log n)$.
3. $T(n) = 2T(n/2) + 2^n$: $g$ grows too fast. Here $T(n) = \Theta(2^n)$, since the root dominates.
4. $T(n) = 2T(n/2) - n$: $g$ is negative, and $T$ can be negative too.
:::

::: check chk:dac-akra-examples
1. Solve $T(x) = 2T(x/4) + \sqrt{x}$.
2. Solve $T(x) = T(x/2) + T(x/4) + T(x/8) + x$.
3. Solve $T(x) = 3T(x/3) + x \ln x$.
:::
