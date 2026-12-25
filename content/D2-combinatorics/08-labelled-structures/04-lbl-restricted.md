---
title: Restricted structures
---

A condition on the sizes of the parts is a condition on the class $\mathcal{C}$ of the exponential formula. To count the permutations with no cycle of length 1, or the set partitions into pairs, we take only the parts of the allowed sizes, and the formula does the rest. A second variable for the number of parts gives the Stirling numbers of both kinds in one series each.

## Parts of restricted sizes

::: proposition prop:lbl-restricted-blocks (Restricted cycles and blocks) {lean="none: rests on the exponential formula"}
Let $R$ be a set of positive integers.

1. The permutations of $[n]$ with each cycle length in $R$ have the exponential generating function $\exp \bigl( \sum_{k \in R} x^k/k \bigr)$.
2. The partitions of $[n]$ with each block size in $R$ have the exponential generating function $\exp \bigl( \sum_{k \in R} x^k/k! \bigr)$.
:::

::: proof
The cycles of length $k$ on $[k]$ are $(k - 1)!$ objects, with the series $x^k/k$. So the cycles with lengths in $R$ have the series $\sum_{k \in R} x^k/k$, and part 1 follows from @thm:lbl-exponential-formula. In part 2 there is one block on $[k]$, with the series $x^k/k!$.
:::

For $R = \{1, 2\}$ in part 1, the permutations have only fixed points and 2-cycles. These are the involutions, the permutations $\sigma$ with $\sigma \circ \sigma$ the identity.

