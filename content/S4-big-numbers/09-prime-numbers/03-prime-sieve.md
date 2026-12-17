---
title: The sieve of Eratosthenes
---

Testing one number at a time takes long. There is a faster way to find all the primes up to 100. It is called the sieve of Eratosthenes. A sieve is a kitchen tool with small holes: the flour falls through, and the lumps stay in it. In this sieve, the composite numbers fall out, and the primes stay.

## The sieve up to 30

Start with a small sieve, on the numbers 1 to 30. @fig:prime-sieve-steps shows the steps.

::: figure fig:prime-sieve-steps {fig=s4-prime-sieve-steps width=1}
The sieve on the numbers 1 to 30. (a) Cross out 1, ring 2, and cross out the other multiples of 2. (b) Ring 3 and cross out its multiples. (c) Ring 5 and cross out 25. (d) The numbers that are left are the primes.
:::

1. Cross out 1, because it is not prime.
2. The first number that is left is 2. Ring it: it is prime. Then cross out every second number after it: 4, 6, 8 and so on. These are the multiples of 2, and they are not prime.
3. The next number that is left is 3. Ring it. Cross out every third number after it: 6, 9, 12 and so on. Some of them are crossed out already, such as 6 and 12.
4. The next number that is left is 5, because 4 is crossed out. Ring it, and cross out its multiples. Only 25 is new.
5. The next number that is left is 7. Its first new multiple is $7 \times 7 = 49$, which is past 30. So you can stop. All the numbers that are left are prime.

The primes up to 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29. There are ten of them.

Why does each ringed number have to be prime? When you reach it, it is not crossed out. So it is not a multiple of any smaller number that is left. It has no factor between 1 and itself, and so it is prime.

## The sieve up to 100

Draw a hundred square and do the same. Cross out 1. Then cross out the multiples of 2, of 3, of 5 and of 7. @fig:prime-sieve shows the result.

::: figure fig:prime-sieve {fig=s4-prime-sieve width=0.8}
The sieve of Eratosthenes on the numbers 1 to 100. The 25 primes are tinted, and the other numbers are crossed out.
:::

There are 25 primes up to 100:

$$
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97.
$$

Look at the columns of the square. After the first row, the primes stand only in the columns of 1, 3, 7 and 9. The other columns hold even numbers or multiples of 5.

## Why we can stop after 7

Why is it enough to cross out the multiples of 2, 3, 5 and 7? What about the multiples of 11 or 13? Look at @fig:prime-square-10.

::: figure fig:prime-square-10 {fig=s4-prime-square-10 width=1}
(a) The 91 tiles of $7 \times 13$: the short side is 7. (b) A square of 10 by 10 has 100 tiles. A square of 11 by 11, dashed, has 121 tiles, more than 100.
:::

::: proposition prop:prime-stop-at-7 (Stop after 7)
Every composite number up to 100 is a multiple of 2, 3, 5 or 7.
:::

::: proof (Why it works)
Take a composite number up to 100. Its tiles make a rectangle with 2 rows or more. Look at the short side of the rectangle. If both sides were 11 or more, the rectangle would have at least $11 \times 11 = 121$ tiles, as in @fig:prime-square-10 (b). That is more than 100. So the short side is 10 or less, and it is at least 2. The number is a multiple of this short side. If the short side is 2, 3, 5 or 7, we are done. For example, 91 makes 7 rows of 13, so it is a multiple of 7. If it is 4, 6, 8 or 10, the short side is 2 times a number, so the whole number is a multiple of 2. For example, $4 \times 13 = 2 \times 2 \times 13$. If the short side is 9, the number is a multiple of 3 in the same way. So the number is a multiple of 2, 3, 5 or 7, and the sieve crosses it out.
:::

::: example ex:prime-91 (Is 91 prime?)
Many people think that 91 is prime. Is it?

*Answer.* 91 is odd, so 2 is not a factor. $91 \div 3 = 30$ remainder 1, so 3 is not a factor. It does not end in 0 or 5, so 5 is not a factor. But $91 \div 7 = 13$, with no remainder. So $91 = 7 \times 13$, and 91 is composite. The sieve crossed it out as a multiple of 7.
:::

::: pitfall pit:prime-cross-too-early (Do not cross out the ringed number)
When Lan crosses out the multiples of 3, she crosses out 3 as well. But 3 is prime. When you cross out the multiples of a prime, start with 2 times the prime, not with the prime itself.
:::

::: check chk:prime-sieve
1. Write the primes between 30 and 50.
2. Is 77 prime? Which step of the sieve crosses it out?
3. Is 97 a multiple of 2, 3, 5 or 7? What does that tell you?
:::
