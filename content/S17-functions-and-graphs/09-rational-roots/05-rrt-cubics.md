---
title: Cubics without rational roots
---

The search of Section 3 can end with no root, as for $x^3 - 3x + 1$. For a quadratic, the formula of S15 (@thm:qf-formula) gives the roots with a square root. Is there a formula of this kind for each cubic? In the sixteenth century, mathematicians in Italy found one, with square roots and cube roots. The notes at the end of the chapter tell the story. In this section we derive the formula for a special form of cubic, and we compare it with the search for rational roots.

We use real cube roots. Each real number $c$ has exactly one real number $u$ with $u^3 = c$, and we write $u = \sqrt[3]{c}$. For example, $\sqrt[3]{-8} = -2$, because $(-2)^3 = -8$.

## Removing the square term

::: definition def:rrt-depressed (Depressed cubic)
A **depressed cubic** is a polynomial $t^3 + pt + q$, with the leading coefficient 1 and no term in $t^2$.
:::

In this section the letters $p$ and $q$ are the two coefficients of a depressed cubic, not a numerator and a denominator. The next proposition shows that each cubic equation can be changed into a depressed one. The idea is the same as completing the square for a quadratic in S15.

::: proposition prop:rrt-depress (Each cubic can be depressed)
Let $a \ne 0$, and let $h = \frac{b}{3a}$. The substitution $x = t - h$ changes $ax^3 + bx^2 + cx + d$ into $a\left(t^3 + pt + q\right)$ for some numbers $p$ and $q$.
:::

::: proof
We expand $(t - h)^3 = t^3 - 3ht^2 + 3h^2t - h^3$ and $(t - h)^2 = t^2 - 2ht + h^2$. In
$$ a(t - h)^3 + b(t - h)^2 + c(t - h) + d $$
the term $t^3$ comes only from the first part, with the coefficient $a$. The terms in $t^2$ come from the first two parts, with the coefficient $-3ah + b$. For $h = \frac{b}{3a}$ this is $-b + b = 0$. So the result is $at^3 + Pt + Q$ for some numbers $P$ and $Q$. With $p = \frac{P}{a}$ and $q = \frac{Q}{a}$ it is $a\left(t^3 + pt + q\right)$.
:::

The roots $x$ of the cubic and the roots $t$ of the depressed cubic are linked by $x = t - h$. So if we solve the depressed cubic, we solve the cubic.

::: example ex:rrt-depress-example (A depressed cubic)
Let $f(x) = x^3 - 6x^2 + 18x - 40$. Here $h = \frac{-6}{3} = -2$, so we put $x = t + 2$:
$$ (t + 2)^3 - 6(t + 2)^2 + 18(t + 2) - 40 = \left(t^3 + 6t^2 + 12t + 8\right) - \left(6t^2 + 24t + 24\right) + 18t + 36 - 40. $$
The terms in $t^2$ cancel, and we get $t^3 + 6t - 20$. So $p = 6$ and $q = -20$.
:::

## The formula of Cardano

Where does a formula for $t^3 + pt + q$ come from? Try $t = u + v$ with two unknown numbers $u$ and $v$. By the binomial expansion,
$$ (u + v)^3 = u^3 + v^3 + 3uv(u + v). $$
So $t = u + v$ is a root of $t^3 - 3uv\,t - \left(u^3 + v^3\right)$. This is our cubic if $uv = -\frac{p}{3}$ and $u^3 + v^3 = -q$. Then $u^3$ and $v^3$ have the sum $-q$ and the product $-\left(\frac{p}{3}\right)^3$. By the formulas of Vieta (@thm:vieta-formulas), they are the roots of the quadratic $z^2 + qz - \left(\frac{p}{3}\right)^3$. The quadratic formula gives
$$ z = -\frac{q}{2} \pm \sqrt{D}, \qquad D = \left(\frac{q}{2}\right)^2 + \left(\frac{p}{3}\right)^3. $$
This search suggests the formula. The theorem states it, and its proof checks it directly.

::: theorem thm:rrt-cardano (The formula of Cardano)
Let $p$ and $q$ be real numbers with $D = \left(\frac{q}{2}\right)^2 + \left(\frac{p}{3}\right)^3 \ge 0$. Then
$$ t_0 = \sqrt[3]{-\frac{q}{2} + \sqrt{D}} + \sqrt[3]{-\frac{q}{2} - \sqrt{D}} $$
is a root of $t^3 + pt + q$.
:::

::: proof
Let $u = \sqrt[3]{-\frac{q}{2} + \sqrt{D}}$ and $v = \sqrt[3]{-\frac{q}{2} - \sqrt{D}}$. Then $u^3 + v^3 = -q$, and
$$ (uv)^3 = u^3v^3 = \left(-\frac{q}{2} + \sqrt{D}\right)\left(-\frac{q}{2} - \sqrt{D}\right) = \left(\frac{q}{2}\right)^2 - D = -\left(\frac{p}{3}\right)^3 = \left(-\frac{p}{3}\right)^3. $$
Two real numbers with the same cube are equal. Indeed, if $a \ne b$, then
$$ a^3 - b^3 = (a - b)\left(a^2 + ab + b^2\right), \qquad a^2 + ab + b^2 = \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4}. $$
The last sum is positive, since it is 0 only for $a = b = 0$. So $a^3 \ne b^3$. Thus $uv = -\frac{p}{3}$. Now
$$ t_0^3 = (u + v)^3 = u^3 + v^3 + 3uv(u + v) = -q - p\,t_0, $$
so $t_0^3 + pt_0 + q = 0$.
:::

