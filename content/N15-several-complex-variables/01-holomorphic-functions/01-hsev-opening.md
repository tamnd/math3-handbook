---
title: One variable at a time
---

Let $g(x, y) = \frac{xy}{x^2 + y^2}$ for $(x, y) \ne (0, 0)$ and $g(0, 0) = 0$. On the line $y = tx$ without the origin the value is
$$ g(x, tx) = \frac{t}{1 + t^2} . $$ {#eq:hsev-real-slope}
It does not depend on $x$. For $t = 1$ it is $\frac12$, for $t = 2$ it is $\frac25$, and for $t = -1$ it is $-\frac12$. Since $1 + t^2 \ge 2 \lvert t \rvert$, all values lie between $-\frac12$ and $\frac12$. So $g$ is bounded, it is smooth in $x$ for each fixed $y$ and smooth in $y$ for each fixed $x$, and it is not continuous at the origin.

## Two attempts with complex variables

Let us look for a function of the complex variables $z$ and $w$ with the same fault. The first attempt keeps the formula and puts absolute values below:
$$ g_1(z, w) = \frac{zw}{\lvert z \rvert^2 + \lvert w \rvert^2} . $$
It is bounded and has the same jump. But for fixed $w \ne 0$ it is not holomorphic in $z$, because $\lvert z \rvert^2$ is in the denominator.

The second attempt keeps the letters:
$$ g_2(z, w) = \frac{zw}{z^2 + w^2} . $$
For fixed $w \ne 0$ this is holomorphic in $z$ except at two points. The denominator is 0 at $z = iw$ and at $z = -iw$, and there $g_2$ has poles. No choice of values at these points repairs them.

So the attempt fails at the points where the denominator is 0. Real numbers do not see these points, because $x^2 + y^2 = 0$ holds only at the origin. For complex numbers $z^2 + w^2 = 0$ holds on two whole lines.

## Why bounded functions are safe

There is a reason behind the failure. A holomorphic function of one variable that is bounded cannot change fast. Suppose that $h$ is holomorphic on the disc $\lvert z \rvert < 1$ with $\lvert h \rvert \le M$. Schwarz's lemma gives
$$ \lvert h(z) - h(0) \rvert \le 2M \lvert z \rvert . $$ {#eq:hsev-slope}
We prove this in @prop:hsev-osgood. The point is that the bound depends only on $M$, and not on $h$. For real functions nothing like this is true: $\sin kx$ is bounded by 1 for each $k$, and its slope at 0 is $k$.

Take a function $f(z, w)$ on the product of two unit discs with $\lvert f \rvert \le M$, and let $f$ be holomorphic in each variable. Go from $(0, 0)$ to $(z, w)$ in two steps, first to $(z, 0)$ and then to $(z, w)$. Each step changes one variable, and @eq:hsev-slope holds for it. So
$$ \lvert f(z, w) - f(0, 0) \rvert \le 2M \, (\lvert z \rvert + \lvert w \rvert) , $$ {#eq:hsev-two-steps}
and $f$ is continuous at the origin. The bounded function $g$ of two real variables breaks this argument, since it has no common bound for its slopes. For fixed $y$ its slope at $x = 0$ is $\frac1y$.

::: example ex:hsev-slope (A test of the bound)
Take $f(z, w) = \frac{1}{3 - z - w}$. On the product of the unit discs $\lvert 3 - z - w \rvert \ge 1$, so $M = 1$. At $(\frac12, \frac12)$ the value is $\frac12$ and at the origin it is $\frac13$. The difference is $\frac16$, and @eq:hsev-two-steps allows 2. The bound is far from sharp, but it holds for all such functions at once.
:::

If $f$ is not known to be bounded, the argument stops at the first line. Then one has to show first that $f$ is bounded near some point. Section 4.3 does this, and it removes the condition. In this chapter no proof uses that result.

::: check chk:hsev-opening
1. Give the function $g(x, y) = \frac{x^2 y}{x^4 + y^2}$ the value 0 at the origin. What is its limit at the origin along each line $y = tx$? What is its value on the parabola $y = x^2$?
2. For which $w$ is $z \mapsto \frac{1}{z^2 + w^2}$ bounded on the disc $\lvert z \rvert < 1$?
3. Which step of the proof of @eq:hsev-two-steps fails for the function $g_1$?
:::
