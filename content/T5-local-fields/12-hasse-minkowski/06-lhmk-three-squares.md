---
title: Three squares
---

Which numbers are sums of three squares? Try the first ones: $1$, $2 = 1 + 1$, $3 = 1 + 1 + 1$, $4$, $5 = 4 + 1$, $6 = 4 + 1 + 1$. The number $7$ fails. @fig:lhmk-three-squares shows the numbers up to $256$ in rows of eight. The numbers that fail fill the column of $7$, with some more in the columns of $4$ and $8$.

::: figure fig:lhmk-three-squares {fig=t5-lhmk-three-squares width=0.95}
The numbers from $1$ to $256$ in four blocks with rows of eight. On the left of each row is its first number. A filled cell is a number that is not a sum of three squares. The column of $7$, $15$, $23$ and so on is filled. The other filled cells are $4$ and $16$ times such numbers.
:::

::: theorem thm:lhmk-three-squares (Three squares) {lean="none: this library has only one direction, for one class of numbers modulo 8"}
Let $n \geq 1$ be a whole number. Then $n = x^2 + y^2 + z^2$ has a solution with $x, y, z \in \mathbb{Z}$ if and only if $n$ does not have the form $4^a(8b + 7)$ with $a, b \geq 0$.
:::

This is the [[three-square-theorem]]. T1 stated it (@prop:sqs-three-squares) and proved that the condition is necessary (@prop:sqs-three-squares-obstruction). Now we can prove the hard direction. The theorem of Hasse and Minkowski gives rational numbers $x, y, z$. The next lemma makes them whole.

