---
title: Decimal periods and Artin's conjecture
---

Divide 1 by 7 by long division: $1/7 = 0.142857\,142857\ldots$, and the block of six digits repeats for ever. Divide 1 by 13: $1/13 = 0.076923\,076923\ldots$, again six digits. Why six, and which primes give the longest blocks?

Let $n \geq 2$ with $\gcd(n, 10) = 1$. The **decimal period** of $1/n$ is the least $j \geq 1$ such that the decimal digits of $1/n$ repeat with period $j$ from the first digit on.

::: proposition prop:ord-decimal-period (The period is an order)
Let $n \geq 2$ with $\gcd(n, 10) = 1$. Then the decimal digits of $1/n$ repeat from the first digit on, and the decimal period of $1/n$ is $\operatorname{ord}_n(10)$.
:::

::: proof
Let $k = \operatorname{ord}_n(10)$. Then $n$ divides $10^k - 1$, say $10^k - 1 = nc$ with $0 < c < 10^k$. So
$$
\frac{1}{n} = \frac{c}{10^k - 1} = c \left(10^{-k} + 10^{-2k} + 10^{-3k} + \cdots\right),
$$
and the digits of $1/n$ are the $k$ digits of $c$, with leading zeros, repeated for ever. Conversely, suppose the digits repeat with period $j$ from the first digit on, with block $B$. Then $10^j/n - 1/n = B$ is an integer, so $n \mid 10^j - 1$, and $j \geq k$ by the definition of the order. So the least period is $k$.
:::

For $n = 7$, $10^6 - 1 = 999999 = 7 \cdot 142857$, and $142857$ is the block. For a prime $p \neq 2, 5$, the period divides $p - 1$, and it equals $p - 1$ exactly when 10 is a primitive root modulo $p$. Then $1/p$ has the longest possible period. Such primes are called full-period primes. Below 200 they are 7, 17, 19, 23, 29, 47, 59, 61, 97, 109, 113, 131, 149, 167, 179, 181 and 193. Other primes have short periods: $1/11 = 0.0909\ldots$ has period 2, $1/37 = 0.027027\ldots$ has period 3, and $1/101$ has period 4. @fig:ord-decimal-periods plots the periods for the primes below 200.

::: figure fig:ord-decimal-periods {fig=t1-ord-decimal-periods width=0.95}
The decimal period of $1/p$ for the primes $p < 200$ other than 2 and 5. Each point lies on or below the line $p - 1$, at a divisor of $p - 1$. The seventeen full-period primes (orange) lie on the line.
:::

The same holds in every base $b$. The period of $1/p$ in base $b$ is $\operatorname{ord}_p(b)$, and in base 2 the full-period primes are those with 2 as a primitive root.

## Artin's conjecture

Are there infinitely many full-period primes? In @fig:ord-decimal-periods they are more than a third of the primes, and among the primes below $10^5$, 10 is a primitive root for 37.7% of them, and 2 for 37.6% of them. It is a conjecture that there are infinitely many, and the end of this section says what is known.

::: remark rem:ord-artin (The statement of the conjecture)
Let $a$ be an integer that is not $-1$ and not a square. Then $a$ is a primitive root modulo infinitely many primes.
:::

The two exceptions are needed. The unit $-1$ has order at most 2. A square $a = b^2$ has $a^{(p-1)/2} = b^{p-1} \equiv 1$ for every odd prime $p \nmid b$, so its order is at most $(p - 1)/2$. Emil Artin proposed **Artin's conjecture** in 1927. He also gave a guess for the proportion of primes with $a$ as a primitive root. For $a = 2$ and for $a = 10$ his guess is about $0.3739558$, close to the counts above.

What is known is less, and harder than anything in this book. In 1967 Christopher Hooley proved the conjecture, with Artin's proportion, under the generalized Riemann hypothesis, an unproved claim about the zeros of functions attached to number fields [@hooley1967]. In 1986 Roger Heath-Brown proved, with no unproved hypothesis, that at most two primes $a$ fail the conjecture [@heathbrown1986]. So at least one of 2, 3 and 5 is a primitive root modulo infinitely many primes. But for no single $a$, not even 2, is a refereed proof known as of December 2026. A preprint of OpenAI, dated October 4, 2026, claims that each integer $a$ other than $-1$ and the squares is a primitive root modulo infinitely many primes [@openai2026l]. It does not claim Artin's proportion. A second preprint, dated December 11, 2026, claims the hypothesis that Hooley used [@openai2026da]. Neither preprint is refereed at the time of writing, and this chapter does not use them.

::: check chk:ord-decimals
1. Find the decimal periods of $1/21$ and $1/27$ with @prop:ord-decimal-period.
2. Why is 4 a primitive root modulo no odd prime?
3. Find the primes $p$ for which $1/p$ has period 5, using $10^5 - 1 = 99999 = 9 \cdot 41 \cdot 271$.
:::
