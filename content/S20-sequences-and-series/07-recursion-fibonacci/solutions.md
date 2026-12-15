---
title: Solutions
---

## Check yourself

::: answer chk:rcs-rules
1. 2, 4, 10, 28, 82.
2. $a_1 = 7$ and $a_{n+1} = a_n + 4$. The explicit formula is $a_n = 4n + 3$.
3. Let $b_n = 3^{n-1} + 1$. Then $b_1 = 1 + 1 = 2 = a_1$. And $3b_n - 2 = 3^n + 3 - 2 = 3^n + 1 = b_{n+1}$, so $(b_n)$ follows the rule. By @prop:rcs-same-start, $a_n = b_n$ for every $n$.
4. $p = \frac{6}{1 - 0.5} = 12$. By @prop:rcs-linear, $a_n = 12 + 8 \cdot 0.5^{n-1}$.
:::

::: answer chk:rcs-rabbits
1. $F_{21} = 4181 + 6765 = 10\,946$ and $F_{22} = 6765 + 10\,946 = 17\,711$.
2. 2, 5, 7, 12, 19, 31.
3. The young pairs in month 10 are the adult pairs of month 9, so there are $A_9 = F_8 = 21$ of them.
4. $F_0 = 0$ and $F_{-1} = 1$. From $F_0 = F_{-1} + F_{-2}$ we get $F_{-2} = -1$, and from $F_{-1} = F_{-2} + F_{-3}$ we get $F_{-3} = 2$.
:::

::: answer chk:rcs-counting
1. $c_6 = F_7 = 13$.
2. Three squares; a square and then a domino; a domino and then a square.
3. $F_{11} = F_7 F_5 + F_6 F_4 = 13 \cdot 5 + 8 \cdot 3 = 65 + 24 = 89$.
4. Two strides of 2 make 4 steps, so 3 strides of 1 are left. The climb has 5 strides, and we choose the 2 places of the long strides among the 5. There are 10 ways.
:::

::: answer chk:rcs-patterns
1. $F_{17} - 1 = 1597 - 1 = 1596$.
2. $F_7 F_8 = 13 \cdot 21 = 273$.
3. 3 does not divide 100, so $F_{100}$ is odd.
4. $F_{11} F_9 - F_{10}^2 = 89 \cdot 34 - 55^2 = 3026 - 3025 = 1 = (-1)^{10}$.
:::

::: answer chk:rcs-golden
1. $\frac{233}{144} \approx 1.6181$. It is above $\phi \approx 1.6180$: the ratios $F_{n+1} / F_n$ with an even $n$ lie above $\phi$.
2. $\left(\frac{1 + \sqrt5}{2}\right)^2 = \frac{1 + 2\sqrt5 + 5}{4} = \frac{6 + 2\sqrt5}{4} = \frac{3 + \sqrt5}{2} = 1 + \frac{1 + \sqrt5}{2}$.
3. $\phi^3 = \phi \cdot \phi^2 = \phi^2 + \phi = 2\phi + 1$, and $\phi^4 = 2\phi^2 + \phi = 3\phi + 2$.
4. $\phi^{20} / \sqrt5 \approx 6765.00003$, so $F_{20} = 6765$.
:::

## Exercises

::: solution exr:rcs-first-terms
(a) 3, 5, 9, 17, 33. (b) 1, 3, 7, 13, 21. (c) $1, \frac12, \frac23, \frac35, \frac58$. The fractions in (c) are $\frac{F_n}{F_{n+1}}$, the inverses of the ratios of @sec:rcs-golden.
:::

::: solution exr:rcs-to-rule
(a) $a_1 = 5$, $a_{n+1} = a_n + 3$, and $a_n = 3n + 2$. (b) $a_1 = 3$, $a_{n+1} = 2a_n$, and $a_n = 3 \cdot 2^{n-1}$. (c) $a_1 = 1$, $a_{n+1} = a_n + 2n + 1$, and $a_n = n^2$, since $(n + 1)^2 = n^2 + 2n + 1$.
:::

::: solution exr:rcs-fib-table
$F_{21}$ to $F_{25}$ are 10 946, 17 711, 28 657, 46 368 and 75 025. The sum is $F_{22} - 1 = 17\,710$.
:::

::: solution exr:rcs-backwards
$F_0 = 0$, $F_{-1} = 1$, $F_{-2} = -1$, $F_{-3} = 2$, $F_{-4} = -3$, $F_{-5} = 5$, $F_{-6} = -8$. So $F_{-n} = F_n$ for odd $n$ and $F_{-n} = -F_n$ for even $n$: $F_{-n} = (-1)^{n+1} F_n$.
:::

::: solution exr:rcs-stairs-five
The first stride is 1 in five ways: 1+1+1+1+1, 1+1+1+2, 1+1+2+1, 1+2+1+1, 1+2+2. The first stride is 2 in three ways: 2+1+1+1, 2+1+2, 2+2+1. All together $5 + 3 = 8 = F_6$.
:::

