---
title: Real characters
---

A real character takes only the values $1$, $-1$ and 0. The new idea is to look at $\zeta(s) L(s, \chi)$ and not at $L(s, \chi)$. Its coefficients are the numbers
$$ r(n) = \sum_{d \mid n} \chi(d) . $$ {#eq:anpr-r}
For $\chi_{-4}$ the first ones are:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r(n)$ | 1 | 1 | 0 | 1 | 2 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 2 |

No value is negative, and the squares 1, 4 and 9 have $r(n) = 1$. By @prop:sqs-r2 the number of pairs $(a, b)$ of integers with $a^2 + b^2 = n$ is $4 r(n)$, so here both facts are clear from the meaning of $r(n)$. They hold for each real character (@fig:anpr-positivity).

::: figure fig:anpr-positivity {fig=t3-anpr-positivity width=0.95}
The numbers $r(n)$ of $\chi_{-4}$ for $n \le 60$. The filled bars with a dot are the squares, and there $r(n) \ge 1$.
:::

::: lemma lem:anpr-positive (The coefficients are not negative)
Let $\chi$ be a real character modulo $q$, primitive or not. Then $r(n) \ge 0$ for all $n \ge 1$, and $r(m^2) \ge 1$ for all $m \ge 1$.
:::

::: proof
Since $\chi$ is multiplicative, $r$ is multiplicative (@thm:ands-product). For a prime power $r(p^k) = 1 + \chi(p) + \cdots + \chi(p)^k$. This is $k + 1$ if $\chi(p) = 1$. It is 1 if $\chi(p) = 0$, which is the case of the primes $p \mid q$. If $\chi(p) = -1$, it is 1 for even $k$ and 0 for odd $k$. So $r(p^k) \ge 0$ always, and $r(p^k) \ge 1$ for even $k$. A square has only even exponents.
:::

## The lower bound

If $L(1, \chi)$ were 0 or very small, then the numbers $r(n)$ would be small in the mean, since $r(n)$ has the mean value $L(1, \chi)$. But the squares give a positive contribution that no other term can cancel. To compare the two we use the weights $e^{-n/x}$. They cut the sum smoothly near $n = x$.

| | | $x = 10$ | $x = 100$ | $x = 1000$ |
| --- | --- | --- | --- | --- |
| $\chi_{-4}$ | $\sum r(n) e^{-n/x}$ | $7.604$ | $78.290$ | $785.148$ |
| | $x L(1, \chi)$ | $7.854$ | $78.540$ | $785.398$ |
| $\chi_{-163}$ | $\sum r(n) e^{-n/x}$ | $2.398$ | $24.107$ | $245.568$ |
| | $x L(1, \chi)$ | $2.461$ | $24.607$ | $246.069$ |

The two rows of each character differ by less than $1$ at each $x$. The squares alone need a sum of the size $\sqrt x$, as @fig:anpr-lower-bound shows.

::: theorem thm:anpr-lower-bound (A lower bound at the point 1)
Let $\chi \ne \chi_0$ be a real character modulo $q$, primitive or not. Then
$$ L(1, \chi) \ge \frac{c}{\sqrt q \, \log q} \qquad \text{with } c = \frac{1}{16 e^2} > \frac{1}{119} . $$ {#eq:anpr-lower-bound}
:::

::: proof
Let $x > 0$ and $S(x) = \sum_{n \ge 1} r(n) e^{-n/x}$. Since $|r(n)| \le n$, the series converges.

*Step 1: a bound from below.* By @lem:anpr-positive we may drop all $n$ that are not squares, and all squares above $x$. For $x \ge 1$
$$ S(x) \ge \sum_{m \le \sqrt x} e^{-m^2/x} \ge \frac{\lfloor \sqrt x \rfloor}{e} \ge \frac{\sqrt x}{2e} . $$ {#eq:anpr-squares-below}

*Step 2: a formula.* Write $n = dm$. The double series $\sum_d \sum_m \chi(d) e^{-dm/x}$ converges absolutely, so we may add over $m$ first. This is a geometric series, and
$$ S(x) = \sum_{d = 1}^\infty \frac{\chi(d)}{e^{d/x} - 1} = \sum_{d = 1}^\infty \chi(d) \Big( \frac xd + h\Big( \frac dx \Big) \Big) , \qquad h(u) = \frac{1}{e^u - 1} - \frac1u . $$
The series $\sum \frac{\chi(d)}{d}$ converges to $L(1, \chi)$. So
$$ S(x) = x L(1, \chi) + E(x) , \qquad E(x) = \sum_{d = 1}^\infty \chi(d) \, h\Big( \frac dx \Big) . $$ {#eq:anpr-smooth}

*Step 3: the function $h$ is increasing.* We have
$$ h'(u) = \frac{1}{u^2} - \frac{e^u}{(e^u - 1)^2} = \frac{1}{u^2} - \frac{1}{4 \sinh^2(u/2)} > 0 , $$
because $\sinh v > v$ for $v > 0$. From $e^u = 1 + u + \frac{u^2}{2} + \cdots$ we get $h(u) \to -\frac12$ for $u \to 0$, and $h(u) \to 0$ for $u \to \infty$. So $-\frac12 < h(u) < 0$.

*Step 4: the error.* Let $A(d) = \sum_{j \le d} \chi(j)$ and $M = 2 \sqrt q \log q$. By @thm:anch-polya-vinogradov, $|A(d)| \le M$. Write $h_d = h(d/x)$. Partial summation gives
$$ \sum_{d \le D} \chi(d) h_d = A(D) h_D - \sum_{d < D} A(d) (h_{d + 1} - h_d) . $$
All differences $h_{d + 1} - h_d$ are positive, and $h_D < 0$. So the absolute value is at most $M |h_D| + M (h_D - h_1) = -M h_1 \le \frac M2$. For $D \to \infty$ this gives $|E(x)| \le \sqrt q \log q$ for every $x > 0$.

*Step 5: the choice of $x$.* Steps 1, 2 and 4 give $x L(1, \chi) \ge \frac{\sqrt x}{2e} - \sqrt q \log q$ for $x \ge 1$. Choose $\sqrt x = 4e \sqrt q \log q$. A real character $\chi \ne \chi_0$ exists only for $q \ge 3$, so $x > 1$. The right side is then $2 \sqrt q \log q - \sqrt q \log q = \sqrt q \log q$. We divide by $x = 16 e^2 q \log^2 q$ and get @eq:anpr-lower-bound.
:::

The constant $c$ is a number that we know. One says that it is effective. Compare the bound with the true values:

| character | $q$ | $L(1, \chi)$ | bound |
| --- | --- | --- | --- |
| $\chi_{-4}$ | 4 | $0.785398$ | $0.003051$ |
| $\chi_5$ | 5 | $0.430409$ | $0.002350$ |
| $\chi_{-163}$ | 163 | $0.246069$ | $0.000130$ |

For all fundamental discriminants with $|D| \le 3000$ the least value of $L(1, \chi_D)$ is $0.246069\ldots$, at $D = -163$. So for these $q$ the truth is far above the bound. A bound $L(1, \chi) \ge c_\varepsilon q^{-\varepsilon}$ holds for each $\varepsilon > 0$. Chapter 8 proves it, but no one can compute the constant $c_\varepsilon$ of that proof when $\varepsilon < \frac12$.

::: figure fig:anpr-lower-bound {fig=t3-anpr-lower-bound width=0.9}
The sum $S(x)$ for $\chi_{-163}$ (dots) and the line $x L(1, \chi)$ (solid). The dashed curve is the sum of $e^{-m^2/x}$ over the squares, which is less than $S(x)$ and has the size of $\sqrt x$. A smaller $L(1, \chi)$ would push the line below the dashed curve for a long range of $x$.
:::

::: theorem thm:anpr-nonvanishing (No zero at the point 1)
Let $q \ge 1$, and let $\chi \ne \chi_0$ be a character modulo $q$. Then $L(1, \chi) \ne 0$.
:::

::: proof
If $\chi$ is complex, this is @prop:anpr-complex. If $\chi$ is real, then $L(1, \chi) > 0$ by @thm:anpr-lower-bound.
:::

## A second proof with Landau's lemma

If we only want $L(1, \chi) \ne 0$ and no bound, there is a shorter way. For $\sigma > 1$ let
$$ F(s) = \zeta(s) L(s, \chi) = \sum_{n = 1}^\infty \frac{r(n)}{n^s} , \qquad r(n) \ge 0 . $$
Suppose that $L(1, \chi) = 0$. The zero cancels the pole of $\zeta(s)$ at $s = 1$, so $F$ is holomorphic for $\sigma > 0$. Now Landau's lemma (@thm:ands-landau, @rem:ands-landau-use) applies to a series with coefficients $r(n) \ge 0$. It says that the series converges for all $s > 0$. Take $s = \frac12$. By @lem:anpr-positive
$$ \sum_{n = 1}^\infty \frac{r(n)}{\sqrt n} \ge \sum_{m = 1}^\infty \frac{r(m^2)}{m} \ge \sum_{m = 1}^\infty \frac1m = \infty . $$
This is a contradiction, so $L(1, \chi) \ne 0$. The squares are again the reason. But the lemma argues by contradiction, and it gives no number.

::: remark rem:anpr-half
In the table the difference $E(x)$ is $-0.250$ for $\chi_{-4}$ and $x \ge 10$, and it is $-0.500$ for $\chi_{-163}$ and $x \ge 100$. For $x \to \infty$ the function $h(d/x)$ is near $-\frac12$ for more and more $d$, and one can show that $E(x) \to -\frac12 L(0, \chi)$. By @prop:anch-continuation, $L(0, \chi_{-4}) = \frac12$ and $L(0, \chi_{-163}) = 1$.
:::

::: check chk:anpr-real
1. Compute $r(45)$ and $r(50)$ for $\chi_{-4}$ from the prime factors, and check them with sums of two squares.
2. For a primitive character @thm:anch-polya-vinogradov has the constant 1 in place of 2. Which $c$ does the proof give then?
3. Where does the proof of @thm:anpr-lower-bound use that $\chi$ is real?
:::
