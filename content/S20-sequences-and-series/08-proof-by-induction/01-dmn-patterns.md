---
title: "Patterns that fail"
---

A pattern that holds in many cases invites a guess: it holds in all cases. Chapter 1 showed that the first terms of a sequence never fix the rule (@pit:npt-few-terms). Here are two famous patterns that hold for a long time and then fail.

## Forty primes in a row

Put $n = 0, 1, 2, \dots$ into the expression $p(n) = n^2 + n + 41$:
$$ 41,\ 43,\ 47,\ 53,\ 61,\ 71,\ 83,\ 97,\ 113,\ 131,\ \dots $$
Each of these numbers is a [[prime-number|prime number]]. In a letter of 1772, Euler wrote the same numbers as $41 - x + x^2$ and remarked that it gives a prime for each $x$ from 0 to 40 [@euler1772]. In our form, $p(n)$ is prime for every $n$ from 0 to 39. That is 40 primes in a row. Does it give a prime for every $n$?

::: proposition prop:dmn-forty (The prime pattern fails at 40)
The number $p(40) = 40^2 + 40 + 41$ is not prime.
:::

::: proof
Add the last two terms: $40^2 + 40 + 41 = 40^2 + 81 = 40^2 + 2 \cdot 40 + 1 = (40 + 1)^2 = 41^2$. So $p(40) = 1681 = 41 \cdot 41$, which is not prime.
:::

@fig:dmn-euler shows the values for $n = 0$ to $49$. The first 40 are prime. After that, the pattern breaks more and more often: $p(41) = 41 \cdot 43$ is not prime, and neither are $p(44)$ and $p(49)$. A table of 40 lines gives no proof at all, because the forty-first line is a [[counterexample]].

::: figure fig:dmn-euler {fig=s20-dmn-euler width=0.85}
The values of $n^2 + n + 41$ for $n = 0$ to $49$, one square for each $n$. A light square is a prime and a dark square is not. The first 40 squares are light. The squares for $n = 40, 41, 44$ and $49$ are dark.
:::

## The numbers of Fermat

The numbers $2^1 + 1$, $2^2 + 1$, $2^4 + 1$, $2^8 + 1$, $2^{16} + 1$, with powers of 2 as exponents, are
$$ 3,\ 5,\ 17,\ 257,\ 65\,537. $$
All five are prime. Fermat guessed that every number $2^{2^k} + 1$ is prime, and Euler later found the factor 641 of the next one, $2^{32} + 1$ [@oconnor2018p; @euler1738]. Euler's paper does not say how he found the factor. A check is not hard once you know it.

::: proposition prop:dmn-641 (Euler's factor)
The number $2^{32} + 1 = 4\,294\,967\,297$ is divisible by 641.
:::

::: proof
The number 641 has two forms: $641 = 5 \cdot 2^7 + 1 = 640 + 1$ and $641 = 5^4 + 2^4$. From the second form, $2^4 = 641 - 5^4$. So
$$ 2^{32} = 2^4 \cdot 2^{28} = 641 \cdot 2^{28} - 5^4 \cdot 2^{28} = 641 \cdot 2^{28} - (5 \cdot 2^7)^4 = 641 \cdot 2^{28} - 640^4. $$
Then $2^{32} + 1 = 641 \cdot 2^{28} - (640^4 - 1)$. By the factors of a difference of squares, $640^4 - 1 = (640^2 - 1)(640^2 + 1) = 639 \cdot 641 \cdot (640^2 + 1)$. Both parts are multiples of 641, so their difference $2^{32} + 1$ is a multiple of 641 too.
:::

The other factor is $6\,700\,417$, and $641 \cdot 6\,700\,417 = 4\,294\,967\,297$. Five cases agreed, and the sixth case broke the guess.

## A table is not a proof

Now look at a pattern that does not fail. The sums of the first odd numbers are
$$ 1 = 1^2,\quad 1 + 3 = 2^2,\quad 1 + 3 + 5 = 3^2,\quad 1 + 3 + 5 + 7 = 4^2. $$
Chapter 3 proved that the sum of the first $n$ odd numbers is $n^2$ (@prop:gau-odd), with a picture and with the formula of an arithmetic series. A table of a million lines would not prove it. The circles of @fig:npt-circles in Chapter 1 fail at the sixth line, the numbers of Fermat at the sixth, and the primes of Euler at the forty-first. No table tells us that the next line agrees.

A proof must deal with all whole numbers in finitely many steps. The next section gives a method for many statements of the form "for every whole number $n$".

::: check chk:dmn-patterns
1. Compute $p(n) = n^2 + n + 41$ for $n = 10$ and $n = 11$.
2. Show that $p(41)$ is divisible by 41.
3. Compute $2^{2^k} + 1$ for $k = 0, 1, 2, 3$.
4. Lan says: "$n^2 - n + 11$ is prime for every whole number $n \ge 1$." Find a counterexample.
:::
