---
title: The greatest common divisor
---

Do the polynomials
$$ p(x) = x^3 - 2x^2 - 5x + 6 \qquad \text{and} \qquad s(x) = x^3 - 6x^2 + 11x - 6 $$
have a common root? There is a way that needs no factoring. If a number $a$ is a root of both, then it is a root of their difference too:
$$ p(x) - s(x) = 4x^2 - 16x + 12 = 4\left(x^2 - 4x + 3\right) = 4(x - 1)(x - 3). $$
So a common root can only be 1 or 3. A test shows that $p$ and $s$ are 0 at both numbers, so the common roots are 1 and 3.

The same idea finds the greatest common divisor of whole numbers. A common divisor of 91 and 35 also divides $91 - 2 \cdot 35 = 21$. So we may replace the pair 91, 35 by the smaller pair 35, 21, and so on. In this section we do the same with polynomials.

## Common divisors

A polynomial $g \ne 0$ *divides* a polynomial $p$ if $p = g\,u$ for a polynomial $u$, that is, if $p$ is divisible by $g$. A *common divisor* of $p$ and $s$ is a polynomial that divides both. Each number $c \ne 0$ divides every polynomial, since $p = c \cdot \frac{1}{c}p$. And if $g$ divides $p$, so does $c\,g$. So we fix one common divisor of each degree with a rule: its leading coefficient is 1.

::: definition def:pdiv-gcd (Greatest common divisor)
Let $p$ and $s$ be polynomials, not both 0. The **greatest common divisor of two polynomials** $p$ and $s$ is the monic common divisor of $p$ and $s$ with the largest degree. We write it $\gcd(p, s)$.
:::

"Greatest" here means "of the largest degree". @thm:pdiv-euclid shows that only one polynomial has this property.

For the opening pair, $x - 1$, $x - 3$ and $x^2 - 4x + 3$ are monic common divisors, since $p = \left(x^2 - 4x + 3\right)(x + 2)$ and $s = \left(x^2 - 4x + 3\right)(x - 2)$. A common divisor of degree 3 would be a number times $p$ and a number times $s$, and $p$ is not a number times $s$. So $\gcd(p, s) = x^2 - 4x + 3$.

::: example ex:pdiv-not-gcd
The polynomial $2x^2 - 8x + 6$ divides $p$ and $s$, and it has the largest degree 2. But it is not the greatest common divisor, because it is not monic.
:::

## The Euclidean algorithm

The next lemma is the step of the algorithm. It holds for any polynomials, also when $r$ is not the remainder.

::: lemma lem:pdiv-same-divisors (Division keeps the common divisors)
Let $p$, $s$, $q$ and $r$ be polynomials with $p = s\,q + r$. Then the common divisors of $p$ and $s$ are the same as the common divisors of $s$ and $r$.
:::

::: proof
Let $g$ divide $p$ and $s$: $p = g\,u$ and $s = g\,v$. Then $r = p - s\,q = g\,u - g\,v\,q = g\,(u - v\,q)$, so $g$ divides $r$. So $g$ is a common divisor of $s$ and $r$.

Now let $g$ divide $s$ and $r$: $s = g\,v$ and $r = g\,w$. Then $p = s\,q + r = g\,(v\,q + w)$, so $g$ divides $p$. So $g$ is a common divisor of $p$ and $s$.
:::

::: theorem thm:pdiv-euclid (The Euclidean algorithm)
Let $p$ and $s$ be polynomials with $s \ne 0$. Divide $p$ by $s$ with the remainder $r_1$. If $r_1 \ne 0$, divide $s$ by $r_1$ with the remainder $r_2$. If $r_2 \ne 0$, divide $r_1$ by $r_2$ with the remainder $r_3$, and so on.

1. After at most (degree of $s$) $+ 1$ divisions, a remainder is 0.
2. Let $g$ be the last remainder that is not 0 (or $g = s$ if $r_1 = 0$). Then $g$ divides $p$ and $s$, and every common divisor of $p$ and $s$ divides $g$.
3. $\gcd(p, s)$ is $g$ divided by its leading coefficient, and it is the only monic common divisor of the largest degree.
:::

::: proof
1. By @thm:pdiv-division, the degrees of $s$, $r_1$, $r_2$, ... fall by at least 1 at each step, while the remainders are not 0. A degree is at least 0, so after at most (degree of $s$) $+ 1$ steps a remainder is 0.

2. Write $r_{-1} = p$ and $r_0 = s$. Then the divisions are $r_{j-2} = r_{j-1}\,q_j + r_j$ for $j = 1, 2, \ldots$, and $g = r_k$ is the last remainder that is not 0, so $r_{k-1} = g\,q_{k+1} + 0$. By @lem:pdiv-same-divisors, used once for each division, the pairs
$$ (p, s), \ (s, r_1), \ (r_1, r_2), \ \ldots, \ (r_{k-1}, g) $$
all have the same common divisors. Since $r_{k-1} = g\,q_{k+1}$, a polynomial divides both $r_{k-1}$ and $g$ exactly when it divides $g$. So the common divisors of $p$ and $s$ are the polynomials that divide $g$. Since $g = g \cdot 1$, the polynomial $g$ is one of them.

