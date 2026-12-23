---
title: Dirichlet polynomials
---

The numbers $n^{-it} = e({-\frac{t \log n}{2\pi}})$ are waves in the variable $t$, with the frequencies $\log n$. These frequencies are not evenly spaced. The gap after $\log n$ is about $\frac1n$. This is the reason for the weights in part 2 of @thm:anls-hilbert.

## The mean value

A **Dirichlet polynomial** is a finite sum $D(s) = \sum_{n \le N} a_n n^{-s}$ with complex coefficients. We look at it on the line $s = it$. Another line $s = \sigma + it$ changes $a_n$ to $a_n n^{-\sigma}$.

::: theorem thm:anls-mean-value (Mean value of a Dirichlet polynomial)
For all complex $a_1, \dots, a_N$, all real $T_0$ and all $T > 0$ we have
$$ \Big| \int_{T_0}^{T_0 + T} \Big| \sum_{n \le N} a_n n^{-it} \Big|^2 dt - T \sum_{n \le N} |a_n|^2 \Big| \le 4\pi \sum_{n \le N} (n + 1) |a_n|^2 . $$ {#eq:anls-mean-value}
So the integral is $\sum_{n \le N} |a_n|^2 (T + O(n))$ with an absolute constant.
:::

::: proof
Multiply out. The terms with $m = n$ give $T \sum |a_n|^2$. For $m \ne n$ the integral of $a_m \overline{a_n} \, e^{-it(\log m - \log n)}$ is
$$ i \, \frac{a_m \overline{a_n} \, e^{-iT_1(\log m - \log n)} - a_m \overline{a_n} \, e^{-iT_0(\log m - \log n)}}{\log m - \log n} , \qquad T_1 = T_0 + T . $$
So the sum of these terms is a difference of two forms as in @thm:anls-hilbert, with $\lambda_n = \log n$ and the coefficients $a_n n^{-iT_1}$ and $a_n n^{-iT_0}$. For $m > n$ we have $\log m - \log n \ge \log(1 + \frac1n) \ge \frac1{n + 1}$. So we may take $\delta_n = \frac1{n + 1}$. Each form is at most $2\pi \sum (n + 1)|a_n|^2$ by part 2.
:::

Compare this with a trivial argument. Without cancellation the terms with $m \ne n$ are bounded by a constant times $N \log N \sum |a_n|^2$. The theorem has $n$ in place of $N \log N$, and it has it inside the sum. For $a_n = n^{-1/2}$ this matters: $\sum_{n \le N} n |a_n|^2 = N$, but $N \sum |a_n|^2$ is about $N \log N$.

## The mean square of ζ on the critical line

Chapter 2 finds the mean of $|\zeta(\sigma + it)|^2$ for $\sigma > \frac12$. On the line $\sigma = \frac12$ the sum $\sum \frac1n$ diverges, and the mean grows.

::: theorem thm:anls-zeta-mean-square (Mean square on the critical line)
For $T \ge 2$ we have $\int_0^T |\zeta(\frac12 + it)|^2 \, dt = T \log T + O(T)$ with an absolute constant.
:::

::: proof
Let $T \ge 1$ and $T \le t \le 2T$. By @lem:anzf-approximation with $x = T$,
$$ \zeta(\tfrac12 + it) = D(t) + E(t) , \quad D(t) = \sum_{n \le T} n^{-1/2 - it} , \quad E(t) = \frac{T^{1/2 - it}}{-\frac12 + it} + O(T^{-1/2}) . $$
Since $|{-\frac12} + it| \ge T$, we have $E(t) = O(T^{-1/2})$ on the whole interval. By @thm:anls-mean-value and @prop:ands-basic-sums,
$$ \int_T^{2T} |D(t)|^2 \, dt = \sum_{n \le T} \frac1n (T + O(n)) = T \log T + O(T) . $$
Also $\int_T^{2T} |E|^2 = O(1)$. By the inequality of Cauchy and Schwarz the mixed terms are $O((T \log 2T)^{1/2}) = O(T)$. So
$$ \int_T^{2T} |\zeta(\tfrac12 + it)|^2 \, dt = T \log T + O(T) \quad\text{for } T \ge 1 . $$ {#eq:anls-dyadic}
Now let $T \ge 2$, and let $J$ be the integer with $1 \le 2^{-J} T < 2$. We use @eq:anls-dyadic for $2^{-1}T, 2^{-2}T, \dots, 2^{-J}T$. The integral over $[2^{-J}T, T]$ is
$$ \sum_{j = 1}^J \big(2^{-j} T (\log T - j \log 2) + O(2^{-j} T)\big) = T \log T + O(T) , $$
because $\sum_{j \le J} 2^{-j} = 1 - 2^{-J}$ with $2^{-J} T < 2$, and $\sum j 2^{-j}$ converges. The integral over the rest of $[0, T]$ is bounded.
:::

So the mean of $|\zeta(\frac12 + it)|^2$ on $[0, T]$ is asymptotic to $\log T$. The size of $\zeta$ on the critical line is about $\sqrt{\log t}$ in mean square, much smaller than every known bound for a single $t$.

| $T$ | $\int_1^T \lvert \zeta(\frac12 + it) \rvert^2 \, dt$ | $T \log T$ | $T (\log \frac T{2\pi} + 2\gamma - 1)$ |
| --- | --- | --- | --- |
| 100 | 294.4 | 460.5 | 292.2 |
| 500 | 2275.2 | 3107.3 | 2265.6 |
| 1000 | 5211.3 | 6907.8 | 5224.3 |

The error $O(T)$ is visible: the quotient of the second and the third column tends to 1 only as fast as $1 - \frac c{\log T}$. The last column has the next term of the asymptotic formula. It is proved in [@titchmarsh1986], Chapter 7, and we quote it here. @fig:anls-mean-square shows both.

::: figure fig:anls-mean-square {fig=t3-anls-mean-square width=0.85}
Solid: the integral of $|\zeta(\frac12 + it)|^2$ from 1 to $T$. Dashed: the main term $T \log T$. Dotted: the main term with the next term, $T(\log \frac T{2\pi} + 2\gamma - 1)$. The solid line and the dotted line are almost the same.
:::

::: check chk:anls-dirichlet-polynomials
1. Find the mean of $|1 + 2^{-it}|^2$ over a long interval.
2. For which lengths $N$ of the polynomial does @thm:anls-mean-value give an asymptotic formula for $a_n = 1$?
3. Why do we not take $x = T$ on the whole interval $[0, T]$ in the proof of @thm:anls-zeta-mean-square?
:::
