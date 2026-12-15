---
title: The cost of arithmetic
---

A test for an integer of 600 digits must be judged by its cost. We count digit operations: the sum or product of two digits, with a carry, in a base $b$. On paper $b = 10$. A computer works with words of 64 bits, so $b = 2^{64}$, and a word holds about 19 decimal digits.

::: proposition prop:prt-power-cost (The cost of modular arithmetic)
Let $n \geq 2$ have $k$ digits in the base $b$. There is a constant $c$, which depends neither on $n$ nor on $b$, such that the following hold.

1. A sum or a difference of two numbers below $n$ costs at most $c k$ digit operations.
2. A product $xy \bmod n$ of two residues costs at most $c k^2$ digit operations.
3. A power $a^e \bmod n$ with $1 \leq e < n$ costs at most $2 c k^3 \log_2 b$ digit operations.
:::

::: proof
Part 1 is the schoolbook addition, one digit and one carry at a time. For part 2, the schoolbook product forms the $k^2$ products of a digit of $x$ with a digit of $y$, and adds $k$ shifted rows. Long division of $xy < n^2$ by $n$ finds at most $k + 1$ digits of the quotient. Each digit is guessed from the leading digits, and checked by a product and a subtraction of $k + 1$ digits, and Knuth shows that the guess is off by at most 2 [@knuth1997]. So the remainder also costs a constant times $k^2$. For part 3, @prop:zn-power-cost uses at most $2 \log_2 e$ products modulo $n$, and $\log_2 e < \log_2 n \leq k \log_2 b$.
:::

So doubling the number of digits makes a modular power about eight times as costly. Faster methods of multiplication exist. Karatsuba's method of 1962 multiplies two numbers of $k$ digits with about $k^{1.585}$ digit operations [@knuth1997], and Go's package `math/big` uses it for long numbers. For the tests of this chapter the schoolbook bound is enough.

## Trial division

By @prop:pc-trial-division, a composite $n$ has a prime factor $p \leq \sqrt n$. So $n$ is prime if no $p \leq \sqrt n$ divides it. For $n$ with $k$ digits this takes up to about $10^{k/2}/2$ divisions by the odd numbers below $\sqrt n$. Dividing only by primes helps little: by Chapter 10 there are about $\sqrt n/\log \sqrt n$ of them.

For $k = 600$ trial division needs about $10^{300}$ divisions. A Fermat power $a^{n-1} \bmod n$ needs about 4000 products modulo $n$, each of about $(600/19)^2 \approx 1000$ products of words. @fig:prt-cost compares the two. Trial division takes a second near 19 digits, a year near 30 digits, and outlasts the age of the universe near 53 digits. Twenty powers modulo $n$ stay below a second up to 1000 digits.

::: figure fig:prt-cost {fig=t1-prt-cost width=0.85}
A model of the time to test an integer of $k$ digits, for $10 \leq k \leq 1000$, on a computer that makes $10^9$ operations on words of 19 digits per second. Trial division needs about $10^{k/2}/2$ divisions. The Miller-Rabin test with 20 bases needs 20 powers modulo $n$. The dashed lines mark a second, a year and the age of the universe.
:::

The rest of the chapter replaces the search for a divisor by facts about powers modulo $n$ that hold for every prime. Such a test is fast, and the work is to show that composite numbers fail it.

::: check chk:prt-cost
1. How many squarings and multiplications does @alg:zn-power-mod need for $2^{560} \bmod 561$?
2. About how many divisions by odd numbers does trial division need for a prime near $10^{20}$?
3. A power modulo an integer of 300 digits takes 1 millisecond. About how long does it take for 600 digits, by @prop:prt-power-cost?
:::
