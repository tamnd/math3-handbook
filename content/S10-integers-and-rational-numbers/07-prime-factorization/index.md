---
title: Every number is a product of primes
---

Ana and Ben each split the number 360 into smaller factors. Ana starts with $360 = 36 \times 10$. Ben starts with $360 = 8 \times 45$. They go on splitting each factor into two smaller factors, until no factor can be split. Their two pictures look different, as in @fig:prm-opening. But at the ends of both pictures are the same numbers: three 2s, two 3s and one 5. Is this luck? Would a third person, with a third way of splitting, get the same numbers again?

::: figure fig:prm-opening {fig=s10-prm-opening width=0.9}
Two ways to split 360. Ana's tree starts with $36 \times 10$, and Ben's tree starts with $8 \times 45$. Both end with the primes 2, 2, 2, 3, 3 and 5.
:::

The answer is yes, and it is one of the most important facts about whole numbers. Every whole number larger than 1 is a product of primes in only one way. The primes are the building blocks of the whole numbers, as atoms are the building blocks of matter. This chapter recalls the primes, shows how to split a number into primes, explains why the result is always the same, and uses the result to find all the divisors of a number.

::: note {for=teachers}
This chapter is about whole numbers, not about negative numbers. It prepares Chapter 8, where the greatest common divisor and the least common multiple come from prime factorizations, and Chapter 9, where fractions are put in simplest form. The test for primes, "try the primes $p$ with $p \times p \le n$", has a short reason, and learners should see it. The uniqueness of the prime factorization is stated and used. The chapter proves it from one fact about primes that it states without proof, and it shows a small world of numbers where uniqueness fails. This makes clear that uniqueness is a fact to prove, not an obvious truth. Common errors are to call 1 a prime, to call every odd number a prime, and to stop a factor tree at a number such as 9 or 15.
:::

## Goals

After this chapter you can:

- decide whether a number is prime by trying the primes $p$ with $p \times p$ not larger than the number;
- find the prime factorization of a number with a factor tree or by dividing by the smallest prime again and again;
- write repeated prime factors as powers, as in $360 = 2^3 \times 3^2 \times 5$;
- explain why the prime factorization of a number is the same for every factor tree, and give a world of numbers where this fails;
- find all the divisors of a number, count them, and decide whether a number is a square, from its prime factorization.

## Before you start

You need the multiplication and division of whole numbers, and the words factor, divisor, multiple, prime number and composite number, from the earlier books. In this chapter, "number" means a whole number, unless the text says otherwise.
