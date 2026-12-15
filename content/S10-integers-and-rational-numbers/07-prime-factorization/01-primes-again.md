---
title: Primes again
---

Which of the numbers 51, 91 and 97 are primes? All three are odd, and none of them is in the times tables up to $10 \times 10$. But $51 = 3 \times 17$ and $91 = 7 \times 13$. Only 97 is a prime. To be sure, we need a method that does not depend on luck.

Recall from the earlier books: a prime number is a whole number larger than 1 whose only divisors are 1 and the number itself. A composite number is a whole number larger than 1 that is not prime. So a composite number $n$ can be written as $n = a \times b$ with $a$ and $b$ both larger than 1. The number 1 is not prime and not composite. @sec:only-one-way gives a good reason for this choice.

## The sieve of Eratosthenes

To find all the primes up to 100, write the numbers from 2 to 100. Circle 2, and cross out every larger multiple of 2. Circle the next number that is not crossed out, which is 3, and cross out every larger multiple of 3. Go on in this way with 5 and 7. All the numbers that are left are primes. @fig:prm-sieve shows the result: there are 25 primes up to 100.

::: figure fig:prm-sieve {fig=s10-prm-sieve width=0.6}
The primes up to 100 are in circles. All the other numbers from 2 to 100 are multiples of 2, 3, 5 or 7.
:::

Why can we stop after 7? The next prime is 11, and $11 \times 11 = 121$ is larger than 100. The next two propositions give the reason.

::: proposition prop:prm-prime-divisor (A prime divisor)
Every whole number larger than 1 has a prime divisor. Its smallest divisor larger than 1 is a prime.
:::

::: proof
Let $n$ be larger than 1, and let $d$ be the smallest divisor of $n$ that is larger than 1. Suppose that $d$ is not prime. Then $d = u \times v$ with $1 < u < d$. But $u$ divides $d$, and $d$ divides $n$, so $u$ divides $n$. Then $u$ is a divisor of $n$ that is larger than 1 and smaller than $d$. This is not possible, so $d$ is prime.
:::

::: proposition prop:prm-test (The test for primes)
Let $n$ be a whole number larger than 1. Suppose that no prime $p$ with $p \times p \le n$ divides $n$. Then $n$ is prime.
:::

::: proof
Suppose that $n$ is composite. Then $n = a \times b$ with $a$ and $b$ larger than 1. Choose $a$ to be the smaller of the two factors, so $a \le b$. Then $a \times a \le a \times b = n$. By @prop:prm-prime-divisor, $a$ has a prime divisor $p$, and $p \le a$. So $p \times p \le a \times a \le n$, and $p$ divides $n$, because $p$ divides $a$. So if no such prime divides $n$, then $n$ cannot be composite, and it is prime.
:::

@fig:prm-pairs shows the idea for 36. The divisors of 36 come in pairs with the product 36. In each pair, one divisor is at most 6, because $6 \times 6 = 36$. So to find a divisor of a number, you only have to look up to the point where $p \times p$ becomes larger than the number.

::: figure fig:prm-pairs {fig=s10-prm-pairs width=0.8}
The divisors of 36 in pairs: $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ and $6 \times 6$. In each pair, the smaller divisor is at most 6.
:::

::: example ex:prm-test (Using the test)
1. 97: the primes with $p \times p \le 97$ are 2, 3, 5 and 7. None of them divides 97. So 97 is prime.
2. 91: try 2, 3, 5 and 7. Then 7 divides 91, because $91 = 7 \times 13$. So 91 is composite.
3. 113: the primes with $p \times p \le 113$ are 2, 3, 5 and 7, because $11 \times 11 = 121$. None of them divides 113. So 113 is prime.
4. 2 is prime. It is the only even prime, because every larger even number has the divisor 2.
:::

::: example ex:prm-test-non (A non-example)
Leo says that 1 is prime, because its only divisors are 1 and itself. But a prime must be larger than 1, and must have two different divisors. The number 1 has only one divisor. So 1 is not prime.
:::

## A method: is the number prime?

::: example ex:prm-method-test (Is 221 prime?)
Decide whether 221 is prime.

Step 1. Find the primes $p$ with $p \times p \le 221$. Since $13 \times 13 = 169$ and $17 \times 17 = 289$, they are 2, 3, 5, 7, 11 and 13.

Step 2. Try each prime. 221 is odd, so 2 does not divide it. Its digits add to 5, so 3 does not divide it. It does not end in 0 or 5, so 5 does not divide it. Division gives a remainder for 7 and for 11.

Step 3. Try 13: $221 \div 13 = 17$, with no remainder.

Step 4. So $221 = 13 \times 17$, and 221 is composite.
:::

::: pitfall pit:prm-odd (Odd is not the same as prime)
Many odd numbers are composite: 9, 15, 21, 25, 27, 33, 35, 39, 45, 49, 51 and more. Do not call a number prime because it is odd, or because it is not in the times tables. Use the test of @prop:prm-test.
:::

::: check chk:prm-primes-again
1. Which primes must you try to test 143? Is 143 prime?
2. Is 127 prime? Give a reason.
3. Explain why you can stop at 7 when you test the numbers up to 100.
4. Give three composite numbers between 50 and 60 that are odd.
:::
