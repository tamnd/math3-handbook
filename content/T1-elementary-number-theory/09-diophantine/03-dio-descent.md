---
title: Infinite descent
---

Fermat called his favourite method **infinite descent**. To show that an equation has no solution in positive integers, one shows that each solution gives another with a smaller positive integer attached to it. The solutions would then form an endless chain of smaller and smaller positive integers, as in @fig:dio-descent, and no such chain exists.

::: figure fig:dio-descent {fig=t1-dio-descent width=0.7}
Descent in a picture. A solution with $z_0$ gives a solution with $z_1 < z_0$, which gives $z_2 < z_1$, and so on. The steps cannot go below $z = 1$, so the first solution cannot exist.
:::

::: proposition prop:dio-descent (The principle of descent)
Let $S$ be a set of solutions of an equation, and let $h$ assign a positive integer to each solution in $S$. If for every solution $s \in S$ there is a solution $s' \in S$ with $h(s') < h(s)$, then $S$ is empty.
:::

::: proof
If $S$ were not empty, the set of values $h(s)$ would have a least element by the [[well-ordering-principle|well-ordering principle]], say $h(s_0)$. The solution $s_0'$ would have a smaller value, a contradiction.
:::

::: lean prop:dio-descent
:::

A first example: $\sqrt 2$ is irrational. Suppose $\sqrt 2 = p/q$ with positive integers $p$ and $q$. Since $1 < \sqrt 2 < 2$, we have $q < p < 2q$. A short computation gives
$$
\sqrt 2 = \frac{2q - p}{p - q} ,
$$
and $0 < p - q < q$. So every representation has another with a smaller denominator, and @prop:dio-descent ends the matter.

## The equation $x^4 + y^4 = z^2$

::: theorem thm:dio-fermat-four (Fermat)
The equation $x^4 + y^4 = z^2$ has no solution in positive integers.
:::

::: proof
Suppose $(x, y, z)$ is a solution in positive integers. We build one with a smaller $z$, and @prop:dio-descent finishes the proof.

If a prime $p$ divides $x$ and $y$, then $p^4$ divides $z^2$, so $p^2$ divides $z$, and $(x/p, y/p, z/p^2)$ is a solution with smaller $z$. So we may assume $\gcd(x, y) = 1$. Then $(x^2, y^2, z)$ is a primitive Pythagorean triple. Exchanging $x$ and $y$ if needed, $y$ is even, and by @thm:dio-pythagorean
$$
x^2 = m^2 - n^2, \qquad y^2 = 2mn, \qquad z = m^2 + n^2
$$
with coprime $m > n > 0$ of opposite parity. If $m$ were even and $n$ odd, then $x^2 = m^2 - n^2 \equiv -1 \pmod 4$, which is impossible. So $m$ is odd and $n$ is even.

Now $x^2 + n^2 = m^2$ with $\gcd(m, n) = 1$, so $(x, n, m)$ is a primitive triple with $n$ even. Again by @thm:dio-pythagorean, $n = 2rs$ and $m = r^2 + s^2$ with coprime $r > s > 0$. Then
$$
y^2 = 2mn = 4 rs (r^2 + s^2) .
$$
The three factors $r$, $s$ and $r^2 + s^2$ are pairwise coprime, and their product is the square $(y/2)^2$. So each is a square: $r = u^2$, $s = v^2$ and $r^2 + s^2 = w^2$ with positive integers $u, v, w$. This gives $u^4 + v^4 = w^2$, a new solution. Its size is $w \leq w^2 = m \leq m^2 < m^2 + n^2 = z$.
:::

::: lean thm:dio-fermat-four
:::

Since $x^4 + y^4 = z^4 = (z^2)^2$ would be a solution of $x^4 + y^4 = Z^2$, we get the case $n = 4$ of Fermat's last theorem (@sec:dio-flt).

