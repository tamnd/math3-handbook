---
title: Factor trees
---

Split 84 into two factors: $84 = 4 \times 21$. Neither factor is prime, so split them again: $4 = 2 \times 2$ and $21 = 3 \times 7$. Now every factor is prime, and $84 = 2 \times 2 \times 3 \times 7$. A picture of these splits looks like a tree upside down, with 84 at the top and the primes at the ends of the branches.

::: definition def:prm-factor-tree (Factor tree) {lean="none: a school diagram; the Lean layer uses the list of prime factors, Nat.primeFactorsList"}
A **factor tree** of a whole number larger than 1 is a diagram that splits the number into two factors, both larger than 1. Each factor that is not prime is split in the same way, until every end of a branch is a prime.
:::

::: definition def:prm-factorization (Prime factorization) {lean="none: the school form of Nat.primeFactorsList, with the primes in order and repeated primes as powers"}
The **prime factorization** of a whole number larger than 1 is the number written as a product of primes. We write the primes in order from the smallest, and we write a repeated prime as a [[power-of-number>|power]]: $2 \times 2 \times 2 = 2^3$.
:::

Read $2^3$ as "2 to the power 3" or "2 cubed". It means $2 \times 2 \times 2 = 8$. In the same way, $3^2 = 3 \times 3 = 9$ is "3 squared". Chapter 10 has more about powers. With powers, the two trees of @fig:prm-opening both give
$$360 = 2 \times 2 \times 2 \times 3 \times 3 \times 5 = 2^3 \times 3^2 \times 5.$$
A prime is its own prime factorization: the prime factorization of 97 is 97.

::: proposition prop:prm-tree-ends (Every factor tree ends)
Every whole number larger than 1 is a product of primes. Every factor tree of the number stops, and the ends of its branches are primes.
:::

::: proof
When we split a number $m$ as $a \times b$ with $a$ and $b$ larger than 1, both factors are smaller than $m$. For example, $b$ is at least 2, so $a$ is at most half of $m$. So the numbers get smaller at each step down a branch. Whole numbers larger than 1 cannot get smaller for ever. So each branch stops. A branch stops only at a number that cannot be split, and that number is a prime. The product of all the ends is the number at the top, because each split keeps the product.
:::

## Dividing by the smallest prime

A tree is not the only way. You can also divide by the smallest prime that divides the number, again and again, until you reach 1. @fig:prm-ladder shows this for 360. The primes on the left side are the prime factorization, already in order.

::: figure fig:prm-ladder {fig=s10-prm-ladder width=0.35}
Divide by the smallest prime again and again: $360 \div 2 = 180$, $180 \div 2 = 90$, $90 \div 2 = 45$, $45 \div 3 = 15$, $15 \div 3 = 5$ and $5 \div 5 = 1$. So $360 = 2^3 \times 3^2 \times 5$.
:::

::: example ex:prm-factorization (Prime factorizations)
1. $60 = 2 \times 30 = 2 \times 2 \times 15 = 2^2 \times 3 \times 5$.
2. $84 = 2^2 \times 3 \times 7$.
3. $500 = 5 \times 100 = 5 \times 4 \times 25 = 2^2 \times 5^3$.
4. $64 = 2^6$.
5. $97 = 97$, because 97 is prime.
:::

::: example ex:prm-factorization-non (A non-example)
Mia writes $360 = 4 \times 9 \times 10$. This is a product with the value 360. But 4, 9 and 10 are not primes, so it is not the prime factorization. Each factor must be split until only primes are left: $4 = 2^2$, $9 = 3^2$ and $10 = 2 \times 5$.
:::

## A method for any number

::: example ex:prm-method-factor (The prime factorization of 756)
Find the prime factorization of 756.

Step 1. Divide by 2 while you can: $756 \div 2 = 378$, $378 \div 2 = 189$. The number 189 is odd.

Step 2. Divide by 3 while you can: $189 \div 3 = 63$, $63 \div 3 = 21$, $21 \div 3 = 7$.

Step 3. The number 7 is prime. Stop.

Step 4. Collect the primes: two 2s, three 3s and one 7. So $756 = 2^2 \times 3^3 \times 7$.

Step 5. Check by multiplying back: $4 \times 27 = 108$ and $108 \times 7 = 756$.
:::

::: pitfall pit:prm-stop-early (Do not stop at a composite number)
A factor tree that ends at 9, or 15, or 51 is not finished. Look at every end of every branch, and ask whether it is prime. Then multiply the primes back, to check that their product is the number at the top.
:::

::: check chk:prm-factor-trees
1. Draw a factor tree of 72, and write the prime factorization of 72 with powers.
2. Find the prime factorization of 210 and of 243.
3. Find the number with the prime factorization $2^3 \times 5^2$.
4. Ben's tree of 90 ends with 2, 5 and 9. What is wrong? Correct it.
:::
