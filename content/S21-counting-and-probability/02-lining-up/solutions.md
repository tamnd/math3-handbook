---
title: Solutions
---

## Check yourself

::: answer chk:pmn-orders
1. 123, 132, 213, 231, 312, 321.
2. $6! = 720$.
3. The other 5 letters fill the first 5 places in any order, so $5! = 120$ arrangements end with T.
4. There are $4^4 = 256$ strings and $4! = 24$ arrangements, so $256 - 24 = 232$ strings are not arrangements.
:::

::: answer chk:pmn-factorial
1. $7! = 5040$ and $\frac{8!}{6!} = 8 \cdot 7 = 56$.
2. $\frac{(n + 2)!}{n!} = (n + 2)(n + 1)$.
3. Kim has 2 options, the two ends. For each of them, the other 6 people fill the other 6 chairs in $6! = 720$ orders. So there are $2 \cdot 720 = 1440$ orders.
4. The rule $n! = n \cdot (n - 1)!$ for $n = 1$ needs $0! = 1$. Also, a set with no objects has exactly one arrangement, the empty list.
:::

::: answer chk:pmn-some
1. $5 \cdot 4 = 20$.
2. $10 \cdot 9 = 90$, and $10! = 3\,628\,800$.
3. $26 \cdot 25 \cdot 24 = 15\,600$.
4. (a) uses permutations, because the order of the digits matters: there are $10 \cdot 9 \cdot 8 \cdot 7 = 5040$ codes. (b) does not, because a team has no order.
:::

::: answer chk:pmn-repeats
1. LEVEL has two L, two E and one V, so $\frac{5!}{2! \, 2! \, 1!} = 30$.
2. AABBB, ABABB, ABBAB, ABBBA, BAABB, BABAB, BABBA, BBAAB, BBABA, BBBAA. There are 10, and $\frac{5!}{2! \, 3!} = 10$.
3. COFFEE has one C, one O, two F and two E, so $\frac{6!}{2! \, 2!} = 180$.
4. $\frac{7!}{3! \, 2! \, 2!} = \frac{5040}{24} = 210$.
:::

::: answer chk:pmn-circle
1. $5! = 120$.
2. Tie Ann and Ben into one block. The block and the 3 other people are 4 units, and they sit around the table in $3! = 6$ orders. Inside the block there are 2 orders. So there are 12 seatings.
3. There are $5! = 120$ orders around the necklace, and each necklace appears twice, so there are 60 necklaces.
4. With numbered seats, a turn of the table moves each person to a seat with a new number, so the seating changes. Seat 1 has $n$ options, seat 2 has $n - 1$ options, and so on, which gives $n!$.
:::

## Exercises

::: solution exr:pmn-compute
$6! = 720$. $\frac{9!}{7!} = 9 \cdot 8 = 72$. $\frac{12!}{10! \, 2!} = \frac{12 \cdot 11}{2} = 66$.
:::

::: solution exr:pmn-line
$8! = 40\,320$ orders. If the tallest child stands first, the other 7 children stand in $7! = 5040$ orders.
:::

::: solution exr:pmn-podium
$12 \cdot 11 \cdot 10 = 1320$.
:::

::: solution exr:pmn-triangle
The 8 letters of TRIANGLE are all different, so there are $8! = 40\,320$ arrangements. Of these, $7! = 5040$ start with T.
:::

::: solution exr:pmn-statistics
STATISTICS has 10 letters: three S, three T, two I, one A and one C. So there are $\frac{10!}{3! \, 3! \, 2!} = \frac{3\,628\,800}{72} = 50\,400$ arrangements.
:::

::: solution exr:pmn-round
By @thm:pmn-circle there are $7! = 5040$ seatings.
:::

::: solution exr:pmn-shelf
Tie the three books on mathematics into one block. The block and the 4 other books are 5 units, with $5! = 120$ orders. Inside the block the three books have $3! = 6$ orders. So there are $120 \cdot 6 = 720$ orders.
:::

