---
title: The first gaps
---

Which numbers are values of $1/k(\xi)$? By Hurwitz's theorem none is less than $\sqrt5$. We shall see that the values do not fill an interval from there on.

::: definition def:dcfr-lagrange-spectrum (Lagrange spectrum)
The **Lagrange spectrum** is the set of the numbers $1/k(\xi)$, where $\xi$ runs through the irrational numbers with $k(\xi) > 0$.
:::

By @ex:dcfr-constants it contains $\sqrt5$, $\sqrt8$, $\sqrt{221}/5$ and $\sqrt{12}$. The word spectrum here means a set of values. It has no connection with the spectrum of an operator.

## Quadratic forms

Markov came to the same numbers from another question. Let $f(x, y) = \alpha x^2 + \beta xy + \gamma y^2$ have real coefficients and the discriminant $D = \beta^2 - 4\alpha\gamma > 0$. How small can $\lvert f\rvert$ be at integer points, compared with $\sqrt D$?

::: definition def:dcfr-markov-spectrum (Markov spectrum)
For a form $f$ as above let $m(f)$ be the greatest lower bound of $\lvert f(x, y)\rvert$ over the integer points $(x, y) \neq (0, 0)$. The **Markov spectrum** is the set of the numbers $\sqrt D/m(f)$ over all $f$ with $D > 0$ and $m(f) > 0$.
:::

The lower limit $k(\xi)$ looks at large $q$ only, and $m(f)$ looks at all integer points. For forms with integer coefficients this makes no difference.

::: proposition prop:dcfr-form (Quadratic irrationals and forms) {lean="none: Mathlib has no approximation constant"}
Let $f(x, y) = Ax^2 + Bxy + Cy^2$ have integer coefficients, and let $D = B^2 - 4AC > 0$ be no square. If $f(\xi, 1) = 0$, then $k(\xi) = m(f)/\sqrt D$. So $1/k(\xi)$ lies in the Markov spectrum for each quadratic irrational $\xi$.
:::

::: proof
Let $\xi'$ be the other root. Then $A \neq 0$, $f(p, q) = A(p - q\xi)(p - q\xi')$ and $\lvert A\rvert\,\lvert\xi - \xi'\rvert = \sqrt D$. The values of $\lvert f\rvert$ at integer points other than $0$ are positive integers, so $m(f) \geq 1$ is attained.

First let $p$ be the integer nearest to $q\xi$, with $q \geq 1$. Since $p - q\xi' = q(\xi - \xi') + (p - q\xi)$,
$$ m(f) \leq \lvert f(p, q)\rvert \leq \lVert q\xi\rVert\,\bigl(q\sqrt D + \lvert A\rvert\bigr) . $$
Divide by $\sqrt D + \lvert A\rvert/q$ and let $q \to \infty$. This gives $k(\xi) \geq m(f)/\sqrt D$.

For the other inequality we repeat the smallest value infinitely often. Let $\lvert f(x_0, y_0)\rvert = m(f)$, and let $T + U\sqrt D > 1$ with $T^2 - DU^2 = 1$ (@thm:pell-existence). From $\sqrt D = \pm(2A\xi + B)$ and $A\xi^2 + B\xi + C = 0$ we get $\sqrt D\,\xi = \pm(-B\xi - 2C)$. So the set of the numbers $x - y\xi$ with integers $x, y$ is closed under multiplication by $\sqrt D$, and by $\varepsilon = T - U\sqrt D$. For $n \geq 1$ put $x_n - y_n\xi = \varepsilon^n(x_0 - y_0\xi)$. The conjugate equation is $x_n - y_n\xi' = \varepsilon^{-n}(x_0 - y_0\xi')$. Multiply the two and $A$ to see that $f(x_n, y_n) = f(x_0, y_0)$.