::: proposition prop:dio-flt4 (Fermat's last theorem for $n = 4$)
The equation $x^4 + y^4 = z^4$ has no solution in positive integers. The same holds for $x^n + y^n = z^n$ whenever $4$ divides $n$.
:::

::: proof
The first claim follows from @thm:dio-fermat-four with $Z = z^2$. If $n = 4k$, then a solution of $x^n + y^n = z^n$ gives the solution $(x^k, y^k, z^k)$ of the first equation.
:::

::: lean prop:dio-flt4
:::

## Fermat's right triangle theorem

A positive integer $n$ is a **congruent number** if it is the area of a right triangle whose three sides are rational. The triangle $3, 4, 5$ shows that 6 is congruent. Scaling a triangle by $1/k$ divides the area by $k^2$, so $n$ and $nk^2$ are congruent together. @fig:dio-right-triangle shows that 5 and 7 are congruent as well, with less obvious triangles.

::: figure fig:dio-right-triangle {fig=t1-dio-right-triangle width=0.95}
Right triangles with rational sides and areas 6, 5 and 7, drawn to one scale. The legs of the second are $3/2$ and $20/3$, and those of the third are $24/5$ and $35/12$.
:::

Is 1 a congruent number? Fermat proved that it is not, in a note in his copy of Diophantus. It is the one complete proof by descent that he left [@weil1984]. The proof needs a companion to @thm:dio-fermat-four.

::: lemma lem:dio-four-minus
The equation $x^4 - y^4 = z^2$ has no solution in positive integers.
:::

::: proof
Let $(x, y, z)$ be a solution in positive integers. As before we may assume $\gcd(x, y) = 1$, and then $(z, y^2, x^2)$ is a primitive triple: $z^2 + (y^2)^2 = (x^2)^2$. We find a solution with a smaller $x$.

If $y$ is odd, then by @thm:dio-pythagorean $y^2 = m^2 - n^2$ and $x^2 = m^2 + n^2$ for some $m > n > 0$. Multiplying, $m^4 - n^4 = (xy)^2$. This is a solution with $m < x$.

If $y$ is even, then $y^2 = 2mn$ and $x^2 = m^2 + n^2$, with $m$ and $n$ coprime and of opposite parity. Since $2mn$ is a square, the odd one of $m, n$ is a square $P^2$ and the even one is twice a square. Now $(m, n, x)$ is a primitive triple, so its even leg is $2pq$ and its odd leg is $p^2 - q^2$, with coprime $p$ and $q$. The even leg is twice a square, so $pq$ is a square and $p = P_1^2$, $q = Q_1^2$. The odd leg gives $P^2 = P_1^4 - Q_1^4$, a solution with $P_1 \leq p < p^2 + q^2 = x$.
:::

::: theorem thm:dio-right-triangle (Fermat's right triangle theorem)
No right triangle with rational sides has an area equal to the square of a rational number. In particular, no square is a congruent number.
:::

::: proof
Suppose a right triangle with rational sides has area $r^2$ with $r$ rational. Multiplying the sides by a common denominator, and then dividing by their gcd, multiplies the area by a rational square. So we may assume the sides form a primitive triple $(a, b, c)$ with $ab/2$ a square. By @thm:dio-pythagorean,
$$
\frac{ab}{2} = mn(m - n)(m + n) .
$$
The four factors are pairwise coprime: $m$ and $n$ are coprime of opposite parity, so $m \pm n$ are odd, and a common divisor of $m + n$ and $m - n$ divides $2m$ and $2n$. Their product is a square, so each is a square: $m = X^2$, $n = Y^2$ and $m^2 - n^2 = (m + n)(m - n) = W^2$. Then $X^4 - Y^4 = W^2$ with positive integers, which @lem:dio-four-minus rules out.
:::

Deciding which integers are congruent is a hard problem. It is tied to the rational points of the curve $y^2 = x^3 - n^2 x$, a theme of T4.

::: check chk:dio-descent
1. Check the identity $\sqrt 2 = (2q - p)/(p - q)$ for $p/q = \sqrt 2$.
2. Check that the triangle with legs $24/5$ and $35/12$ has hypotenuse $337/60$ and area 7.
3. Why does @prop:dio-flt4 reduce Fermat's last theorem to the exponents $n = 4$ and $n$ an odd prime?
:::
