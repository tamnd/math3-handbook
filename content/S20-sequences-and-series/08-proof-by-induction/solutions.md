---
title: Solutions
---

## Check yourself

::: answer chk:dmn-patterns
1. $p(10) = 151$ and $p(11) = 173$. Both are prime.
2. $p(41) = 41^2 + 41 + 41 = 41(41 + 2) = 41 \cdot 43$.
3. $3, 5, 17, 257$.
4. For $n = 11$, $11^2 - 11 + 11 = 121 = 11^2$, which is not prime.
:::

::: answer chk:dmn-principle
1. $P(1)$ is true, and $P(n)$ implies $P(n + 1)$ for every $n \ge 1$.
2. $P(1)$: $2 = 1 \cdot 2$. $P(n)$: $2 + 4 + \dots + 2n = n(n + 1)$. $P(n + 1)$: $2 + 4 + \dots + 2n + 2(n + 1) = (n + 1)(n + 2)$.
3. The base case is $2 = 2$. In the step, the left side of $P(n + 1)$ is $n(n + 1) + 2(n + 1) = (n + 1)(n + 2)$ by the induction hypothesis.
4. Dominoes 1 to 500 fall. Domino 501 and the ones after it stand.
:::

::: answer chk:dmn-sums
1. Base case: $2 = 2^2 - 2$. Step: $2 + \dots + 2^n + 2^{n + 1} = 2^{n + 1} - 2 + 2^{n + 1} = 2^{n + 2} - 2$.
2. $(n + 1)(n + 2)$.
3. $\frac12 + \frac16 + \frac1{12} = \frac34$, and $\frac{3}{3 + 1} = \frac34$.
4. $M_1, \dots, M_5 = 1, 3, 7, 15, 31$, and $2^5 - 1 = 31$.
:::

::: answer chk:dmn-divisibility
1. Base case: $3 - 1 = 2$. Step: $3^{n + 1} - 1 = 3(3^n - 1) + 2$, the sum of two even numbers.
2. $(n + 1)^3 - (n + 1) = (n^3 - n) + 3n(n + 1)$. The second part is divisible by 3, and also by 6, since $n(n + 1)$ is even.
3. It is true for $n = 1, 4, 5, 6$ and false for $n = 2, 3$ ($9 = 9$ and $27 < 28$). A proof would start at $m = 4$.
4. $m = 7$: $1 \cdot 2 \cdots 6 = 720 < 729 = 3^6$, but $1 \cdot 2 \cdots 7 = 5040 > 2187 = 3^7$.
:::

::: answer chk:dmn-pitfalls
1. If $n = n + 1$, add 1 to both sides: $n + 1 = n + 2$, which is $P(n + 1)$. But $P(1)$ says $1 = 2$, so there is no base case.
2. For $n \ge 2$, when the group of $n + 1 \ge 3$ horses has a horse in the middle.
3. $84 = 4 \cdot 21$, $4 = 2 \cdot 2$, $21 = 3 \cdot 7$, so $84 = 2 \cdot 2 \cdot 3 \cdot 7$.
4. $\varphi^3 = \varphi^2 + \varphi = 2\varphi + 1$ and $\varphi^4 = 2\varphi^2 + \varphi = 3\varphi + 2$.
:::

## Exercises

::: solution exr:dmn-write
(a) $P(1)$: $1 = 1 \cdot 1$. $P(n + 1)$: $1 + 5 + \dots + (4n - 3) + (4n + 1) = (n + 1)(2n + 1)$. (b) $P(1)$: 6 is divisible by 6. $P(n + 1)$: $7^{n + 1} - 1$ is divisible by 6. (c) $P(1)$: $3 \ge 3$. $P(n + 1)$: $3^{n + 1} \ge 2n + 3$.
:::

::: solution exr:dmn-three-step
Base case: $1 = \frac{1 \cdot 2}{2}$. Step: $\frac{n(3n - 1)}{2} + (3n + 1) = \frac{3n^2 + 5n + 2}{2} = \frac{(n + 1)(3n + 2)}{2}$, which is the formula for $n + 1$.
:::

::: solution exr:dmn-product
$2 \cdot \frac32 \cdot \frac43 = 4$. Guess: the product of $n$ factors is $n + 1$. Base case: $1 + 1 = 2$. Step: $(n + 1)\left(1 + \frac1{n + 1}\right) = (n + 1) + 1 = n + 2$.
:::

