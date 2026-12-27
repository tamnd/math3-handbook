---
title: Subsequences and the Bolzano-Weierstrass theorem
---

The sequence $a_n = (-1)^n (1 + 1/n)$ diverges, but it is made of two parts that converge. The terms with even index are $\tfrac32, \tfrac54, \tfrac76, \dots$ and tend to 1. The terms with odd index are $-2, -\tfrac43, -\tfrac65, \dots$ and tend to $-1$. A part of a sequence that keeps the order of the terms is a subsequence.

::: definition def:subsequence (Subsequence)
Let $(a_n)$ be a sequence and let $n_1 < n_2 < n_3 < \dots$ be a strictly increasing sequence of positive integers. The sequence $(b_k)$ with $b_k = a_{n_k}$ is a **subsequence** of $(a_n)$.
:::

::: lean def:subsequence
:::

The index of a subsequence is $k$, not $n$. The term $b_k$ is the $k$-th term that we keep, and $n_k$ says where it sits in the original sequence. For the even terms above, $n_k = 2k$ and $b_k = a_{2k} = 1 + 1/(2k)$. Since the $n_k$ are distinct positive integers in increasing order, induction gives
$$ n_k \ge k \quad \text{for every } k . $$ {#eq:cpl-nk-ge-k}
The sequence $a_1, a_1, a_2, a_2, \dots$ is not a subsequence of $(a_n)$, since it uses a term twice. The sequence $a_2, a_1, a_3, a_4, \dots$ is not a subsequence either, since it changes the order.

## Subsequences of a convergent sequence

::: proposition prop:cpl-subsequence-limit (Subsequences keep the limit)
If $a_n \to L$, then every subsequence of $(a_n)$ also tends to $L$.
:::

::: proof
Let $\varepsilon > 0$, and take $N$ with $\lvert a_n - L \rvert < \varepsilon$ for all $n \ge N$. For $k \ge N$, @eq:cpl-nk-ge-k gives $n_k \ge k \ge N$, so $\lvert a_{n_k} - L \rvert < \varepsilon$.
:::

::: lean prop:cpl-subsequence-limit
:::

The proposition is a quick test for divergence. If two subsequences have different limits, then the sequence has no limit, since otherwise both would tend to it. @fig:cpl-subsequence shows this for the example of the opening.

::: figure fig:cpl-subsequence {fig=n1-subsequence width=1}
The sequence $a_n = (-1)^n (1 + 1/n)$. The even terms $b_k = a_{2k}$ (filled points) form a subsequence that tends to 1, and the odd terms (hollow points) form a subsequence that tends to $-1$. Two subsequences with different limits show that $(a_n)$ diverges.
:::

::: example ex:cpl-two-subsequences (Divergence from two subsequences)
1. $a_n = \cos(n \pi / 3)$. The subsequence $a_{6k} = 1$ tends to 1, and $a_{6k+3} = -1$ tends to $-1$. So $(a_n)$ diverges.
2. $a_n = n^{(-1)^n}$, that is $1, 2, \tfrac13, 4, \tfrac15, \dots$. The odd terms tend to 0, and the even terms are not bounded. So $(a_n)$ diverges.
:::

## The Bolzano-Weierstrass theorem

A bounded sequence need not converge. The next theorem says that it always has a part that does. This is the second main consequence of completeness, and later chapters use it to prove that a continuous function on a closed interval has a maximum.

::: theorem thm:bolzano-weierstrass (Bolzano-Weierstrass theorem)
Every bounded sequence of real numbers has a convergent subsequence.
:::

::: lean thm:bolzano-weierstrass
:::

The first proof halves an interval again and again and then applies the nested interval property (@prop:reals-nested-intervals) of Chapter 1. @fig:cpl-bisection-bw shows the steps for one sequence.

::: proof
Let $\lvert a_n \rvert \le M$ for all $n$, and let $I_0 = [-M, M]$. Then $I_0$ holds $a_n$ for infinitely many $n$, in fact for all $n$.

Suppose that $I_k = [c_k, d_k]$ holds $a_n$ for infinitely many $n$. Cut it at the midpoint into two closed halves. At least one half holds $a_n$ for infinitely many $n$, since otherwise $I_k$ would hold only finitely many. Let $I_{k+1}$ be such a half, the left one if both qualify. This gives closed intervals
$$ I_0 \supseteq I_1 \supseteq I_2 \supseteq \dots , \qquad d_k - c_k = \frac{2M}{2^k} . $$
By @prop:reals-nested-intervals there is a number $x$ in all of them.

Now choose the indices. Let $n_1$ be an index with $a_{n_1} \in I_1$. When $n_k$ is chosen, $I_{k+1}$ holds $a_n$ for infinitely many $n$, so there is one with $n > n_k$; let $n_{k+1}$ be such an index. Then $n_1 < n_2 < \dots$, and $a_{n_k}$ and $x$ both lie in $I_k$, so
$$ \lvert a_{n_k} - x \rvert \le d_k - c_k = \frac{2M}{2^k} \le \frac{2M}{k} . $$
The right side tends to 0, so $a_{n_k} \to x$ by @thm:squeeze.
:::

::: figure fig:cpl-bisection-bw {fig=n1-bisection-bw width=1}
The proof of @thm:bolzano-weierstrass for $a_n = (-1)^n (\tfrac12 + \tfrac1n)$. Each row is a copy of the number line, with the terms as grey ticks. The thick bar is $I_k$: first $[-2, 2]$, then $[-2, 0]$, $[-1, 0]$, $[-1, -\tfrac12]$, $[-\tfrac34, -\tfrac12]$ and $[-\tfrac58, -\tfrac12]$. The filled point is the chosen term $a_{n_k}$ with $n_k = 1, 3, 5, 7, 9$. The intervals close in on $-\tfrac12$.
:::

In the figure, both halves of $[-2, 2]$ hold infinitely many terms, the odd ones near $-\tfrac12$ and the even ones near $\tfrac12$. The rule takes the left half, and from then on the intervals follow the odd terms. The proof does not say how to decide whether a half holds infinitely many terms. For a sequence given by a formula you can often decide, but in general no finite computation can. So the theorem proves that a limit point exists without giving a method to find it.

## A second proof, with peaks

The second proof finds a monotone subsequence and then applies @thm:monotone-convergence. It works for every sequence, bounded or not.

::: definition def:cpl-peak (Peak)
A term $a_m$ is a **peak** of $(a_n)$ if $a_m \ge a_n$ for every $n > m$.
:::

::: lean def:cpl-peak
:::

Think of the terms as towers in a row, and of a person on tower $m$ who looks to the right. The term is a peak if no later tower is taller. @fig:cpl-peak-points shows a sequence with infinitely many peaks and one with none.

::: figure fig:cpl-peak-points {fig=n1-peak-points width=1}
Peaks. (a) For $a_n = (2 + (-1)^n)/n$ the peaks are the even terms $3/n$. From each peak the view to the right (the thin line) passes over all later terms, and the peaks form a decreasing subsequence. (b) For $b_n = -a_n$ there is no peak. Each term has a later larger term, and the choice $n_1 = 1$, $n_2 = 3$, $n_3 = 5$, and so on, gives an increasing subsequence (filled points).
:::

::: proposition prop:cpl-monotone-subsequence (Every sequence has a monotone subsequence)
Every sequence of real numbers has a monotone subsequence.
:::

::: proof
Suppose first that $(a_n)$ has infinitely many peaks, at indices $m_1 < m_2 < \dots$. Each $a_{m_k}$ is a peak and $m_{k+1} > m_k$, so $a_{m_k} \ge a_{m_{k+1}}$. The peaks form a decreasing subsequence.

Suppose next that there are only finitely many peaks. Let $n_1$ be an index after the last peak, or $n_1 = 1$ if there is no peak. The term $a_{n_1}$ is not a peak, so there is an $n_2 > n_1$ with $a_{n_2} > a_{n_1}$. The term $a_{n_2}$ is not a peak either, so there is an $n_3 > n_2$ with $a_{n_3} > a_{n_2}$. By induction this gives a strictly increasing subsequence.
:::

::: lean prop:cpl-monotone-subsequence
:::

If $(a_n)$ is bounded, the monotone subsequence of @prop:cpl-monotone-subsequence is bounded, and it converges by @thm:monotone-convergence. This proves @thm:bolzano-weierstrass a second time. The first proof used the nested interval property and the second used monotone convergence, and both of these rest on completeness.

::: check chk:cpl-subsequences
1. Is $a_3, a_5, a_7, \dots$ a subsequence of $(a_n)$? Is $a_1, a_4, a_9, a_{16}, \dots$? Is $a_2, a_2, a_3, a_3, \dots$?
2. Show with two subsequences that $a_n = \sin(n \pi / 2)$ diverges.
3. Find the peaks of $a_n = 1/n$ and of $a_n = n$.
:::
