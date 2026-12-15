---
title: Only one way
---

Ana's tree and Ben's tree of 360 in @fig:prm-opening split the number in different ways. But both end with the same primes. Try a third way: $360 = 2 \times 180 = 2 \times 12 \times 15 = 2 \times (2 \times 2 \times 3) \times (3 \times 5)$. Again the primes are 2, 2, 2, 3, 3 and 5. Is this always so? The proof uses one fact about primes. We state it here and check it on examples. A full proof comes in a later book.

::: proposition prop:prm-euclid (A prime that divides a product)
If a prime $p$ divides a product $a \times b$ of whole numbers, then $p$ divides $a$ or $p$ divides $b$.
:::

For example, 3 divides $4 \times 15 = 60$, and 3 divides 15. And 7 divides $6 \times 14 = 84$, and 7 divides 14. For a number that is not prime, the fact can fail: 6 divides $4 \times 9 = 36$, but 6 does not divide 4 and does not divide 9.

::: theorem thm:prm-fundamental (The fundamental theorem of arithmetic)
Every whole number larger than 1 is a product of primes in only one way, if we do not count the order of the factors.
:::

@prop:prm-tree-ends shows that there is at least one way. The hard part is "only one way", and @prop:prm-euclid gives it.

::: proof
Suppose that a number has two lists of primes, each with that number as its product. Take a prime $p$ from the first list. It divides the number, so it divides the product of the second list. Use @prop:prm-euclid again and again: $p$ divides one of the primes of the second list. A prime has no divisors except 1 and itself, so that prime is $p$. Cross out $p$ once in each list. The two shorter lists still have equal products. Repeat until the first list is empty. Then the product of the second list is 1, so the second list is empty too. So the two lists had the same primes, the same number of times.
:::

## A world where it fails

Is the theorem obvious? Look at a world with fewer numbers. Take only the numbers 1, 4, 7, 10, 13, 16, ..., the numbers that are one more than a multiple of 3. The product of two such numbers is again such a number: for example, $4 \times 7 = 28$. Call a number in this world a "world prime" if it is larger than 1 and is not a product of two smaller numbers of the world. Then 4, 10 and 25 are world primes. No two numbers of the world, both larger than 1, multiply to 4, 10 or 25. @fig:prm-world shows the start of the world.

::: figure fig:prm-world {fig=s10-prm-world width=0.85}
In the world 1, 4, 7, 10, 13, ..., the circled numbers cannot be split. The number 100 splits as $4 \times 25$ and as $10 \times 10$: two different products of world primes.
:::

Now look at 100. It is in the world, because $100 = 3 \times 33 + 1$. And $100 = 4 \times 25 = 10 \times 10$. These are two different ways to write 100 as a product of world primes, as in @fig:prm-world. So in this world, the theorem fails. The world prime 10 divides $4 \times 25$ in the world, but 10 divides neither 4 nor 25. So @prop:prm-euclid fails in this world too. The theorem is true for the whole numbers because of a property that this world does not have.

::: example ex:prm-one-way (Using only one way)
1. $2^4 \times 3$ and $3^2 \times 5$ are different numbers, because they have different prime factorizations. Check: 48 and 45.
2. No power of 3 is even. If 2 divided $3^5$, then the prime factorization of $3^5$ would have a 2 in it. But its only prime factorization is $3 \times 3 \times 3 \times 3 \times 3$.
3. 7 does not divide $2^{10}$, because 7 is not in the prime factorization $2^{10}$.
4. $15$ divides $2 \times 3^2 \times 5$, because $3 \times 5$ is part of the factorization. The quotient is $2 \times 3 = 6$.
:::

::: example ex:prm-one-way-non (A non-example: why 1 is not a prime)
Suppose that we called 1 a prime. Then $6 = 2 \times 3 = 1 \times 2 \times 3 = 1 \times 1 \times 2 \times 3$, and 6 would have many prime factorizations. The theorem would fail. This is one good reason not to call 1 a prime.
:::

## A method: does one number divide another?

::: example ex:prm-method-divide (Does 30 divide this number?)
Decide whether 30 divides $n = 2^3 \times 3^2 \times 7$.

Step 1. Find the prime factorization of 30: $30 = 2 \times 3 \times 5$.

Step 2. Look for each prime of 30 in the factorization of $n$. The primes 2 and 3 are there, but 5 is not.

Step 3. If 30 divided $n$, then $n = 30 \times m$, and the factorization of $n$ would contain a 5. By @thm:prm-fundamental, it does not.

Step 4. So 30 does not divide $n$. Check: $n = 504$, and $504 \div 30 = 16.8$, not a whole number.
:::

::: pitfall pit:prm-order (The order does not make a new factorization)
$2 \times 3 \times 2$ and $2^2 \times 3$ are the same factorization of 12, in a different order. "Only one way" means the same primes, each the same number of times. It does not mean the same order or the same tree.
:::

::: check chk:prm-only-one-way
1. Write 180 as a product of primes in two different trees. Check that the primes are the same.
2. Can $2^5 \times 3$ be equal to $2^3 \times 7$? Explain without multiplying.
3. Does 14 divide $2^2 \times 5 \times 7$? Does 21 divide it?
4. In the world 1, 4, 7, 10, ..., is 16 a world prime? Is 28?
:::