::: solution exr:dmn-find-error
She starts from $P(n + 1)$, which she must show, and reaches $P(n)$. This proves "$P(n + 1)$ implies $P(n)$", the wrong direction. Correct step: $2 + \dots + 2n + 2(n + 1) = n(n + 1) + 2(n + 1) = (n + 1)(n + 2)$ by the induction hypothesis.
:::

::: solution exr:dmn-neighbours
Base case: $2 = \frac{1 \cdot 2 \cdot 3}{3}$. Step: $\frac{n(n + 1)(n + 2)}{3} + (n + 1)(n + 2) = \frac{(n + 1)(n + 2)(n + 3)}{3}$.
:::

::: solution exr:dmn-guess-thirds
$S_1 = \frac14$, $S_2 = \frac27$, $S_3 = \frac3{10}$. Guess $S_n = \frac{n}{3n + 1}$. Step: $\frac{n}{3n + 1} + \frac1{(3n + 1)(3n + 4)} = \frac{3n^2 + 4n + 1}{(3n + 1)(3n + 4)} = \frac{(3n + 1)(n + 1)}{(3n + 1)(3n + 4)} = \frac{n + 1}{3n + 4}$.
:::

::: solution exr:dmn-six
Base case: $1 + 5 = 6$. Step: $(n + 1)^3 + 5(n + 1) = (n^3 + 5n) + 3n(n + 1) + 6$. Since $n(n + 1)$ is even, $3n(n + 1)$ is divisible by 6, and so are the other two parts.
:::

::: solution exr:dmn-cubes
$2^9 = 512 < 729 = 9^3$ and $2^{10} = 1024 > 1000 = 10^3$. Step for $n \ge 10$: $2^{n + 1} > 2n^3 > \left(\frac{n + 1}{n}\right)^3 n^3 = (n + 1)^3$, since $\left(\frac{n + 1}{n}\right)^3 \le 1.1^3 = 1.331 < 2$.
:::

::: solution exr:dmn-recursive
$a_2 = 4$, $a_3 = 10$, $a_4 = 28$, so $a_n = 3^{n - 1} + 1$. Base case: $3^0 + 1 = 2$. Step: $a_{n + 1} = 3(3^{n - 1} + 1) - 2 = 3^n + 1$.
:::

::: solution exr:dmn-fib-bound
Base cases: $F_1 = 1 < 2$ and $F_2 = 1 < 4$. Step: if $F_n < 2^n$ and $F_{n + 1} < 2^{n + 1}$, then $F_{n + 2} = F_{n + 1} + F_n < 2^{n + 1} + 2^n < 2^{n + 1} + 2^{n + 1} = 2^{n + 2}$.
:::

::: solution exr:dmn-lines
One line makes $2 = 1 + 1$ regions. The new line $n + 1$ meets the $n$ old lines in $n$ different points, which cut it into $n + 1$ pieces. Each piece splits one old region into two, so there are $n + 1$ new regions: $1 + \frac{n(n + 1)}{2} + (n + 1) = 1 + \frac{(n + 1)(n + 2)}{2}$.
:::

::: solution exr:dmn-coins
$8 = 3 + 5$, $9 = 3 + 3 + 3$ and $10 = 5 + 5$. For $n + 1 \ge 11$, the amount $n - 2$ is at least 8, so it can be paid by the hypothesis. Add one coin of 3.
:::

::: hint exr:dmn-binary
Base case: $1 = 2^0$. Step: let $2^k$ be the largest power of 2 with $2^k \le n + 1$. If $n + 1 = 2^k$, we are done. If not, then $n + 1 - 2^k$ is between 1 and $n$, and it is less than $2^k$, so its powers of 2 are all different from $2^k$.
:::

::: hint exr:dmn-fib-add
For $m = 3$, $n = 4$: $F_7 = 13 = 1 \cdot 3 + 2 \cdot 5$. Base cases: $n = 1$ gives $F_{m + 1} = F_{m - 1} + F_m$, and $n = 2$ gives $F_{m + 2} = F_{m - 1} + 2F_m = F_{m + 1} + F_m$. Step: add the statements for $n$ and $n + 1$.
:::

::: hint exr:dmn-all-equal
Try $n = 1$, $a = 2$ and $b = 1$. Then $b - 1 = 0$, which is not a whole number $\ge 1$, so $P(1)$ does not apply.
:::

::: hint exr:dmn-squares-bound
From "$< 2$" the step gets only "$< 2 + \frac1{(n + 1)^2}$". For the stronger statement, show $2 - \frac1n + \frac1{(n + 1)^2} \le 2 - \frac1{n + 1}$, which reduces to $n^2 + 2n \le (n + 1)^2$.
:::
