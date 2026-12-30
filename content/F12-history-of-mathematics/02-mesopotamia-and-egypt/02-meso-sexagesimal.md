---
title: Numbers in base sixty
---

The Old Babylonian scribes wrote the digits from 1 to 59 with two signs: a vertical wedge for the units and an angular hook for the tens [@hoyrup2017, p. 14]. A number is a row of such digits, and each place is worth sixty times the place to its right.

::: definition def:meso-sexagesimal (Sexagesimal place-value notation) {lean="none: a way of writing numbers, not a statement"}
In **sexagesimal place-value notation** we write $d_k, \dots, d_0; e_1, \dots, e_m$, with digits that are integers from 0 to 59, for the number $\sum_{i=0}^{k} d_i 60^i + \sum_{j=1}^{m} e_j 60^{-j}$. The semicolon follows the units place, and commas separate the places.
:::

So $1;24,51,10 = 1 + 24/60 + 51/60^2 + 10/60^3$ and $14,30 = 870$. The semicolon and the commas are ours. A tablet shows no end of the whole part, so the digits 45 may mean $45$, $45/60$ or $45 \cdot 60$ [@hoyrup2017, p. 14]. Robson adds that the system cannot show a zero of any kind [@robson2001, p. 174]. When we copy digits with no decision on their size, we separate them by spaces, as in 1 24 51 10. Høyrup writes 45′ for $45/60$ and 14‵30 for $14 \cdot 60 + 30$ (p. 14).

## Reciprocals and regular numbers

Division was not a separate operation for the scribes. To divide 30 by 4 they read in a table that the reciprocal of 4 is 15′, and multiplied 15′ by 30 [@hoyrup2017, p. 20]. A **table of reciprocals** lists numbers $n$ with the digits of $1/n$. The standard Old Babylonian table starts with two thirds and the half of 1, and then gives the reciprocals of the 29 regular numbers from 3 to 1 21 (p. 21). The half is the reciprocal of 2, so the table covers the 30 regular numbers from 2 to 1 21.

::: definition def:meso-regular (Regular number) {lean="none: the theorem below carries the content"}
A positive integer $n$ is a **regular number (base sixty)** if its only prime factors are 2, 3 and 5, that is, $n = 2^a 3^b 5^c$ with integers $a, b, c \ge 0$.
:::

@fig:meso-reciprocals shows the regular numbers up to 60 with the number of places of their reciprocals, which the next theorem gives.

::: theorem thm:meso-regular (Finite reciprocals in base sixty) {lean="none: a short fact of elementary number theory"}
Let $n \ge 1$ be an integer. The number $1/n$ has a finite sexagesimal expansion if and only if $n$ is regular. If $n = 2^a 3^b 5^c$, then the least number of places after the semicolon is
$$ k = \max\left( \lceil a/2 \rceil, b, c \right). $$ {#eq:meso-places}
:::

::: proof
First, $1/n = 0;e_1, \dots, e_j$ for some digits if and only if $60^j/n$ is an integer. If $1/n = 0;e_1, \dots, e_j$, then $60^j/n = e_1 60^{j-1} + \dots + e_j$ is an integer. Conversely, let $M = 60^j/n$ be an integer and $n \ge 2$. Then $M < 60^j$, so $M = e_1 60^{j-1} + \dots + e_j$ with digits $e_i$, and $1/n = 0;e_1, \dots, e_j$. For $n = 1$ take $j = 0$.

Now $60^j = 2^{2j} 3^j 5^j$. Let a prime $p$ other than 2, 3 and 5 divide $n$. If $n$ divided $60^j$, then $p$ would divide 2, 3 or 5 by @thm:euclid-lemma, which is false. So $1/n$ has no finite expansion. If $n = 2^a 3^b 5^c$, then by unique factorization (@thm:fundamental-theorem-arithmetic) $n$ divides $60^j$ if and only if $a \le 2j$, $b \le j$ and $c \le j$. The least such $j$ is the $k$ of @eq:meso-places.
:::

::: figure fig:meso-reciprocals {fig=f12-meso-reciprocals width=0.95}
The 26 regular numbers from 1 to 60. The height of each bar is the number of places of the reciprocal, from @eq:meso-places. The gaps are the numbers with another prime factor.
:::

So there are 26 regular numbers from 1 to 60, but a table that starts at 2 has only 25 of them up to 60.

::: example ex:meso-seven (No finite reciprocal of 7)
By @thm:meso-regular, $1/7$ has no finite expansion. The period comes from one product: $8,34,17 = 30857$ and $7 \cdot 30857 = 215999 = 60^3 - 1$. So $1/7 = 30857/(60^3 - 1) = 0;8,34,17,8,34,17,\dots$, with the block repeated for ever. Høyrup reports that problems with such divisors were built backwards from known results, so the divisions came out exactly (p. 21).
:::

## The method of factors

A regular number outside the table splits into factors that are in it, and $1/(uv) = (1/u)(1/v)$. Robson describes this technique from the tablet Str 366 from Uruk [@robson2001, pp. 193-194].

::: example ex:meso-factors (The reciprocal of 2 05)
We want $1/2\,05$, where $2\,05 = 125$. The table gives $1/5 = 0;12$. Then $2\,05 \cdot 0;12 = 25$, and the table gives $1/25 = 0;2,24$. So $1/2\,05 = 0;12 \cdot 0;2,24 = 1728/60^3 = 0;0,28,48$, since $1728 = 28 \cdot 60 + 48$. The check is a product of integers: $2\,05 \cdot 28\,48 = 125 \cdot 1728 = 1\,00\,00\,00$. Three places agree with @eq:meso-places for $125 = 5^3$.
:::

::: check chk:meso-sexagesimal

1. Write $1;30$ and $0;0,30$ as fractions. Why can the digits 1 30 on a tablet stand for either?
2. Use @eq:meso-places to find the number of places of $1/45$, and then find $1/45$.
3. Find $1/1\,04$ by factors, with $1\,04 = 4 \cdot 16$.
:::
