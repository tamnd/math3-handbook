---
title: Using the factorization
---

A teacher wants to put 72 chairs in equal rows. How many different numbers of rows are possible? Each possible number of rows is a divisor of 72. We could try every number from 1 to 72. The [[factorization-into-primes|prime factorization]] gives a faster way. Since $72 = 2^3 \times 3^2$, every divisor of 72 is a product of some of these primes.

::: proposition prop:prm-divisors (The divisors from the factorization)
Let $n$ be a whole number larger than 1. A whole number $d$ divides $n$ exactly when every prime of $d$ is a prime of $n$, and each prime is in $d$ at most as many times as in $n$.
:::

::: proof
Suppose that $d$ divides $n$, so $n = d \times e$. Put the prime factorization of $d$ next to the prime factorization of $e$. Together they give a product of primes equal to $n$. By @thm:prm-fundamental, this is the prime factorization of $n$. So every prime of $d$ is in the factorization of $n$, at least as many times as in $d$. On the other hand, suppose that the primes of $d$ are part of the primes of $n$. Let $e$ be the product of the primes of $n$ that are left over. Then $d \times e = n$, so $d$ divides $n$.
:::

So a divisor of $72 = 2^3 \times 3^2$ has the form $2^i \times 3^j$, where $i$ is 0, 1, 2 or 3, and $j$ is 0, 1 or 2. Here $2^0$ and $3^0$ mean 1: the prime is not used. @fig:prm-divisors shows all the divisors in a table. There are $4 \times 3 = 12$ of them, so the teacher has 12 choices.

::: figure fig:prm-divisors {fig=s10-prm-divisors width=0.4}
The divisors of $72 = 2^3 \times 3^2$. Each row uses a power of 2, each column uses a power of 3, and each cell is their product.
:::

::: proposition prop:prm-count (The number of divisors)
If $n = p^a \times q^b$ for two different primes $p$ and $q$, then $n$ has $(a + 1) \times (b + 1)$ divisors. The same rule holds for more primes: add 1 to each exponent, and multiply.
:::

::: proof
By @prop:prm-divisors, a divisor uses the prime $p$ some number of times from 0 to $a$. These are $a + 1$ choices. In the same way, it has $b + 1$ choices for $q$. Each pair of choices gives one divisor, and different pairs give different divisors, by @thm:prm-fundamental. So there are $(a + 1) \times (b + 1)$ divisors.
:::

## Squares

A square is a whole number that is equal to $m \times m$ for a whole number $m$, such as $36 = 6 \times 6$. Look at the prime factorizations: $36 = 2^2 \times 3^2$ and $144 = 2^4 \times 3^2$. All the exponents are even.

::: proposition prop:prm-square (A square has even exponents)
A whole number larger than 1 is a square exactly when every exponent in its prime factorization is even.
:::

::: proof
If $n = m \times m$, then the prime factorization of $n$ is the factorization of $m$ written twice. So each prime is there an even number of times. On the other hand, if every exponent of $n$ is even, put half of each prime into $m$. Then $m \times m = n$.
:::

::: example ex:prm-divisors (Divisors and squares)
1. $60 = 2^2 \times 3 \times 5$ has $3 \times 2 \times 2 = 12$ divisors.
2. $2^5 = 32$ has 6 divisors: 1, 2, 4, 8, 16 and 32.
3. $900 = 2^2 \times 3^2 \times 5^2$ is a square: $900 = 30 \times 30$.
4. $72 = 2^3 \times 3^2$ is not a square, because the exponent 3 is odd. But $2 \times 72 = 144 = 12 \times 12$ is a square.
5. A prime has exactly 2 divisors. Its exponent is 1, and $1 + 1 = 2$.
:::

::: example ex:prm-divisors-non (A non-example)
Ben counts the divisors of $72 = 2^3 \times 3^2$ as $3 \times 2 = 6$. He multiplies the exponents. But the exponent of 2 in a divisor can also be 0, so there are 4 choices, not 3. The correct count is $(3 + 1) \times (2 + 1) = 12$.
:::

## A method for counting divisors

::: example ex:prm-method-count (The divisors of 360)
How many divisors does 360 have? Which of them are squares?

Step 1. Find the prime factorization: $360 = 2^3 \times 3^2 \times 5$.

Step 2. Add 1 to each exponent: $3 + 1 = 4$, $2 + 1 = 3$, and $1 + 1 = 2$.

Step 3. Multiply: $4 \times 3 \times 2 = 24$. So 360 has 24 divisors.

Step 4. A square divisor needs even exponents: $2^0$ or $2^2$, then $3^0$ or $3^2$, then $5^0$. This gives $2 \times 2 \times 1 = 4$ square divisors: 1, 4, 9 and 36.
:::

::: pitfall pit:prm-plus-one (Remember the exponent 0)
Each prime can also be missing from a divisor. That is why you add 1 to each exponent before you multiply. Check on a small number: $4 = 2^2$ has the 3 divisors 1, 2 and 4, not 2 divisors.
:::

::: check chk:prm-using-the-factorization
1. List all the divisors of $2^2 \times 7 = 28$.
2. How many divisors has $2^4 \times 3^3$?
3. Is $2^6 \times 5^2$ a square? If it is, of which number?
4. Find the smallest whole number that you can multiply by $2 \times 3^2 \times 5$ to get a square.
:::
