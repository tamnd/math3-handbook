---
title: One function, four orders
---

## The order at a point

Let $f \neq 0$ be a rational function over $\mathbb{C}$, and let $a \in \mathbb{C}$. We take all factors $t - a$ out of the numerator and the denominator:
$$ f = (t - a)^n \cdot \frac gh , \qquad g(a) \neq 0, \quad h(a) \neq 0 . $$ {#eq:labs-order-at-point}
The exponent $n \in \mathbb{Z}$ is the *order* of $f$ at $a$, written $\operatorname{ord}_a(f)$. It is positive at a zero, negative at a pole, and $0$ at all other points. At infinity we put $t = \frac 1u$ and take the order at $u = 0$.

::: example ex:labs-four-orders (The orders of $\frac{t^2 - 1}{t^3}$)
Let $f = \frac{t^2 - 1}{t^3} = \frac{(t - 1)(t + 1)}{t^3}$. The formula shows $\operatorname{ord}_1(f) = \operatorname{ord}_{-1}(f) = 1$ and $\operatorname{ord}_0(f) = -3$. At infinity
$$ f = \Bigl(\frac{1}{u^2} - 1\Bigr)u^3 = u(1 - u^2) , $$
so $\operatorname{ord}_\infty(f) = 1$. The sum of all orders is $1 + 1 - 3 + 1 = 0$.
:::

This is no accident. If $f = \frac gh$ with polynomials $g$ and $h$, then the substitution $t = \frac 1u$ gives $\operatorname{ord}_\infty(f) = \deg h - \deg g$. The orders at the finite points add up to $\deg g - \deg h$, because a polynomial of degree $n$ over $\mathbb{C}$ has $n$ zeros with multiplicity. So the sum is $0$ for every $f \neq 0$.

## The same list for a number

For a rational number $x \neq 0$ the primes take the role of the points. We write $x = p^n\frac ab$ with integers $a$ and $b$ that are not divisible by $p$, and $n = v_p(x)$ is the order of $x$ at $p$. The number $\frac{50}{3}$ has the order $1$ at $2$, the order $2$ at $5$, and the order $-1$ at $3$.

The orders of a number do not add up to $0$. The sum has to be weighted, since a factor $5$ makes a number larger than a factor $2$ does. The right weight is $\log p$:
$$ \sum_p v_p(x) \log p = \log \lvert x \rvert_\infty . $$
We bring the right side to the left, and the usual size of $x$ becomes one more place. In terms of $\lvert x \rvert_p = p^{-v_p(x)}$ the equation is the product formula, $\lvert x \rvert_\infty \prod_p \lvert x \rvert_p = 1$. For functions we can do the same. We fix a number $c > 1$ and set $\lvert f \rvert_a = c^{-\operatorname{ord}_a(f)}$. Then the product over all points, with infinity, is $1$.

| | numbers | functions |
| --- | --- | --- |
| field | $\mathbb{Q}$ | $\mathbb{C}(t)$ |
| ring | $\mathbb{Z}$ | $\mathbb{C}[t]$ |
| place in the ring | prime $p$ | point $a$, that is, the prime $t - a$ |
| size at this place | $\lvert x \rvert_p = p^{-v_p(x)}$ | $\lvert f \rvert_a = c^{-\operatorname{ord}_a(f)}$ |
| place outside the ring | $\lvert x \rvert_\infty$ | $\lvert f \rvert_\infty = c^{\deg g - \deg h}$ |
| relation | product is $1$ | product is $1$ |

The last two rows hide a difference. The function $\lvert f \rvert_\infty$ satisfies the strong triangle inequality, like all the others. The substitution $t \mapsto \frac 1t$ is an automorphism of $\mathbb{C}(t)$ that exchanges the places $0$ and $\infty$, so infinity is a point like every other point. The field $\mathbb{Q}$ has no automorphism except the identity, and its place $\infty$ is archimedean. It stays different from all primes.

## Four questions

The list raises four questions, and they are the program of this chapter.

1. What is a place of a field that is not $\mathbb{Q}$? @sec:labs-definition gives the definition, and @sec:labs-geometry and @sec:labs-valuation describe one place at a time.
2. The product formula ties all places together. Is there also a relation between finitely many of them? @sec:labs-approximation shows that there is none. The sizes at finitely many places can be chosen freely.
3. Which places does $k(t)$ have, for example over $\mathbb{F}_2$, where $t^2 + t + 1$ has no zero? The answer is in @sec:labs-rational-functions. @sec:labs-gauss-norm shows how many more places appear as soon as $k$ itself has a place.
4. Why does the word "archimedean" occur only for the usual absolute value? @sec:labs-archimedean proves that a complete field with such a place is $\mathbb{R}$ or $\mathbb{C}$.

::: check chk:labs-opening
1. Find all orders of $\frac{t}{t^2 + 1}$ over $\mathbb{C}$, and check the sum.
2. Over $\mathbb{R}$ the function $\frac{1}{t^2 + 1}$ has no pole at a real point. What is the sum of its orders at the real points and at infinity? Which place is missing, and with which weight?
3. Find a rational number with $v_2(x) = 3$, $v_3(x) = -1$ and $v_p(x) = 0$ for all other primes. How many are there?
:::