::: solution exr:pmn-apart
The 5 boys stand in $5! = 120$ orders. They make 6 gaps: one before the first boy, four between the boys and one after the last boy. Each girl stands in a different gap. The first girl has 6 gaps, the second 5 and the third 4, so the girls have $6 \cdot 5 \cdot 4 = 120$ options. In all there are $120 \cdot 120 = 14\,400$ orders.
:::

::: solution exr:pmn-even
There are $7 \cdot 6 \cdot 5 \cdot 4 = 840$ numbers. A number is even when its last digit is 2, 4 or 6. Start with the last digit: 3 options. Then the other three places take $6 \cdot 5 \cdot 4 = 120$ permutations of the 6 digits that are left. So $3 \cdot 120 = 360$ numbers are even.
:::

::: solution exr:pmn-solve
$\frac{n!}{(n - 2)!} = n(n - 1)$. We need $n(n - 1) = 56 = 8 \cdot 7$, so $n = 8$. For $n < 8$ the product is less than 56 and for $n > 8$ it is more, so $n = 8$ is the only answer.
:::

::: solution exr:pmn-alternate
Turn each seating so that one man, Tom, sits in the top seat. Then the seats for men and the seats for women are fixed. The other 3 men fill the 3 other seats for men in $3! = 6$ orders, and the 4 women fill the 4 seats for women in $4! = 24$ orders. So there are $6 \cdot 24 = 144$ seatings.
:::

::: solution exr:pmn-rank
The arrangements that start with 1 or with 2 come first: $2 \cdot 4! = 48$ of them. Then come the arrangements that start with 31. Among them, 31245 and 31254 come first, then 31425 and 31452, and then 31524. So 31524 has the place $48 + 2 + 2 + 1 = 53$.
:::

::: hint exr:pmn-zeros
Count the factors 5 in the numbers from 1 to 20. There are more factors 2 than factors 5. For $100!$, remember that 25, 50, 75 and 100 each give two factors 5.
:::

::: solution exr:pmn-zeros
The number of zeros at the end of $n!$ is the number of factors 10. Each factor 10 needs a factor 2 and a factor 5, and $n!$ has more factors 2 than factors 5. So we count the factors 5.

From 1 to 20, the numbers 5, 10, 15 and 20 each have one factor 5. So $20!$ ends with 4 zeros. Indeed $20! = 2\,432\,902\,008\,176\,640\,000$.

From 1 to 100, there are 20 multiples of 5, and the 4 multiples of 25 give one more factor 5 each. So $100!$ ends with $20 + 4 = 24$ zeros.
:::

::: hint exr:pmn-telescope
Show that $k \cdot k! = (k + 1)! - k!$. Then write each term of the sum in this form.
:::

::: solution exr:pmn-telescope
For each $k \ge 1$, $(k + 1)! - k! = (k + 1) \cdot k! - k! = k \cdot k!$. So
$$ 1 \cdot 1! + 2 \cdot 2! + \dots + n \cdot n! = (2! - 1!) + (3! - 2!) + \dots + \bigl((n + 1)! - n!\bigr). $$
Each factorial from $2!$ to $n!$ appears once with $+$ and once with $-$, so the sum is $(n + 1)! - 1! = (n + 1)! - 1$. A proof by induction on $n$ also works.
:::

::: hint exr:pmn-left
Exchange the letters $A$ and $B$ in an arrangement. What happens to the question "is $A$ to the left of $B$"?
:::

::: solution exr:pmn-left
Put the 120 arrangements in pairs: each arrangement and the arrangement with $A$ and $B$ exchanged. In each pair, exactly one arrangement has $A$ to the left of $B$. So the answer is $\frac{120}{2} = 60$.
:::

::: hint exr:pmn-consecutive
Write the product as a quotient of factorials. Then divide by $k!$, and look for a count of words in @sec:pmn-repeats that gives the result.
:::

::: solution exr:pmn-consecutive
By @thm:pmn-some, $n (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}$. So
$$ \frac{n (n - 1) \cdots (n - k + 1)}{k!} = \frac{n!}{k! \, (n - k)!}. $$
By @thm:pmn-repeats, the right side is the number of different arrangements of $k$ letters A and $n - k$ letters B. This count is a whole number, so $k!$ divides the product.
:::
