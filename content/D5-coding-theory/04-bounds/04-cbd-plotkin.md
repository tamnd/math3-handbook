---
title: The Plotkin bound
---

The distances of a code cannot all be larger than the average distance. For a large minimum distance this gives a strong bound. Put
$$ \theta = 1 - \frac{1}{q} . $$ {#eq:cbd-theta}
Two random letters differ with probability $\theta$, so two random words of length $n$ have the mean distance $\theta n$. For binary codes $\theta n = n/2$.

::: theorem thm:cbd-plotkin (Plotkin bound)
Let $C$ be a set of $M \ge 1$ words of length $n$ over an alphabet with $q$ letters. Suppose that any two different words of $C$ have distance at least $d$, and that $d > \theta n$. Then
$$ M \le \left\lfloor \frac{d}{d - \theta n} \right\rfloor . $$ {#eq:cbd-plotkin}
This is the **Plotkin bound**.
:::

::: proof
Let $S$ be the sum of $d(x, y)$ over all ordered pairs of words of $C$. There are $M(M - 1)$ pairs with $x \ne y$, so $S \ge M(M - 1) d$.

Now count $S$ by coordinates (@fig:cbd-plotkin). Fix a coordinate, and let $m_a$ be the number of codewords with the letter $a$ there. Then $\sum_a m_a = M$, and the number of ordered pairs that differ in this coordinate is $M^2 - \sum_a m_a^2$. From
$$ 0 \le \sum_a \Bigl( m_a - \frac{M}{q} \Bigr)^2 = \sum_a m_a^2 - \frac{M^2}{q} $$
we see that this number is at most $M^2 - M^2/q = \theta M^2$. Over the $n$ coordinates, $S \le \theta n M^2$.

So $M(M - 1) d \le \theta n M^2$. Divide by $M$ to get $M(d - \theta n) \le d$. Since $d - \theta n > 0$, we have $M \le d/(d - \theta n)$. As $M$ is an integer, we may round the right side down.
:::

::: lean thm:cbd-plotkin
:::

::: figure fig:cbd-plotkin {fig=d5-cbd-plotkin width=0.85}
Four words of length 6 with all distances 4. Each column has two zeros and two ones, so it separates $2 \cdot 2 = 4$ pairs of rows. The sum over the 6 columns is 24, and so is the sum of the 6 distances.
:::

For the code in the figure, $n/2 = 3$ and the bound is $4/(4 - 3) = 4$. So the code is as large as possible. We can use the floor only at the end, when all numbers are in place. It is also the reason why a change of the length can help.

::: example ex:cbd-plotkin-ten (Better by a parity bit)
For $n = 9$ and $d = 5$ the theorem gives $5/(5 - 4.5) = 10$. By @lem:cbd-change-length we have $A_2(9, 5) = A_2(10, 6)$, and now the theorem gives $6/(6 - 5) = 6$. This is the true value. For $n = 10$ and $d = 5$ the theorem does not apply, because $d = n/2$. The next proposition covers this case, and it gives $A_2(10, 5) \le 12$, the true value, in place of 18.
:::

::: proposition prop:cbd-plotkin-2d (Distance half the length) {lean="none: rests on lem:cbd-change-length"}
For every $d \ge 1$ we have $A_2(2d, d) \le 4d$. If $d$ is odd, then $A_2(2d, d) \le 2d + 2$.
:::

::: proof
If $d = 1$, then $A_2(2, 1) = 4$, and both bounds hold. Let $d \ge 2$. By the second part of @lem:cbd-change-length, $A_2(2d, d) \le 2 A_2(2d - 1, d)$. For the length $2d - 1$ we have $d - \theta n = d - (2d - 1)/2 = 1/2$, so $A_2(2d - 1, d) \le 2d$. This proves the first claim for all $d$, odd and even.

Let $d$ be odd. The third part of the lemma gives $A_2(2d, d) = A_2(2d + 1, d + 1)$. Here $(d + 1) - (2d + 1)/2 = 1/2$, so the theorem gives at most $2(d + 1)$ words.
:::

For $d = 3$ the second bound is 8, and $A_2(6, 3) = 8$. For $d = 4$ the first bound is 16, and $A_2(8, 4) = 16$. For odd $d \ge 3$ no code reaches $4d$, since $2d + 2 < 4d$.

::: example ex:cbd-plotkin-equality (Codes with equality, from Chapters 3 and 9)
The simplex code of Chapter 3 has length $n = (q^r - 1)/(q - 1)$ and $q^r$ words, and any two different words have distance $d = q^{r-1}$. Here $\theta n = (q^r - 1)/q = d - 1/q$, so the Plotkin bound is $d q = q^r$. For $q = 2$ and $r = 3$ this is the $[7, 3, 4]$ code. In Chapter 9 the Hadamard matrices give binary codes with $A_2(2d, d) = 4d$ for many even $d$.
:::

## Smaller distances

For $d \le \theta n$ the theorem says nothing about the whole code. But we can fix some coordinates and apply it to a shorter code.

::: proposition prop:cbd-plotkin-asymptotic (The Plotkin bound for long codes) {lean="none: rests on lem:cbd-change-length"}
Let $1 \le d \le n$ with $(d - 1)/\theta \le n$, and put $m = \lfloor (d - 1)/\theta \rfloor$. Then
$$ A_q(n, d) \le d \, q^{n - m} . $$ {#eq:cbd-plotkin-short}
So a code of length $n$ with relative distance $\delta \le \theta$ has the rate
$$ R \le 1 - \frac{\delta}{\theta} + \frac{\log_q n + 3}{n} . $$ {#eq:cbd-plotkin-rate}
:::

::: proof
Let $C$ be a code with $A_q(n, d)$ words. There are $q^{n - m}$ possible endings of length $n - m$, so at least $|C|/q^{n - m}$ codewords have the same ending. Delete this ending. We get a set of words of length $m$ with all distances at least $d$. Since $\theta m \le d - 1 < d$, @thm:cbd-plotkin applies, and the set has at most $d/(d - \theta m) \le d$ words. For $m = 0$ there is only the empty word, and the bound $1 \le d$ also holds. This proves @eq:cbd-plotkin-short.

Let $d = \delta n$ with $\delta \le \theta$. Then $(d - 1)/\theta \le n$. We have $m > (d - 1)/\theta - 1$, $1/\theta \le 2$ and $d \le n$. So
$$ \log_q A_q(n, d) \le n - \frac{\delta n}{\theta} + \frac{1}{\theta} + 1 + \log_q d \le n - \frac{\delta n}{\theta} + 3 + \log_q n . $$
Divide by $n$.
:::

For $\delta > \theta$ the theorem gives $M \le \delta/(\delta - \theta)$, a bound that does not depend on $n$. So the rate of long codes with a fixed $\delta > \theta$ tends to 0. This is why the plane of rate and distance is of interest only for $\delta < \theta$.

::: check chk:cbd-plotkin
1. Compute the Plotkin bound for $A_3(4, 3)$. Which code meets it?
2. Can a binary code of length 20 with minimum distance 12 have 7 words?
3. Where does the proof of @thm:cbd-plotkin use $d > \theta n$?
:::
