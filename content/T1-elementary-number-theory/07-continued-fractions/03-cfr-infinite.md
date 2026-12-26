---
title: Infinite continued fractions
---

Let $x$ be irrational. By @prop:cfr-rational-finite its expansion never stops, so it has convergents $p_n/q_n$ for every $n \geq 0$. Since $a_n \geq 1$ for $n \geq 1$, the recurrence gives $q_n \geq q_{n-1} + q_{n-2}$, so $q_n \geq F_{n+1}$, the Fibonacci number. The denominators grow at least exponentially.

## The error of a convergent

::: theorem thm:cfr-error (The error of a convergent) {lean="none: this library has a non-strict upper bound for the error of a convergent, but not the exact formula for the error or the strict lower and upper bounds"}
Let $x$ be irrational with convergents $p_n/q_n$. Then for $n \geq 0$
$$
x - \frac{p_n}{q_n} = \frac{(-1)^n}{q_n (x_{n+1} q_n + q_{n-1})}, \qquad\text{so}\qquad \frac{1}{q_n (q_n + q_{n+1})} < \left| x - \frac{p_n}{q_n} \right| < \frac{1}{q_n q_{n+1}} \leq \frac{1}{q_n^2} .
$$
:::

::: proof
By @thm:cfr-recurrence with $t = x_{n+1}$, $x = [a_0; \dots, a_n, x_{n+1}] = (x_{n+1} p_n + p_{n-1})/(x_{n+1} q_n + q_{n-1})$. So
$$
x - \frac{p_n}{q_n} = \frac{p_{n-1} q_n - p_n q_{n-1}}{q_n (x_{n+1} q_n + q_{n-1})} = \frac{(-1)^n}{q_n (x_{n+1} q_n + q_{n-1})}
$$
by @prop:cfr-determinant. Since $a_{n+1} < x_{n+1} < a_{n+1} + 1$, the number $x_{n+1} q_n + q_{n-1}$ lies strictly between $q_{n+1}$ and $q_{n+1} + q_n$. Last, $q_{n+1} \geq q_n$.
:::

So $p_n/q_n \to x$, and we write $x = [a_0; a_1, a_2, \dots]$. The sign $(-1)^n$ says that the convergents lie alternately below and above $x$. @fig:cfr-convergents-line shows this for $\sqrt 2$, and @fig:cfr-error shows the error for $\pi$.

::: figure fig:cfr-convergents-line {fig=t1-cfr-convergents-line width=0.75}
The convergents $1, \frac32, \frac75, \frac{17}{12}, \frac{41}{29}, \dots$ of $\sqrt 2 = [1; 2, 2, 2, \dots]$ against $n$. The even ones lie below $\sqrt 2$ and the odd ones above, and the gaps shrink fast.
:::

::: proposition prop:cfr-alternating (The convergents alternate)
For irrational $x$, the even convergents increase and the odd convergents decrease, and
$$
\frac{p_0}{q_0} < \frac{p_2}{q_2} < \frac{p_4}{q_4} < \cdots < x < \cdots < \frac{p_5}{q_5} < \frac{p_3}{q_3} < \frac{p_1}{q_1} .
$$
:::

::: proof
By @prop:cfr-determinant, $p_n/q_n - p_{n-2}/q_{n-2} = (-1)^n a_n/(q_n q_{n-2})$, which is positive for even $n$ and negative for odd $n$. By @thm:cfr-error, $x - p_n/q_n$ has the sign of $(-1)^n$.
:::

::: figure fig:cfr-error {fig=t1-cfr-error width=0.95}
The error $|\pi - p_n/q_n|$ (orange) and the bound $1/q_n^2$ (blue) for $n = 0, \dots, 12$, on a log scale. At $n = 3$ the next partial quotient is $a_4 = 292$, so $q_4 \approx 292\, q_3$ and the convergent $355/113$ is far better than $1/q_3^2$.
:::

Conversely, every sequence of integers $a_0$, $a_1, a_2, \dots \geq 1$ is the expansion of exactly one irrational number. The even and odd convergents of the sequence close in on one number $x$ from both sides, and the expansion of $x$ gives back the $a_n$ [@hardy2008, Chapter 10]. So the infinite simple continued fractions and the irrational numbers match one to one.

## The golden ratio

The simplest infinite expansion has all $a_n = 1$. Its value $\varphi = [1; 1, 1, \dots]$ satisfies $\varphi = 1 + 1/\varphi$, so $\varphi^2 = \varphi + 1$ and $\varphi = (1 + \sqrt 5)/2$, the golden ratio. With $a_n = 1$ the recurrence is the Fibonacci recurrence, so $p_n = F_{n+2}$ and $q_n = F_{n+1}$, and the convergents are $\frac11, \frac21, \frac32, \frac53, \frac85, \dots$. The determinant identity becomes Cassini's identity $F_{n+2} F_n - F_{n+1}^2 = (-1)^{n+1}$. The same holds for $1/\varphi = (\sqrt 5 - 1)/2 = [0; 1, 1, 1, \dots]$, with the convergents turned upside down. @fig:cfr-farey places them among all fractions with small denominators.

::: figure fig:cfr-farey {fig=t1-cfr-farey width=0.95}
The fractions in $[0, 1]$ with denominator $q \leq 8$, each at height $q$, and the convergents $\frac01, \frac11, \frac12, \frac23, \frac35, \frac58$ of $(\sqrt 5 - 1)/2$ as a path. From $\frac11$ on, each convergent is the nearest fraction to the line among those at its height and above.
:::

Similarly $\sqrt 2 + 1 = 2 + (\sqrt 2 - 1) = 2 + 1/(\sqrt 2 + 1)$, so $\sqrt 2 + 1 = [2; 2, 2, \dots]$ and $\sqrt 2 = [1; 2, 2, 2, \dots]$. The convergents $p_n/q_n$ of $\sqrt 2$ satisfy $p_n^2 - 2 q_n^2 = (-1)^{n+1}$: $1 - 2 = -1$, $9 - 8 = 1$, $49 - 50 = -1$, and so on. Chapter 8 starts from this.

::: check chk:cfr-infinite
1. Find the expansion of $\sqrt 2 - 1$ and of $1/\sqrt 2$.
2. Use @thm:cfr-error to bound $|\sqrt 2 - 41/29|$ from above and below.
3. Which of the convergents $1, \frac32, \frac75, \frac{17}{12}$ of $\sqrt 2$ are larger than $\sqrt 2$?
:::