Here $0 < \varepsilon < 1$, so $x_n - y_n\xi \to 0$ without being $0$. Hence $\lvert y_n\rvert \to \infty$, and $\lvert x_n - y_n\xi\rvert = \lVert y_n\xi\rVert$ for large $n$. Then
$$ m(f) = \lvert A\rvert\,\lVert y_n\xi\rVert\,\bigl\lvert y_n(\xi - \xi') + (x_n - y_n\xi)\bigr\rvert, $$
and the right side is $\lvert y_n\rvert\,\lVert y_n\xi\rVert\sqrt D$ plus a term that tends to $0$. So $k(\xi) \leq m(f)/\sqrt D$.
:::

For example $x^2 - xy - y^2$ has $D = 5$ and takes the value $1$, so $k(\varphi) = 1/\sqrt5$ again. The form $5x^2 - 9xy - 7y^2$ has $D = 221$ and the root $[\overline{2; 2, 1, 1}]$. By @ex:dcfr-constants the smallest value of $\lvert f\rvert$ is $5$, for example at $(1, 0)$.

For numbers that are not quadratic it is also true that $1/k(\xi)$ lies in the Markov spectrum [@cusickflahive1989, Chapter 3]. We do not need it.

## The two smallest values

::: theorem thm:dcfr-first-two (The two smallest values) {lean="none: Mathlib has no approximation constant"}
Let $\xi$ be irrational, and let $\varphi = \frac{1+\sqrt5}{2}$.

1. If $\xi$ is equivalent to $\varphi$, then $1/k(\xi) = \sqrt5$.
2. If $\xi$ is equivalent to $\sqrt2$, then $1/k(\xi) = \sqrt8$.
3. In all other cases $1/k(\xi) \geq \frac{17}{6} > \sqrt8$.

So $\sqrt5$ is the least element of the Lagrange spectrum, $\sqrt8$ is the next one, and there is nothing between them.
:::

The plan of the proof: if the large partial quotients do not appear, then the list consists of $1$ and $2$ from some place on. Either it is constant, and we know the value, or it has a $2$ beside a $1$ infinitely often. Then we estimate the sum of @prop:dcfr-constant there.

::: proof
The first two statements follow from @cor:dcfr-same-constant and @ex:dcfr-constants. Now let $\xi$ be equivalent neither to $\varphi$ nor to $\sqrt2$. We write $S_n = x_{n+1} + q_{n-1}/q_n$, so $1/k(\xi) = \limsup S_n$.

If $a_{n+1} \geq 3$ for infinitely many $n$, then $S_n > x_{n+1} > 3$ for these $n$, and $1/k(\xi) \geq 3$.

Otherwise $a_n \leq 2$ from some place on. If all $a_n$ with large $n$ are $1$, then a complete quotient of $\xi$ is $[1; 1, 1, \dots] = \varphi$, and $\xi$ is equivalent to $\varphi$. If all $a_n$ with large $n$ are $2$, then a complete quotient is $[2; 2, 2, \dots] = 1 + \sqrt2$, and $\xi$ is equivalent to $\sqrt2$. Both cases are excluded. So $1$ and $2$ both occur infinitely often, and there are infinitely many $n$ with $a_{n+1} = 2$ and $a_{n+2} = 1$.

For such a large $n$ we have $x_{n+2} < 2$, so $x_{n+1} = 2 + 1/x_{n+2} > \frac52$. And $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1] < a_n + 1 \leq 3$, so $q_{n-1}/q_n > \frac13$. Therefore $S_n > \frac52 + \frac13 = \frac{17}{6}$ infinitely often, and $1/k(\xi) \geq \frac{17}{6}$. Finally $\bigl(\frac{17}{6}\bigr)^2 = \frac{289}{36} > 8$.
:::

The third value is $\sqrt{221}/5$ (@exr:dcfr-third). Markov found all values below $3$, and the next section describes them (@fig:dcfr-spectrum).

::: figure fig:dcfr-spectrum {fig=t8-dcfr-spectrum width=1.0}
Above: the values below $3$, for $m = 1, 2, 5, 13, 29, \dots$, in the next section. They crowd at $3$. Below: a longer part of the line. From $6$ on every number is a value of $1/k(\xi)$ (@rem:dcfr-hall-ray). Between $3$ and $6$ the picture shows only $\sqrt{12}$ and $\sqrt{13}$.
:::

::: check chk:dcfr-spectrum
1. Find $1/k(\xi)$ for $\xi = \frac{1}{7 + \varphi}$ and for $\xi = \sqrt2 + \frac12$. For the second number use @prop:dcfr-form.
2. Show that every number in the Lagrange spectrum that is greater than $3$ and less than $4$ comes from a $\xi$ with $a_n \leq 3$ for all large $n$.
3. Where does the proof of @thm:dcfr-first-two use that $n$ is large?
:::
