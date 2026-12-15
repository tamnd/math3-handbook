---
title: Numbers with one rectangle
---

Take 12 tiles and make a rectangle. You can make 1 row of 12, 2 rows of 6, or 3 rows of 4. You can also make 4 rows of 3, but that is the rectangle of 3 rows of 4 after a quarter turn, so we count it once. @fig:prime-rect-12 shows the three rectangles.

::: figure fig:prime-rect-12 {fig=s4-prime-rect-12 width=1}
The three rectangles of 12 tiles: 1 row of 12, 2 rows of 6 and 3 rows of 4.
:::

## Rectangles and factors

Each rectangle gives a multiplication: $1 \times 12 = 12$, $2 \times 6 = 12$ and $3 \times 4 = 12$. The number of rows and the number of tiles in a row are factors of 12. Recall from S3 and Chapter 8: a factor of 12 is a whole number that divides 12 with no remainder. Two factors that multiply to 12 make a factor pair, and each factor pair is one rectangle.

So the rectangles show all the factors of 12: 1, 2, 3, 4, 6 and 12. Each rectangle gives two factors, the rows and the length of a row. The tiles show it without any division.

::: example ex:prime-factors-18 (The rectangles of 18)
Find all the rectangles of 18 tiles, and all the factors of 18.

*Answer.* Try 1 row, 2 rows, 3 rows and so on. 1 row of 18 works. 2 rows of 9 work, because $2 \times 9 = 18$. 3 rows of 6 work. 4 rows do not work, because $4 \times 4 = 16$ and $4 \times 5 = 20$. 5 rows do not work either. 6 rows of 3 is 3 rows of 6 after a turn, so we can stop. The rectangles are $1 \times 18$, $2 \times 9$ and $3 \times 6$, and the factors are 1, 2, 3, 6, 9 and 18.
:::

## Only one rectangle

Now do the same for each number from 1 to 12. @fig:prime-table shows all the rectangles.

::: figure fig:prime-table {fig=s4-prime-table width=1}
The rectangles of 1 to 12 tiles. The tinted numbers 2, 3, 5, 7 and 11 make only one rectangle, a single row. The number 1 is a single tile.
:::

Some numbers make two or three rectangles. But 2, 3, 5, 7 and 11 make only one: a single row. These numbers have only two factors, 1 and the number itself. Seven tiles can only be 1 row of 7, so the factors of 7 are 1 and 7.

A **prime number** is a whole number that has exactly two factors: 1 and the number itself. Its tiles make only one rectangle, a single row. So 2, 3, 5, 7 and 11 are prime numbers. We often say "a prime" for short.

A **composite number** is a whole number larger than 1 that has more than two factors. Its tiles make a rectangle with 2 rows or more. So 4, 6, 8, 9, 10 and 12 are composite numbers. A composite number breaks up into a product of two smaller numbers, such as $9 = 3 \times 3$. A prime number does not break up in this way.

::: example ex:prime-sort (Prime or composite?)
Is 13 prime or composite? Is 15?

*Answer.* For 13, try 2 rows, 3 rows, 4 rows, 5 rows and 6 rows. Each time tiles are left over: $13 = 2 \times 6 + 1$, $13 = 3 \times 4 + 1$, and so on. Then 7 rows of 2 need 14 tiles, which is too many. So with 7 rows or more, each row has 1 tile, and that is the long row after a turn. So 13 makes only 1 row of 13, and its factors are 1 and 13. It is prime. For 15, 3 rows of 5 work, because $3 \times 5 = 15$. So 15 has the factors 1, 3, 5 and 15. It is composite.
:::

## What about 1?

One tile makes one rectangle too: a single square. So is 1 a prime? No. The number 1 has only one factor, the number 1 itself. A prime must have exactly two factors, two different numbers, and 1 does not have them. So 1 is not prime, and it is not composite either. It is in a class of its own.

::: pitfall pit:prime-one (1 is not a prime)
Kim says that 1 is prime, because it has no factors except 1 and itself. But for 1, "1 and itself" is the same number, so 1 has only one factor. A prime has exactly two different factors. The smallest prime is 2.
:::

So every whole number larger than 1 is either prime or composite. It makes one rectangle, or it makes more.

::: check chk:prime-rectangles
1. Draw all the rectangles of 10 tiles. Write the factors of 10.
2. Which of these numbers are prime: 4, 5, 9, 11?
3. Why is 1 not a prime number?
:::
