---
title: Identities by the binomial theorem
---

The third reading of $\binom{n}{k}$ is as a coefficient. Once a binomial coefficient sits inside a polynomial, the tools of algebra apply to it: we may put in values for $x$, multiply polynomials, and take derivatives. Each tool turns one identity between polynomials into many identities between numbers.

## The expansion of $(1 + x)^n$

::: proposition prop:bin-expansion (The expansion of a power of $1 + x$)
For each $n \ge 0$, as polynomials in $x$,
$$ (1 + x)^n = \sum_{k=0}^{n} \binom{n}{k} x^k . $$ {#eq:bin-expansion}
:::

::: proof
Write $(1 + x)^n$ as a product of $n$ factors $(1 + x)$, numbered 1 to $n$, and multiply out. Each term of the product picks, from each factor, either 1 or $x$, so the terms match the subsets $S$ of $[n]$, with $S$ the set of factors that give $x$. The term of $S$ is $x^{\lvert S \rvert}$. So the coefficient of $x^k$ is the number of $k$-subsets of $[n]$, which is $\binom{n}{k}$ by @thm:choose-counts-subsets.
:::

::: lean prop:bin-expansion
:::

This is the case $a = x$, $b = 1$ of the binomial theorem of F1 Chapter 7, and the case of two letters of the multinomial theorem in @thm:sel-multinomial-theorem. The proof here is by counting; the proof in F1 is by induction and Pascal's rule. Either way, @eq:bin-expansion is an identity of polynomials, so it holds for each real number $x$, and also for $x$ in any setting where products commute, such as the integers modulo $p$ of Section 6.

## Values of $x$

The value $x = 1$ gives the row sum $\sum_k \binom{n}{k} = 2^n$ of @cor:bin-row-sum once more. The value $x = -1$ gives, for $n \ge 1$,
$$ \sum_{k=0}^{n} (-1)^k \binom{n}{k} = (1 - 1)^n = 0 . $$ {#eq:bin-alternating}
This is @prop:cnt-even-odd of Chapter 1: a nonempty set has as many subsets of even size as of odd size. Add the two sums and divide by 2; the even entries of a row, $\binom{n}{0} + \binom{n}{2} + \binom{n}{4} + \dots$, add up to $2^{n-1}$ when $n \ge 1$.

::: example ex:bin-three-to-n (Powers of 3)
Put $x = 2$: $\sum_k \binom{n}{k} 2^k = 3^n$. A count explains it. The right side counts the words of length $n$ over the letters $a, b, c$. Sort them by the set $S$ of places that do not hold $a$. A set $S$ with $k$ places gives $2^k$ words, one for each way to fill those places with $b$ or $c$, and there are $\binom{n}{k}$ such sets.
:::

The alternating sum of a part of a row is not 0, but it has a closed form.

::: proposition prop:bin-partial-alternating (Partial alternating sums)
For $n \ge 1$ and $m \ge 0$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m} . $$
:::

::: proof
By Pascal's rule, $\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$ for all $k$, with $\binom{n-1}{-1} = 0$. So
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = \sum_{k=0}^{m} (-1)^k \binom{n-1}{k} - \sum_{k=0}^{m} (-1)^{k-1} \binom{n-1}{k-1} . $$
Put $b_k = (-1)^k \binom{n-1}{k}$. The sum is $\sum_{k=0}^{m} (b_k - b_{k-1}) = b_m - b_{-1} = b_m$, since the terms cancel in pairs and $b_{-1} = 0$.
:::

::: lean prop:bin-partial-alternating
:::

For $n = 6$ and $m = 2$: $1 - 6 + 15 = 10 = \binom{5}{2}$. For $m \ge n$ the right side is 0, which is @eq:bin-alternating again. Sums of this kind come back in Chapter 5, where the terms of inclusion and exclusion alternate in sign, and the partial sums give bounds.

## Derivatives

A polynomial identity stays true when we take the derivative of both sides. The derivative of $x^k$ is $k x^{k-1}$, so the derivative brings down a factor $k$.

::: proposition prop:bin-moments (Weighted row sums)
For $n \ge 1$,
$$ \sum_{k=0}^{n} k \binom{n}{k} = n \, 2^{n-1} , $$ {#eq:bin-first-moment}
and for $n \ge 2$,
$$ \sum_{k=0}^{n} k (k-1) \binom{n}{k} = n (n-1) \, 2^{n-2} . $$ {#eq:bin-second-moment}
:::

::: proof
The derivative of @eq:bin-expansion is $n (1 + x)^{n-1} = \sum_k k \binom{n}{k} x^{k-1}$. Put $x = 1$ for @eq:bin-first-moment. The derivative once more is $n(n-1)(1 + x)^{n-2} = \sum_k k(k-1) \binom{n}{k} x^{k-2}$, and $x = 1$ gives @eq:bin-second-moment.
:::

::: lean prop:bin-moments
:::

A count proves @eq:bin-first-moment too. Both sides count the pairs $(S, c)$ where $S$ is a subset of $[n]$ and $c \in S$ is its chair. Sorted by the size $k$ of $S$, there are $k \binom{n}{k}$ pairs; sorted by the chair, there are $n$ chairs and $2^{n-1}$ subsets of the other elements to join each one. In the same way @eq:bin-second-moment counts the subsets with a chair and a secretary.

The two sums tell us how the entries of a row are spread. Divide @eq:bin-first-moment by $2^n$: the average size of a subset of $[n]$ is $n/2$. Expand $(k - n/2)^2 = k(k-1) + k - n k + n^2/4$ and use both sums with @cor:bin-row-sum. This gives
$$ \sum_{k=0}^{n} \Bigl(k - \frac{n}{2}\Bigr)^2 \binom{n}{k} = n(n-1) 2^{n-2} + n 2^{n-1} - n^2 2^{n-1} + \frac{n^2}{4} 2^n = n \, 2^{n-2} . $$
So the average of $(k - n/2)^2$ over all subsets is $n/4$. A typical subset differs from $n/2$ in size by about $\sqrt{n}/2$. The row grows longer as $n$ grows, but most of its weight sits in a window of width about $\sqrt{n}$ around the middle.

@fig:binomial-rows shows this. Panel (b) shifts each row by $n/2$ and scales it by $\sqrt{n}/2$, the two numbers we found. After the change of scale the rows nearly coincide. The common limit is the bell curve $e^{-t^2/2}/\sqrt{2\pi}$, which is the de Moivre-Laplace theorem of P1 Chapter 11.

::: figure fig:binomial-rows {fig=d1-binomial-rows width=0.95}
Rows of Pascal's triangle as curves, for $n = 10, 40, 160$. (a) The points $(k/n, \binom{n}{k}/2^n)$: each row sums to 1, the peak sits at $k/n = 1/2$, and the curve gets lower and narrower as $n$ grows. (b) The same rows with $k$ moved to $t = (k - n/2)/(\sqrt{n}/2)$ and the heights multiplied by $\sqrt{n}/2$. The three rows nearly fall on one bell curve, drawn dashed.
:::

::: check chk:bin-algebra
1. Compute $\sum_k \binom{7}{k}$, $\sum_k (-1)^k \binom{7}{k}$ and $\sum_k k \binom{7}{k}$.
2. Compute $\binom{8}{0} - \binom{8}{1} + \binom{8}{2} - \binom{8}{3}$ in two ways.
3. What does $x = 10$ in @eq:bin-expansion say about the number $11^n$? Check that the digits of $11^4$ are row 4, and explain why the digits of $11^5$ are not row 5.
:::