3. Let $h$ be a common divisor of $p$ and $s$. By part 2, $g = h\,u$ for a polynomial $u$, and $u \ne 0$ because $g \ne 0$. By @prop:poly-degree-product, the degree of $g$ is the degree of $h$ plus the degree of $u$. So the degree of $h$ is at most the degree of $g$, and $g$ has the largest degree among the common divisors. If $h$ also has this largest degree, then $u$ is a number $c \ne 0$, and $h = \frac{1}{c}g$. This $h$ is monic only when $c$ is the leading coefficient of $g$. So exactly one common divisor of the largest degree is monic.
:::

We may multiply a remainder by a number that is not 0 before the next division. This keeps the common divisors and can remove fractions.

::: example ex:pdiv-euclid-cubics
For $p(x) = x^3 - 2x^2 - 5x + 6$ and $s(x) = x^3 - 6x^2 + 11x - 6$, the first division is
$$ p = 1 \cdot s + \left(4x^2 - 16x + 12\right). $$
The second division is $s$ by $4x^2 - 16x + 12$:
$$ s = \left(\tfrac{1}{4}x - \tfrac{1}{2}\right)\left(4x^2 - 16x + 12\right) + 0. $$
So $g = 4x^2 - 16x + 12$, and $\gcd(p, s) = x^2 - 4x + 3$. @fig:pdiv-euclid shows the falling degrees next to the same algorithm for 91 and 35.
:::

::: figure fig:pdiv-euclid {fig=s17-pdiv-euclid width=1}
The Euclidean algorithm. (a) For 91 and 35, the remainders 21, 14, 7 and 0 get smaller, and the last one that is not 0 is $\gcd(91, 35) = 7$. (b) For $p$ and $s$ of @ex:pdiv-euclid-cubics, the degrees 3, 3, 2 fall, and the next remainder is 0.
:::

::: example ex:pdiv-euclid-coprime
Let $p(x) = x^3 + x + 1$ and $s(x) = x^2 + 1$. Then $x^3 + x + 1 = \left(x^2 + 1\right)x + 1$, so $r_1 = 1$. Next, $x^2 + 1 = 1 \cdot \left(x^2 + 1\right) + 0$. So $g = 1$ and $\gcd(p, s) = 1$. The two polynomials have no common divisor of degree 1 or more.
:::

## Common roots

Now we prove what the opening of the section suggested.

::: proposition prop:pdiv-common-roots (Common roots)
Let $p$ and $s$ be polynomials, with $s \ne 0$. A number $a$ is a root of both $p$ and $s$ exactly when $a$ is a root of $\gcd(p, s)$.
:::

::: proof
Let $g$ be the last remainder that is not 0 in @thm:pdiv-euclid. The gcd is $g$ divided by a number, so it has the same roots as $g$.

Let $a$ be a root of $g$. By @thm:pdiv-euclid, $g$ divides $p$: $p = g\,u$. By @prop:poly-value-product, $p(a) = g(a)\,u(a) = 0 \cdot u(a) = 0$. In the same way $s(a) = 0$.

Now let $a$ be a root of $p$ and of $s$. The first division gives $r_1 = p - s\,q_1$, so $r_1(a) = p(a) - s(a)\,q_1(a) = 0$. The second division gives $r_2 = s - r_1\,q_2$, so $r_2(a) = 0$ too. In this way, each remainder of the algorithm has the value 0 at $a$, and so does the last one that is not 0, which is $g$.
:::

@fig:pdiv-gcd-roots shows the graphs of the opening pair and of their greatest common divisor. In @ex:pdiv-euclid-coprime the gcd is 1, which has no roots, so $x^3 + x + 1$ and $x^2 + 1$ have no common root.

::: figure fig:pdiv-gcd-roots {fig=s17-pdiv-gcd-roots width=0.8}
The graphs of $p(x) = x^3 - 2x^2 - 5x + 6$ and $s(x) = x^3 - 6x^2 + 11x - 6$, and dashed, the graph of their greatest common divisor $x^2 - 4x + 3$. The marked common roots 1 and 3 are the roots of the gcd.
:::

::: pitfall pit:pdiv-gcd-values
The greatest common divisor of two polynomials is not the greatest common divisor of their values. The polynomials $x^2 + 1$ and $x^2 + 3$ have the gcd 1, since $x^2 + 3 = 1 \cdot \left(x^2 + 1\right) + 2$ and the number 2 divides $x^2 + 1$. But at $x = 1$ their values 2 and 4 have the gcd 2.
:::

::: check chk:pdiv-gcd
1. Find $\gcd\left(x^2 - 1, \ x^2 + x - 2\right)$ with the Euclidean algorithm.
2. Find the common roots of $x^2 - 5x + 6$ and $x^2 - 7x + 12$.
3. True or false: if $\gcd(p, s) = 1$, then $p$ and $s$ have no common root.
4. Is $2x - 2$ the greatest common divisor of $x^2 - 1$ and $x^2 + x - 2$?
:::
