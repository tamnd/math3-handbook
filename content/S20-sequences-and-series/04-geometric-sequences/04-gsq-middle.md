---
title: "The term in the middle"
---

In an arithmetic sequence each term is the mean of its two neighbours. In a geometric sequence the [[mean]] takes another form.

## The geometric mean

::: proposition prop:gsq-middle (The square of the middle term)
Let $a$, $b$, $c$ be numbers that are not 0. Then $a, b, c$ are three terms in a row of a geometric sequence exactly when $b^2 = ac$. If $a$, $b$, $c$ are positive, this says that $b = \sqrt{ac}$.
:::

::: proof
If $a, b, c$ are terms in a row with ratio $r$, then $b = ar$ and $c = ar^2$, so $b^2 = a^2 r^2 = a \cdot ar^2 = ac$. Conversely, let $b^2 = ac$, and put $r = \frac{b}{a}$. Then $ar = b$, and $br = \frac{b^2}{a} = \frac{ac}{a} = c$. So $a, b, c$ are three terms in a row with ratio $r$. For positive numbers, $b^2 = ac$ and $b > 0$ give $b = \sqrt{ac}$.
:::

The number $\sqrt{ac}$ is the [[geometric-mean|geometric mean]] of $a$ and $c$ from S17. So in a geometric sequence with positive terms, each term is the geometric mean of its neighbours, which explains the name. @fig:gsq-rect-square shows it as the side of a square with the same area as an $a$ by $c$ rectangle.

::: figure fig:gsq-rect-square {fig=s20-gsq-rect-square width=0.6}
A rectangle with sides 4 and 9 and a square with side 6. Both have area 36, so 6 is the geometric mean of 4 and 9, and $4, 6, 9$ is a geometric sequence with ratio $\frac32$.
:::

Book VIII of Euclid's Elements proves that between two square numbers there is one mean proportional number [@joyce1996viii11]. In our words: for whole numbers $c$ and $d$, the numbers $c^2$, $cd$, $d^2$ form a geometric sequence with ratio $\frac{d}{c}$.

::: pitfall pit:gsq-opposite (Two signs, no mean)
There is no geometric sequence $-2, b, 8$. It would need $b^2 = -16$. When the outer terms have the same sign, there are two middle terms: for $2, b, 8$ both $b = 4$ and $b = -4$ work.
:::

The proposition has a version for terms that are further apart, like @prop:ari-pairs of Chapter 2.

::: proposition prop:gsq-pairs (Equal products)
Let $a_n$ be a geometric sequence. If $k + l = m + n$, then $a_k a_l = a_m a_n$.
:::

::: proof
By @thm:gsq-nth, $a_k a_l = a_1 r^{k-1} \cdot a_1 r^{l-1} = a_1^2 r^{k + l - 2}$. In the same way $a_m a_n = a_1^2 r^{m + n - 2}$. The exponents are equal because $k + l = m + n$.
:::

For example, in $2, 6, 18, 54, 162$ we have $a_1 a_5 = a_2 a_4 = a_3^2 = 324$.

## Inserting geometric means

Chapter 2 put numbers with equal steps between two numbers. Here we use equal factors.

::: proposition prop:gsq-insert (Inserting geometric means)
Let $a > 0$ and $b > 0$, and let $k \ge 1$ be a whole number. With $r = \left(\frac{b}{a}\right)^{1/(k+1)}$, the numbers
$$ a, \; ar, \; ar^2, \; \dots, \; ar^k, \; b $$
form a geometric sequence. It has $k$ terms between $a$ and $b$, and it is the only such sequence with positive terms.
:::

::: proof
The list has the ratio $r$ at each step up to $ar^k$, and $ar^k \cdot r = ar^{k+1} = a \cdot \frac{b}{a} = b$. So the last step has the ratio $r$ too. If another geometric sequence with positive terms goes from $a$ to $b$ in $k + 1$ steps, its ratio $s > 0$ satisfies $as^{k+1} = b$. Then $s^{k+1} = r^{k+1}$, and $s = r$, because the function $x \mapsto x^{k+1}$ is increasing for $x > 0$.
:::

::: example ex:gsq-insert (Three means)
Put three numbers between 2 and 162 to make a geometric sequence.

We need 4 steps, so $r^4 = \frac{162}{2} = 81$ and $r = 3$. The numbers are 6, 18 and 54. With a negative ratio, $r = -3$ gives $-6$, 18 and $-54$ as a second answer. @fig:gsq-insert compares them with the three arithmetic means 42, 82 and 122.
:::

::: figure fig:gsq-insert {fig=s20-gsq-insert width=1}
Three numbers between 2 and 162. Above the line: the arithmetic means 42, 82, 122, with equal gaps. Below the line: the geometric means 6, 18, 54, with gaps that grow by the factor 3.
:::

## The two means compared

The mean of two positive numbers is at least their geometric mean, by @prop:mm-mean of S15: $\frac{a + c}{2} \ge \sqrt{ac}$, with equality exactly when $a = c$. @fig:gsq-semicircle shows an old picture of this fact.

::: figure fig:gsq-semicircle {fig=s20-gsq-semicircle width=0.55}
A semicircle on a diameter of length $a + c$, here with $a = 4$ and $c = 9$. The radius is the mean $\frac{a + c}{2} = 6.5$. The half chord at the point that splits the diameter into $a$ and $c$ has length $\sqrt{ac} = 6$. It is never longer than a radius.
:::

Why is the half chord $\sqrt{ac}$? The triangle with the diameter as one side and a corner on the semicircle has a right angle at that corner (@cor:cir-semicircle of S16). The half chord is the height of this right triangle to its hypotenuse, so its square is $ac$ by @thm:pyt-altitude of S16.

For a geometric sequence, the inequality says that a middle term is at most the mean of its neighbours.

::: proposition prop:gsq-below-mean (Below the mean of the neighbours)
Let $a_n$ be a geometric sequence with positive terms. Then $a_n \le \frac{a_{n-1} + a_{n+1}}{2}$ for every $n \ge 2$, with equality only when the ratio is 1.
:::

::: proof
By @prop:gsq-middle, $a_n = \sqrt{a_{n-1} a_{n+1}}$. By @prop:mm-mean, this is at most $\frac{a_{n-1} + a_{n+1}}{2}$, with equality exactly when $a_{n-1} = a_{n+1}$. For positive terms this means $r^2 = 1$, so $r = 1$.
:::

So the dots $(n, a_n)$ of a positive geometric sequence bend upwards: each dot lies on or below the segment joining its neighbours.

::: check chk:gsq-middle
1. Find the positive number $x$ such that $3, x, 27$ is a geometric sequence.
2. Is there a geometric sequence $5, x, -20$? Is there one $-5, x, -20$?
3. In a geometric sequence $a_2 a_9 = 50$. Find $a_4 a_7$ and $a_1 a_{10}$.
4. Put two numbers between 5 and 40 to make a geometric sequence with positive terms.
:::
