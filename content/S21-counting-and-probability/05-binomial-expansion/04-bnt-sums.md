---
title: "Sums of binomial coefficients"
---

The binomial theorem holds for all numbers $a$ and $b$. When we put in special numbers, such as $a = b = 1$, the left side becomes a simple number, and the right side becomes a sum of binomial coefficients. Each such sum also has a proof by counting.

## The sum of a row

::: proposition prop:bnt-row-sum (The sum of a row)
For every whole number $n \ge 0$,
$$ \binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n} = 2^n. $$
:::

::: proof
Put $a = b = 1$ in @thm:bnt-binomial. The left side is $(1 + 1)^n = 2^n$, and each term on the right side is $\binom{n}{k} \cdot 1 \cdot 1$.
:::

The proof by counting looks at a set with $n$ elements. By Chapter 1 it has $2^n$ subsets. Sort the subsets by their number of elements. There are $\binom{n}{k}$ subsets with exactly $k$ elements, and each subset has exactly one size from 0 to $n$. So the sum of the $\binom{n}{k}$ is the number of all subsets, which is $2^n$. For example, row 10 in @fig:bnt-row-ten adds up to $2^{10} = 1024$.

## Even and odd

::: proposition prop:bnt-alternating (The sum with alternating signs)
For every whole number $n \ge 1$,
$$ \binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \dots + (-1)^n \binom{n}{n} = 0. $$
So a set with $n \ge 1$ elements has as many subsets with an even number of elements as subsets with an odd number of elements, namely $2^{n-1}$ of each kind.
:::

::: proof
Put $a = 1$ and $b = -1$ in @thm:bnt-binomial. The left side is $(1 - 1)^n = 0^n = 0$, since $n \ge 1$, and the right side is the sum with alternating signs. Move the terms with an odd $k$ to the other side. Then the sum of the $\binom{n}{k}$ with an even $k$ is equal to the sum with an odd $k$. The two sums add up to $2^n$ by @prop:bnt-row-sum, so each of them is $2^{n-1}$.
:::

For $n = 3$ the set $\{1, 2, 3\}$ has the even subsets $\{\ \}$, $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ and the odd subsets $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2, 3\}$: four of each kind, and $1 - 3 + 3 - 1 = 0$.

## A committee with a chair

::: proposition prop:bnt-chair (Each coefficient times its $k$)
For every whole number $n \ge 1$,
$$ 1 \cdot \binom{n}{1} + 2 \cdot \binom{n}{2} + 3 \cdot \binom{n}{3} + \dots + n \cdot \binom{n}{n} = n \cdot 2^{n-1}. $$
:::

::: proof
A club has $n$ members. We count the ways to form a committee from the members and to name one member of the committee as its chair. We count in two ways.

First, sort by the size $k$ of the committee. There are $\binom{n}{k}$ committees with $k$ members, and each has $k$ choices of a chair. So there are $k \binom{n}{k}$ ways with a committee of size $k$, and the left side counts all the ways.

Second, choose the chair first, in $n$ ways. Then each of the other $n - 1$ members is in the committee or not, so there are $2^{n-1}$ ways to choose the rest of the committee. This gives $n \cdot 2^{n-1}$ ways. Both counts count the same choices, so they are equal.
:::

For $n = 4$: $1 \cdot 4 + 2 \cdot 6 + 3 \cdot 4 + 4 \cdot 1 = 32 = 4 \cdot 2^3$. @thm:bdi-mean uses this sum to find the mean of the binomial distribution.

## The powers of 11

Now we can answer the question at the start of the chapter. By @cor:bnt-special with $x = 10$,
$$ 11^n = (1 + 10)^n = \binom{n}{0} + \binom{n}{1} 10 + \binom{n}{2} 10^2 + \dots + \binom{n}{n} 10^n. $$
So $11^n$ is the number with the "digits" $\binom{n}{n}, \dots, \binom{n}{1}, \binom{n}{0}$, read from the left. For $n \le 4$ all the coefficients are less than 10, so they are the true digits, and $11^4 = 14641$. In row 5 the two numbers 10 do not fit in one place, and we must carry:
$$ 11^5 = 1 \cdot 10^5 + 5 \cdot 10^4 + 10 \cdot 10^3 + 10 \cdot 10^2 + 5 \cdot 10 + 1 = 161\,051. $$
The pattern does not break. It is hidden by the carries.

## Powers grow fast

When all the terms are positive, we can drop some of them and get an inequality.

::: proposition prop:bnt-lower (A lower bound for a power)
For every number $x \ge 0$ and every whole number $n \ge 2$,
$$ (1 + x)^n \ge 1 + nx + \frac{n(n - 1)}{2} x^2 \ge 1 + nx. $$
:::

::: proof
By @cor:bnt-special, $(1 + x)^n = 1 + nx + \binom{n}{2} x^2 + \dots + x^n$, and $\binom{n}{2} = \frac{n(n - 1)}{2}$. For $x \ge 0$ each term is at least 0. Leave out all the terms after the third one, and then also the third one.
:::

For example, $1.01^{100} \ge 1 + 100 \cdot 0.01 = 2$. So at 1% interest an amount at least doubles in 100 years. With $x = 1$ the proposition gives $2^n \ge 1 + n + \frac{n(n - 1)}{2} > \frac{n^2}{2}$. So $\frac{n}{2^n} < \frac{2}{n}$, and $\frac{n}{2^n}$ gets as small as we want when $n$ is large: $2^n$ grows much faster than $n$.

::: check chk:bnt-sums
1. Find $\binom{7}{0} + \binom{7}{1} + \dots + \binom{7}{7}$ and $\binom{7}{0} + \binom{7}{2} + \binom{7}{4} + \binom{7}{6}$.
2. Check @prop:bnt-chair for $n = 3$.
3. Compute $101^3$ with the binomial theorem.
4. Show that $1.1^{20} \ge 3$ with @prop:bnt-lower.
:::