::: proposition prop:lbl-involutions (Involutions) {lean="none: rests on the exponential formula; the recurrence needs a bijection on `Perm (Fin n)`"}
Let $t_n$ be the number of involutions of $[n]$. Then
$$ \sum_{n \ge 0} t_n \frac{x^n}{n!} = \exp \Bigl( x + \frac{x^2}{2} \Bigr) , \qquad t_n = \sum_{j \ge 0} \frac{n!}{j! \, 2^j \, (n - 2j)!} , $$ {#eq:lbl-involutions}
and $t_n = t_{n-1} + (n - 1) t_{n-2}$ for $n \ge 2$.
:::

::: proof
The series is part 1 of @prop:lbl-restricted-blocks. By part 1 of @lem:smb-exp-log it is $\exp x \cdot \exp(x^2/2) = \sum_i \frac{x^i}{i!} \sum_j \frac{x^{2j}}{2^j j!}$. The coefficient of $x^n$ is the sum over $i + 2j = n$, which gives the sum for $t_n$. Let $T(x)$ be the series. Then $T' = (1 + x) T$, and the coefficient of $x^{n-1}/(n-1)!$ gives $t_n = t_{n-1} + (n - 1) t_{n-2}$.
:::

The first values are $1, 1, 2, 4, 10, 26, 76, 232$. This completes @exr:gf-involutions of D1, which reached the same series by a longer road. The term with $j$ pairs in @eq:lbl-involutions also has a direct meaning: choose the $2j$ moved points and pair them up.

::: corollary cor:lbl-derangements-egf (Derangements)
The [[derangement|derangements]] have the exponential generating function
$$ D(x) = \exp \Bigl( \log \frac{1}{1 - x} - x \Bigr) = \frac{\exp(-x)}{1 - x} . $$
:::

::: proof
A derangement is a permutation with no cycle of length 1. So $R = \{2, 3, \dots\}$, and the sum in part 1 of @prop:lbl-restricted-blocks is $\log \frac{1}{1 - x} - x$. Part 1 of @lem:smb-exp-log splits the exponential into a product.
:::

::: lean cor:lbl-derangements-egf
:::

This is the series @eq:gf-derangement-egf of D1, found there from the fixed points. Here it comes from the cycles. The odd cycles give a series with a square root, and a recurrence that is easier to use than the series.

::: proposition prop:lbl-odd-cycles (Odd cycles) {lean="none: rests on the exponential formula"}
Let $a_n$ be the number of permutations of $[n]$ whose cycles all have odd length. Their series $A(x) = \exp \sum_{k \text{ odd}} x^k/k$ satisfies $A(x)^2 = \frac{1 + x}{1 - x}$, and
$$ a_{2m} = \bigl( 1 \cdot 3 \cdots (2m - 1) \bigr)^2 , \qquad a_{2m+1} = (2m + 1) \, a_{2m} . $$ {#eq:lbl-odd-cycles}
:::

::: proof
Let $L = \sum_{k \text{ odd}} x^k/k$. Then $L' = \sum_{j \ge 0} x^{2j} = 1/(1 - x^2)$, so $A' = A/(1 - x^2)$ by part 2 of @lem:smb-exp-log. In the form $(1 - x^2) A' = A$, the coefficients of $x^n/n!$ give
$$ a_{n+1} = a_n + n (n - 1) \, a_{n-1} \qquad (n \ge 1) , $$
with $a_0 = a_1 = 1$. Let $d_m = 1 \cdot 3 \cdots (2m - 1)$. If $a_{2m} = d_m^2$ and $a_{2m-1} = (2m - 1) d_{m-1}^2$, then $a_{2m+1} = d_m^2 + 2m (2m - 1)^2 d_{m-1}^2 = (2m + 1) d_m^2$. In the same way $a_{2m+2} = (2m + 1) d_m^2 + (2m + 1)(2m) d_m^2 = d_{m+1}^2$, and induction gives @eq:lbl-odd-cycles.

For the square, $2L = \log \frac{1}{1 - x} - \log \frac{1}{1 + x}$, since the even terms cancel and the odd terms add. So $A^2 = \exp(2L) = \frac{1}{1 - x} (1 + x)$ by parts 1 and 3 of @lem:smb-exp-log.
:::

For $n = 4$, @eq:lbl-odd-cycles gives $a_4 = 9$: the identity and the 8 permutations with one 3-cycle and one fixed point.

## Stirling numbers from one series

The second variable of @eq:lbl-exp-bivariate counts the parts. For permutations the parts are the cycles, and for set partitions they are the blocks. So the Stirling numbers of D1 are the coefficients of two bivariate series.

::: theorem thm:lbl-stirling-bgf (The Stirling series) {lean="none: this library has only the rising factorial formula, not the two series"}
Let $c(n, k)$ and $S(n, k)$ be the [[stirling-first-kind|Stirling numbers]] of the first and the second kind. Then
$$ \sum_{n, k \ge 0} c(n, k) \, u^k \frac{x^n}{n!} = \exp \Bigl( u \log \frac{1}{1 - x} \Bigr) , \qquad \sum_{n, k \ge 0} S(n, k) \, u^k \frac{x^n}{n!} = \exp \bigl( u (\exp x - 1) \bigr) . $$ {#eq:lbl-stirling-bgf}
Moreover the coefficient of $x^n/n!$ in the first series is the rising factorial $u^{\overline{n}} = u (u + 1) \cdots (u + n - 1)$.
:::

::: proof
The two series are part 4 of @thm:lbl-exponential-formula for the cycles of the permutations and for the blocks of the set partitions. Let $F$ be the first series, and $f_n(u)$ the coefficient of $x^n/n!$. By part 2 of @lem:smb-exp-log, $F' = \frac{u}{1 - x} F$, so $(1 - x) F' = u F$. The coefficients of $x^n/n!$ give $f_{n+1} - n f_n = u f_n$, so $f_{n+1} = (u + n) f_n$ with $f_0 = 1$, and $f_n = u^{\overline{n}}$.
:::

The last claim is @eq:ptn-rising of D1, and the coefficient of $u^k$ in the second series is the series @eq:gf-stirling-egf of D1. The bivariate series also gives means. The mean number of cycles of a permutation of $[n]$ is the derivative of $u^{\overline{n}}$ in $u$ at $u = 1$, divided by $n!$, as in @thm:smb-mean-variance. This is the harmonic number $1 + \frac12 + \dots + \frac1n$, as @exr:lbl-mean-cycles asks you to show.

## Dobiński's formula

At $u = 1$ the second series of @eq:lbl-stirling-bgf is $\exp(\exp x - 1)$. If we treat $\exp$ as a function of a real number, then $\exp(\exp x - 1) = e^{-1} \sum_m \exp(mx)/m!$, and the coefficient of $x^n/n!$ in $\exp(mx)$ is $m^n$. This suggests a formula for $B_n$ as an infinite sum. The proof needs a little care, since the formal series and the real sum live in different worlds.

::: theorem thm:lbl-dobinski (Dobiński's formula) {lean="none: needs the Bell series `exp(e^x - 1)`, not in Mathlib"}
For each $n \ge 0$,
$$ B_n = \frac{1}{e} \sum_{m \ge 0} \frac{m^n}{m!} . $$ {#eq:lbl-dobinski}
:::

::: proof
By the binomial theorem, $(\exp x - 1)^k = \sum_{j=0}^{k} \binom{k}{j} (-1)^{k-j} \exp(jx)$ as formal series, and $\exp(jx)$ has the coefficients $j^n/n!$. So the coefficient of $x^n/n!$ in $(\exp x - 1)^k/k!$ is
$$ S(n, k) = \sum_{j=0}^{k} \frac{j^n}{j!} \cdot \frac{(-1)^{k-j}}{(k - j)!} . $$
This is 0 for $k > n$. Sum over $k \le K$ for some $K \ge n$, and put $i = k - j$:
$$ B_n = \sum_{k=0}^{K} S(n, k) = \sum_{j + i \le K} \frac{j^n}{j!} \cdot \frac{(-1)^i}{i!} . $$
The right side is the sum of the first $K + 1$ terms of the Cauchy product of the series $\sum_j j^n/j!$ and $\sum_i (-1)^i/i!$. Both converge absolutely, with the sums $\sum_j j^n/j!$ and $e^{-1}$. By Mertens' theorem on the Cauchy product, from N1 Calculus, these partial sums tend to the product of the two sums as $K \to \infty$. The left side does not depend on $K$, so it equals this product.
:::

For $n = 3$, the sum $\sum_m m^3/m!$ is $1 + 4 + 4.5 + 2.667 + 1.042 + \dots$, which is $5e$, so $B_3 = 5$. This completes @exr:ptn-dobinski of D1. The formula also says that $B_n$ is the $n$th moment of the Poisson law with mean 1, which takes the value $m$ with the probability $e^{-1}/m!$.

::: check chk:lbl-restricted
1. Use the recurrence of @prop:lbl-involutions to compute $t_8$.
2. Write the series of the set partitions into blocks of size 2, and find the number for $n = 6$.
3. Read off $c(4, 2)$ from the coefficient of $u^2$ in $u (u + 1)(u + 2)(u + 3)$.
:::