::: lemma lem:lhmk-davenport-cassels (Davenport and Cassels) {lean="none: the proof is long and is left to a later pass"}
Let $Q$ be a positive definite quadratic form in $k$ variables over $\mathbb{Q}$ with $Q(x) \in \mathbb{Z}$ for all $x \in \mathbb{Z}^k$. Suppose that for each $x \in \mathbb{Q}^k$ there is a $y \in \mathbb{Z}^k$ with
$$ Q(x - y) < 1 . $$ {#eq:lhmk-near}
If $Q$ represents a whole number $n \geq 1$ over $\mathbb{Q}$, then it represents $n$ over $\mathbb{Z}$.
:::

This is the **Davenport-Cassels lemma**.

::: proof
*Plan.* Take a rational solution with the smallest denominator, and a whole point near it. The line through both meets the surface $Q = n$ in a second point. We show that this point has a smaller denominator.

Let $B$ be the bilinear form with $Q(x + y) = Q(x) + 2B(x, y) + Q(y)$. For $x, y \in \mathbb{Z}^k$ the number $2B(x, y)$ is an integer. Let $t \geq 1$ be the smallest whole number such that there is an $x \in \mathbb{Z}^k$ with $Q(x) = t^2n$. We must show $t = 1$.

By @eq:lhmk-near there is a $y \in \mathbb{Z}^k$ such that $z = \frac1tx - y$ has $Q(z) < 1$. If $z = 0$, then $\frac1tx = y$ is a whole point with $Q(y) = n$, and so $t = 1$. Let $z \neq 0$. Then $0 < Q(z) < 1$, because $Q$ is positive definite. We define the integers
$$ a = Q(y) - n , \qquad b = 2nt - 2B(x, y) , \qquad t' = at + b , $$ {#eq:lhmk-dc-numbers}
and the vector $x' = ax + by \in \mathbb{Z}^k$. Two short computations finish the proof. First,
$$ \begin{aligned} Q(x') &= a^2Q(x) + 2ab\,B(x, y) + b^2Q(y) \\ &= a^2t^2n + ab(2nt - b) + b^2(n + a) = n(at + b)^2 = t'^2n . \end{aligned} $$
Second,
$$ \begin{aligned} tt' &= at^2 + bt = t^2Q(y) - nt^2 + 2nt^2 - 2tB(x, y) \\ &= t^2Q(y) - 2tB(x, y) + Q(x) = t^2\,Q\bigl( \tfrac1tx - y \bigr) = t^2Q(z) . \end{aligned} $$
So $t' = tQ(z)$ and $0 < t' < t$. Then $x'$ and $t'$ contradict the choice of $t$.
:::

@fig:lhmk-davenport-cassels shows one step.

::: figure fig:lhmk-davenport-cassels {fig=t5-lhmk-davenport-cassels width=0.75}
The step on the circle $x^2 + y^2 = 13$. The rational point $(\frac{18}5, \frac15)$ is near the whole point $(4, 0)$. The line through both points meets the circle again in $(-2, 3)$. The denominator goes from $5$ to $1$.
:::

The proof is an algorithm: repeat the step until $t = 1$. The factor $Q(z)$ says how much the denominator gets smaller.

::: example ex:lhmk-three-squares (Two steps for 19)
We have $43^2 + 15^2 + 15^2 = 2299 = 11^2 \cdot 19$. So $\frac1{11}(43, 15, 15)$ is a rational solution for $n = 19$. The nearest whole point is $y = (4, 1, 1)$ with $Q(y) = 18$. The numbers of @eq:lhmk-dc-numbers are
$$ a = -1 , \qquad b = 2 \cdot 19 \cdot 11 - 2(172 + 30) = 14 , \qquad t' = -11 + 14 = 3 , $$
and $x' = -(43, 15, 15) + 14(4, 1, 1) = (13, -1, -1)$. In fact $169 + 1 + 1 = 9 \cdot 19$.

In the second step $\frac13(13, -1, -1)$ is near $(4, 0, 0)$. Now $a = -3$, $b = 114 - 104 = 10$ and $t' = -9 + 10 = 1$. The new point is $-3(13, -1, -1) + 10(4, 0, 0) = (1, 3, 3)$, and $1 + 9 + 9 = 19$.
:::

::: proof of=thm:lhmk-three-squares
The condition is necessary by @prop:sqs-three-squares-obstruction. We show that it is sufficient. Let $Q = \langle 1, 1, 1 \rangle$, and let $n \geq 1$ not have the form $4^a(8b + 7)$. We first show that $Q$ represents $n$ over $\mathbb{Q}$. By @cor:lhmk-represents we can look at each place.

- For $v = \infty$ this is true because $n > 0$.
- For odd $p$ the form $Q$ is isotropic by @prop:lqfm-unimodular. So it is universal.
- For $p = 2$ we have $d(Q) = 1$, and $Q$ represents each number that is not in the class of $-1$, by @cor:lqfm-values. Let $n = 4^an'$ where $4$ does not divide $n'$. If $n'$ is even, then $n$ is not in the class of a unit. If $n'$ is odd, then $n' \not\equiv 7 \pmod 8$, so $-n'$ is not $1$ modulo $8$ and is not a square in $\mathbb{Q}_2$. In both cases $n$ is not in the class of $-1$.

Now we use @lem:lhmk-davenport-cassels. The form $Q$ is positive definite and has whole values on $\mathbb{Z}^3$. For $x \in \mathbb{Q}^3$ choose $y \in \mathbb{Z}^3$ with $\lvert x_i - y_i \rvert \leq \frac12$ for each $i$. Then $Q(x - y) \leq \frac34 < 1$. So $Q$ represents $n$ over $\mathbb{Z}$.
:::

::: corollary cor:lhmk-triangular (Three triangular numbers) {lean="none: the proof needs the theorem of three squares, which this library has not stated yet"}
Each whole number $n \geq 0$ is a sum of three triangular numbers $\frac{m(m + 1)}2$ with $m \geq 0$.
:::

::: proof
The number $8n + 3$ is a sum of three squares, $8n + 3 = x^2 + y^2 + z^2$. A square is $0$, $1$ or $4$ modulo $8$, and the sum is $3$ modulo $8$ only if all three squares are $1$. So $x$, $y$, $z$ are odd, and we may take them positive. We write $x = 2k + 1$, $y = 2l + 1$, $z = 2m + 1$. Then $x^2 = 8 \cdot \frac{k(k + 1)}2 + 1$, and the same for $y$ and $z$. So
$$ n = \frac{k(k + 1)}2 + \frac{l(l + 1)}2 + \frac{m(m + 1)}2 . $$
:::

On 10 July 1796 Gauss wrote this theorem into his diary, with the word EUREKA. For example $8 \cdot 5 + 3 = 43 = 25 + 9 + 9$ gives $5 = 3 + 1 + 1$.

Four squares are always enough. If $n = 4^a(8b + 7)$, then $8b + 6$ is a sum of three squares, so $8b + 7$ is a sum of four, and so is $n$. This is a second proof of the theorem of Lagrange (@thm:sqs-four-squares).

::: pitfall pit:lhmk-near (The distance condition is needed)
The form $x^2 + 11y^2$ has whole values and is positive definite. It represents $3$ over $\mathbb{Q}$, since $3 = \left(\frac12\right)^2 + 11\left(\frac12\right)^2$. Over $\mathbb{Z}$ it does not represent $3$. The condition @eq:lhmk-near fails for $x = \left(\frac12, \frac12\right)$: the smallest value of $Q(x - y)$ is $3$.
:::

::: check chk:lhmk-three-squares
1. Which of the numbers $96$, $112$, $1000$ and $2023$ are sums of three squares?
2. Start with $\left(\frac75, \frac15\right)$ on $x^2 + y^2 = 2$ and make one step of the lemma.
3. For which of the forms $x^2 + y^2$, $x^2 + 2y^2$, $x^2 + 3y^2$ and $x^2 + xy + y^2$ does @eq:lhmk-near hold?
:::