::: solution exr:rcs-pond-limit
The fixed point is $p = \frac{50}{1 - 0.9} = 500$. By @prop:rcs-linear, $a_n = 500 - 400 \cdot 0.9^{n-1}$, and $a_{10} = 500 - 400 \cdot 0.9^9 \approx 345.0$ litres.
:::

::: solution exr:rcs-lucas
1, 3, 4, 7, 11, 18, 29, 47, 76, 123. For example $L_5 = 11 = F_4 + F_6 = 3 + 8$, and $L_6 = 18 = F_5 + F_7 = 5 + 13$.
:::

::: solution exr:rcs-odd-sum
The sums are 1, 3, 8, 21, so the guess is $F_{2n}$. With $F_0 = 0$, the rule gives $F_{2k} = F_{2k-1} + F_{2k-2}$, so $F_{2k-1} = F_{2k} - F_{2k-2}$. Let $b_k = F_{2k-2}$. Then $F_{2k-1} = b_{k+1} - b_k$, and by @thm:sig-telescope the sum is $b_{n+1} - b_1 = F_{2n} - F_0 = F_{2n}$.
:::

::: solution exr:rcs-even-sum
The sum of all the $F_k$ for $k = 1$ to $2n$ is $F_{2n+2} - 1$ by @prop:rcs-sum. The odd terms give $F_{2n}$ by @exr:rcs-odd-sum. So the even terms give $F_{2n+2} - 1 - F_{2n} = F_{2n+1} - 1$.
:::

::: solution exr:rcs-three
The remainders are 1, 1, 2, 0, 2, 2, 1, 0, and then 1, 1, 2, 0, 2, 2, 1, 0 again. The remainder of $F_{n+2}$ depends only on the remainders of $F_{n+1}$ and $F_n$. The pair at $n = 9$ is $(1, 1)$, as at $n = 1$, so the remainders repeat with period 8 by @prop:rcs-same-start, as in @prop:rcs-parity. In one period, the 0s are at the places 4 and 8. So 3 divides $F_n$ exactly when 4 divides $n$.
:::

::: solution exr:rcs-strings
The counts are 2, 3, 5, 8. A good string of length $n + 2$ starts with 0 or with 10. After a 0, any good string of length $n + 1$ can follow. After 10, any good string of length $n$ can follow. So $s_{n+2} = s_{n+1} + s_n$, with $s_1 = 2 = F_3$ and $s_2 = 3 = F_4$. By @prop:rcs-two-start, $s_n = F_{n+2}$.
:::

::: solution exr:rcs-three-steps
$t_1 = 1$, $t_2 = 2$ and $t_3 = 4$ (1+1+1, 1+2, 2+1, 3). The first stride is 1, 2 or 3, so $t_{n+3} = t_{n+2} + t_{n+1} + t_n$. Then $t_4 = 7$, $t_5 = 13$, $t_6 = 24$ and $t_7 = 44$.
:::

::: solution exr:rcs-dose
After one day, 75 % of $a_n$ is left, and then the next dose comes. So $a_{n+1} = 0.75a_n + 100$. The fixed point is $\frac{100}{0.25} = 400$, and $a_n = 400 - 300 \cdot 0.75^{n-1}$. We need $300 \cdot 0.75^{n-1} < 10$, or $0.75^{n-1} < \frac{1}{30}$. This holds first for $n - 1 = 12$: $a_{12} \approx 387.3$ and $a_{13} \approx 390.5$. So it takes 13 doses.
:::

::: solution exr:rcs-golden-power
$\phi^3 = 2\phi + 1$, $\phi^4 = 3\phi + 2$ and $\phi^5 = 5\phi + 3$. If $\phi^n = F_n\phi + F_{n-1}$, then
$$ \phi^{n+1} = F_n\phi^2 + F_{n-1}\phi = F_n(\phi + 1) + F_{n-1}\phi = (F_n + F_{n-1})\phi + F_n = F_{n+1}\phi + F_n. $$
So $\phi^{10} = 55\phi + 34 \approx 122.992$.
:::

::: solution exr:rcs-puzzle-two
The square has the area 169 and the rectangle has the area $8 \cdot 21 = 168$. Cassini's identity with $n = 7$ gives $F_8 F_6 - F_7^2 = 168 - 169 = -1$. Now the rectangle is smaller than the square, so the pieces overlap along the diagonal, with a thin overlap of area 1.
:::

::: hint exr:rcs-gap
Compute $d_{n+1} = F_{n+1} + F_n - \phi F_{n+1} = (1 - \phi)F_{n+1} + F_n$. Then $1 - \phi = \psi$ and $1 = -\phi\psi$. For the last step, $d_1 = 1 - \phi = \psi$, and use @prop:rcs-same-start.
:::

::: hint exr:rcs-gcd
A number that divides $F_{n+1}$ and $F_n$ also divides their difference $F_{n-1}$. Go down step by step to $F_2 = F_1 = 1$. You can also use Cassini's identity.
:::

::: hint exr:rcs-pell
Look at the first tile: a red square, a blue square or a domino. You get $p_3 = 12$, $p_4 = 29$, $p_5 = 70$ and $p_6 = 169$. As in @sec:rcs-golden, the limit $x$ satisfies $x = 2 + \frac1x$.
:::