::: example ex:rrt-cardano-example (The formula hides an integer)
For $t^3 + 6t - 20$ we have $\frac{q}{2} = -10$ and $\frac{p}{3} = 2$, so $D = 100 + 8 = 108$. The formula gives
$$ t_0 = \sqrt[3]{10 + \sqrt{108}} + \sqrt[3]{10 - \sqrt{108}}. $$
A calculator gives about $2.732 - 0.732 = 2$. In fact $\sqrt{108} = 6\sqrt{3}$, and
$$ \left(1 + \sqrt{3}\right)^3 = 1 + 3\sqrt{3} + 9 + 3\sqrt{3} = 10 + 6\sqrt{3}, \qquad \left(1 - \sqrt{3}\right)^3 = 10 - 6\sqrt{3}. $$
So $t_0 = \left(1 + \sqrt{3}\right) + \left(1 - \sqrt{3}\right) = 2$, an integer. The search for rational roots finds it faster: $2^3 + 12 - 20 = 0$. For the cubic $x^3 - 6x^2 + 18x - 40$ of @ex:rrt-depress-example, the root is $x = t_0 + 2 = 4$. The search finds 4 among the divisors of 40 too.
:::

## One root or three

The formula gives one root. The factor theorem gives the others: divide by $t - t_0$ and solve a quadratic. For $D > 0$ the quadratic has no real root.

::: proposition prop:rrt-one-root (A positive D gives one real root)
If $D > 0$, then the number $t_0$ of @thm:rrt-cardano is the only real root of $t^3 + pt + q$.
:::

::: proof
Since $t_0^3 + pt_0 + q = 0$, we have $q = -t_0^3 - pt_0$. Expand the product and use this:
$$ (t - t_0)\left(t^2 + t_0t + t_0^2 + p\right) = t^3 + pt - t_0^3 - pt_0 = t^3 + pt + q. $$
A real root other than $t_0$ is a root of the quadratic factor. Its discriminant is $t_0^2 - 4\left(t_0^2 + p\right) = -3t_0^2 - 4p$. With $t_0 = u + v$ and $p = -3uv$ from the proof of the theorem, this is
$$ -3(u + v)^2 + 12uv = -3(u - v)^2. $$
If $D > 0$, then $u^3 - v^3 = 2\sqrt{D} \ne 0$, so $u \ne v$, and the discriminant is negative. By @thm:qf-discriminant, the quadratic has no real root.
:::

For $t^3 + 6t - 20 = (t - 2)\left(t^2 + 2t + 10\right)$, the quadratic factor has the discriminant $4 - 40 = -36$. So 2 is the only real root, as in @fig:rrt-cubics (a).

::: figure fig:rrt-cubics {fig=s17-rrt-cubics width=1}
(a) The graph of $t^3 + 6t - 20$, with $D = 108 > 0$, crosses the axis once, at 2. (b) The graph of $x^3 - 15x - 4$, with $D = -121 < 0$, crosses the axis three times: at 4 and at $-2 \pm \sqrt{3}$.
:::

::: example ex:rrt-negative-d (A non-example: a negative D)
Let $f(x) = x^3 - 15x - 4$. This is a depressed cubic with $p = -15$ and $q = -4$, so
$$ D = (-2)^2 + (-5)^3 = 4 - 125 = -121 < 0. $$
The formula needs $\sqrt{-121}$, which is not a real number. So @thm:rrt-cardano does not apply. But the search for rational roots works: the candidates are $\pm 1$, $\pm 2$ and $\pm 4$, and $f(4) = 64 - 60 - 4 = 0$. Synthetic division gives
$$ x^3 - 15x - 4 = (x - 4)\left(x^2 + 4x + 1\right), $$
and the quadratic formula gives the roots $-2 \pm \sqrt{3}$. So $f$ has three real roots, and the formula finds none of them. @fig:rrt-cubics (b) shows the graph.
:::

The cubic $x^3 - 3x + 1$ of @ex:rrt-monic has $D = \frac{1}{4} - 1 = -\frac{3}{4} < 0$ too. Its three real roots are irrational, so the search finds nothing, and the formula does not apply. In S23 the complex numbers give a meaning to $\sqrt{-121}$, and the formula works again. In @exr:rrt-negative-d you can try this for $x^3 - 15x - 4$.

::: pitfall pit:rrt-one-formula-root (The formula gives one root)
Let $f(t) = t^3 - 12t - 16$. Here $D = 64 - 64 = 0$, and the formula gives $t_0 = \sqrt[3]{8} + \sqrt[3]{8} = 4$. It is easy to stop here. But the factor theorem gives
$$ t^3 - 12t - 16 = (t - 4)\left(t^2 + 4t + 4\right) = (t - 4)(t + 2)^2, $$
so $-2$ is a root too. After the formula, always divide by $t - t_0$ and look at the quadratic.
:::

::: check chk:rrt-cubics
1. Put $x = t + 1$ into $x^3 - 3x^2 + 4x - 2$. Which depressed cubic do you get? Find a root of the cubic.
2. Compute $D$ for $t^3 - 6t + 4$. Can you use @thm:rrt-cardano? Find a rational root.
3. Show that $\left(1 + \sqrt{2}\right)^3 = 7 + 5\sqrt{2}$. Use it to compute the root that the formula gives for $t^3 + 3t - 14$.
:::
