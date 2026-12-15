---
title: Solutions
---

## Check yourself

::: answer chk:mpr-lists
1. 56, 57, 58, 65, 67, 68, 75, 76, 78, 85, 86, 87. There are 12 numbers, 4 groups of 3.
2. HHH, HHT, HTH, HTT, THH, THT, TTH, TTT.
3. Two results, AAA and BBB.
:::

::: answer chk:mpr-product
1. $5 \cdot 4 \cdot 3 = 60$.
2. $10^4 = 10\,000$ codes, and $10 \cdot 9 \cdot 8 \cdot 7 = 5040$ with four different digits.
3. The captain has 25 options, and for each captain the vice captain has 24. So there are $25 \cdot 24 = 600$ ways.
4. After AA and BB the tree stops, and after AB and BA it has two more branches. The number of options at the third game depends on the first two games.
:::

::: answer chk:mpr-addition
1. Each book is of exactly one kind, so there are $6 + 4 + 5 = 15$ ways.
2. Through $B$ there are now $3 \cdot 3 = 9$ routes, and with the 2 direct routes there are 11.
3. The first digit has 9 options, from 1 to 9, and the second digit 9 options, any digit but the first. So there are 81. Also, there are 90 numbers from 10 to 99, and 9 of them have equal digits, so $90 - 9 = 81$.
4. The last digit is 1, 3, 5, 7 or 9: 5 options. The first digit is not 0 and not the last digit: 8 options. The middle digit: 8 options. So there are $5 \cdot 8 \cdot 8 = 320$. Here no cases are needed, because the last digit is never 0.
:::

::: answer chk:mpr-words
1. $3^5 = 243$.
2. $10^6 = 1\,000\,000$ and $26^6 = 308\,915\,776$.
3. $\{\ \}$ gives NN, $\{1\}$ gives YN, $\{2\}$ gives NY, and $\{1, 2\}$ gives YY.
4. $1024 = 2^{10}$, so it has 10 elements.
:::

## Exercises

::: solution exr:mpr-list-coins
There are $6 \cdot 6 = 36$ outcomes. With the red die first: $(1, 4)$, $(2, 3)$, $(3, 2)$, $(4, 1)$.
:::

::: solution exr:mpr-menu
The sauce step has $3 + 1 = 4$ options, so there are $4 \cdot 6 \cdot 4 = 96$ sandwiches.
:::

::: solution exr:mpr-quiz
Each question has 2 options, so there are $2^{10} = 1024$ ways. With a blank, each question has 3 options, and there are $3^{10} = 59\,049$ ways.
:::

::: solution exr:mpr-officers
$12 \cdot 11 \cdot 10 = 1320$.
:::

::: solution exr:mpr-strings-count
(a) $5^4 = 625$. (b) $5 \cdot 4 \cdot 3 \cdot 2 = 120$. (c) The first and the last letters have 2 options each, and the two middle letters 5 options each: $2 \cdot 5 \cdot 5 \cdot 2 = 100$.
:::

::: solution exr:mpr-subsets-count
$2^6 = 64$ subsets. A subset that contains 1 is fixed by its choice of elements among 2 to 6, so there are $2^5 = 32$ of them. A subset with neither 1 nor 2 is a subset of $\{3, 4, 5, 6\}$, so there are $2^4 = 16$.
:::

::: solution exr:mpr-odd-even
With four different digits: $9 \cdot 9 \cdot 8 \cdot 7 = 4536$. Even, with the last digit 0: $9 \cdot 8 \cdot 7 = 504$. Even, with the last digit 2, 4, 6 or 8: the last digit has 4 options, the first 8, then the second 8 and the third 7, so $4 \cdot 8 \cdot 8 \cdot 7 = 1792$. In all $504 + 1792 = 2296$.
:::

::: solution exr:mpr-routes
One way has $4 \cdot 3 + 2 = 14$ routes, so there are $14 \cdot 14 = 196$ round trips. With no road used twice: if the trip there goes through $Q$ (12 routes), the trip back has $3 \cdot 2 + 2 = 8$ routes. If the trip there is direct (2 routes), the trip back has $4 \cdot 3 + 1 = 13$ routes. So there are $12 \cdot 8 + 2 \cdot 13 = 122$ round trips.
:::

::: solution exr:mpr-divisors-count
(a) $4 \cdot 3 \cdot 2 = 24$. (b) $10^6 = 2^6 \cdot 5^6$ has $7 \cdot 7 = 49$ divisors. An odd divisor of 360 has no factor 2, so it is $3^b \cdot 5^c$, and there are $3 \cdot 2 = 6$ of them.
:::

::: solution exr:mpr-flags
The first stripe has 4 options, the second 3 (not the colour of the first), and the third 3 (not the colour of the second). So there are $4 \cdot 3 \cdot 3 = 36$ flags. With three different colours there are $4 \cdot 3 \cdot 2 = 24$.
:::

::: solution exr:mpr-plates-safe
$26^3 \cdot 10^3 = 17\,576\,000$, so it is enough. With 3 letters and 2 digits there are only $1\,757\,600$ plates, so 3 letters need 3 digits. With 3 digits and 2 letters there are $676\,000$ plates, and with 3 letters $17\,576\,000$, so 3 digits need 3 letters.
:::

::: solution exr:mpr-at-least-one
There are $10^5$ strings, and $9^5 = 59\,049$ of them have no 7. Each string either has no 7 or has at least one 7, so $100\,000 - 59\,049 = 40\,951$ strings have at least one 7.
:::

::: hint exr:mpr-palindromes
A palindrome of five digits is fixed by its first three digits.
:::

::: solution exr:mpr-palindromes
A palindrome $abcba$ is fixed by $a$, $b$ and $c$, where $a$ is not 0. So there are $9 \cdot 10 \cdot 10 = 900$. A palindrome $abccba$ of six digits is also fixed by $a$, $b$ and $c$, so there are again 900.
:::

::: hint exr:mpr-dominoes
Write each domino with the smaller number first. Count the dominoes with each smaller number.
:::

::: solution exr:mpr-dominoes
Write a domino as $(a, b)$ with $a \le b$. For $a = 0$, $b$ has 7 options, for $a = 1$ it has 6, and so on, down to 1 option for $a = 6$. Each domino is in exactly one of these cases, so there are $7 + 6 + 5 + 4 + 3 + 2 + 1 = 28$ dominoes.
:::

::: hint exr:mpr-rectangles
A rectangle is fixed by its top and bottom lines and by its left and right lines.
:::

::: solution exr:mpr-rectangles
Choose the top line and the bottom line. As an ordered pair of different lines this gives $6 \cdot 5 = 30$ options, and each pair of lines comes twice, once in each order. So there are 15 pairs of horizontal lines, and in the same way 15 pairs of vertical lines. Each choice of the two pairs gives exactly one rectangle, so there are $15 \cdot 15 = 225$ rectangles.
:::

::: hint exr:mpr-pairs-of-subsets
Look at one element of $A$. Where can it be?
:::

::: solution exr:mpr-pairs-of-subsets
Each element $x$ of $A$ has exactly 3 options: $x$ is in $B$ (and so also in $C$), or $x$ is in $C$ and not in $B$, or $x$ is not in $C$. The choices for the $n$ elements fix $B$ and $C$, and each list of choices gives a pair. So there are $3^n$ pairs. For $n = 1$ the pairs are $(\{\ \}, \{\ \})$, $(\{\ \}, \{1\})$ and $(\{1\}, \{1\})$: there are 3. For $n = 2$ the list has 9 pairs.
:::
