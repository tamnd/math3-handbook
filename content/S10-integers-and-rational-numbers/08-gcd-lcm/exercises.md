---
title: Exercises
---

::: exercise exr:gcl-lists {level=1}
List the common divisors, and find the greatest common divisor.

1. 16 and 24.
2. 20 and 45.
3. 14 and 15.
:::

::: exercise exr:gcl-coprime {level=1}
Which pairs are coprime?

1. 9 and 16.
2. 12 and 27.
3. 17 and 51.
4. 25 and 36.
:::

::: exercise exr:gcl-simplify {level=1}
Put each fraction in simplest form.

1. $\tfrac{18}{24}$.
2. $\tfrac{35}{49}$.
3. $\tfrac{48}{72}$.
:::

::: exercise exr:gcl-multiples {level=1}
Find the least common multiple.

1. 3 and 5.
2. 6 and 9.
3. 10 and 15.
4. 8 and 16.
:::

::: exercise exr:gcl-add {level=1}
Use the least common denominator.

1. $\tfrac{1}{6} + \tfrac{3}{8}$.
2. $\tfrac{5}{6} - \tfrac{3}{10}$.
:::

::: exercise exr:gcl-primes {level=1}
Let $a = 2^3 \times 3 \times 5^2$ and $b = 2^2 \times 3^3 \times 5$. Find $\gcd(a, b)$ and $\operatorname{lcm}(a, b)$, as products of primes and as numbers.
:::

::: exercise exr:gcl-subtract {level=1}
Use subtraction, as in @prop:gcl-subtract, to find $\gcd(56, 21)$.
:::

::: exercise exr:gcl-tiles {level=2}
A floor is 360 cm by 504 cm. It is covered with equal square tiles, with no cutting. Find the side of the largest possible tile, and the number of these tiles.
:::

::: exercise exr:gcl-bags {level=2}
Ana has 48 pencils and 60 erasers. She puts them all into bags, so that every bag has the same things in it. What is the largest number of bags that she can make? What is in each bag?
:::

::: exercise exr:gcl-gears {level=2}
Two gears touch. One has 12 teeth and the other has 18 teeth. A mark is on a tooth of each gear, and the two marks touch now. How many turns must each gear make before the marks touch again?
:::

::: exercise exr:gcl-lights {level=2}
Three lights flash every 6, 8 and 10 seconds. They flash together now. After how many seconds do they next flash together?
:::

::: exercise exr:gcl-product {level=2}
The greatest common divisor of $a$ and $b$ is 6, and their least common multiple is 180. One number is 36. Find the other number, and check your answer.
:::

::: exercise exr:gcl-euclid {level=2}
Use Euclid's method with remainders.

1. $\gcd(1001, 165)$.
2. $\gcd(299, 247)$.
:::

::: exercise exr:gcl-hard-fraction {level=2}
Put $\tfrac{323}{391}$ in simplest form. Use Euclid's method to find the greatest common divisor.
:::

::: exercise exr:gcl-true-false {level=2}
True or false? Give a reason or an example.

1. $\gcd(a, b)$ is never larger than the smaller of $a$ and $b$.
2. $\operatorname{lcm}(a, b)$ is always $a \times b$.
3. If $a$ and $b$ are both even, they are not coprime.
4. Two primes are always coprime.
:::

::: exercise exr:gcl-consecutive {level=2}
Use @prop:gcl-subtract to show that two whole numbers next to each other, such as 20 and 21, are always coprime. What is $\operatorname{lcm}(20, 21)$?
:::

::: exercise exr:gcl-errors {level=2}
Each line has a mistake. Find it, and correct it.

1. $\gcd(12, 18) = 2^2 \times 3^2 = 36$.
2. $\operatorname{lcm}(4, 10) = 40$.
3. Euclid's method gives $30 = 2 \times 12 + 6$ and $12 = 2 \times 6 + 0$, so $\gcd(30, 12) = 0$.
:::

::: exercise exr:gcl-golden {level=3}
1. Use Euclid's method to cut a rectangle of 13 by 8 into squares, as in @fig:gcl-squares. List the sides of the squares.
2. Explain why the side of the last square is $\gcd(13, 8)$.
3. Cut a rectangle of 21 by 13 in the same way. What do you notice about the sides of the squares?
:::

::: exercise exr:gcl-three {level=3}
For three numbers, $\gcd(a, b, c)$ is the largest number that divides all three, and $\operatorname{lcm}(a, b, c)$ is the smallest number larger than 0 that all three divide. Is $\gcd(a, b, c) \times \operatorname{lcm}(a, b, c) = a \times b \times c$? Test it with 2, 4 and 6, and explain with exponents.
:::

::: exercise exr:gcl-big-lcm {level=3}
Find $\operatorname{lcm}(391, 493)$ without listing multiples and without finding the prime factorizations first.
:::

## Talk about it

- In each story, decide whether you need a common divisor or a common multiple: tiles on a floor, buses that leave together, bags with equal contents, gears. What question helps you decide?
- Which way to find $\gcd(a, b)$ do you like best: lists, prime factors or Euclid's method? Which is fastest for large numbers?
- Teach a friend why $\gcd(a, b) = \gcd(a - b, b)$, with the rectangle of @fig:gcl-squares.
- Small project: find two buses, trains or lights near you that come at regular times. Find when they come together, and check it with a clock.
