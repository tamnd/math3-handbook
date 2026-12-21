---
title: Substitutions
---

A change of the unknown can turn an equation into one that we can solve. For $y' = (t + y)^2$, for instance, the new unknown $v = t + y$ satisfies $v' = 1 + v^2$, which is separable, so $v = \tan(t + C)$ and $y = \tan(t + C) - t$. This section gives three classes of equations, each with its standard substitution.

## Homogeneous equations

::: definition def:foe-homogeneous (Homogeneous equation)
An equation of the form
$$ y' = F\Big( \frac{y}{t} \Big) , $$ {#eq:foe-homogeneous}
with $F$ continuous on an interval, is a **homogeneous equation** of first order. It is considered on a set where $t \ne 0$.
:::

::: lean def:foe-homogeneous
:::

The right side does not change when $t$ and $y$ are both multiplied by the same $\lambda \ne 0$. So the field of slopes is the same along each ray from the origin, and a scaling $(t, y) \mapsto (\lambda t, \lambda y)$ maps solutions to solutions. An equation $M + N y' = 0$ in which $M$ and $N$ are homogeneous polynomials of the same degree $d$ is of this kind. Divide by $t^d$ to see it.

::: proposition prop:foe-homogeneous (The substitution v = y/t)
A differentiable function $y$ on an interval where $t \ne 0$ solves @eq:foe-homogeneous if and only if $v = y/t$ solves the separable equation
$$ t \, v' = F(v) - v . $$ {#eq:foe-homogeneous-v}
:::

::: proof
From $y = tv$ we get $y' = v + t v'$. So $y' = F(y/t)$ holds if and only if $v + t v' = F(v)$.
:::

::: lean prop:foe-homogeneous
:::

::: example ex:foe-homogeneous (A homogeneous equation)
Consider $y' = (t^2 + y^2)/(ty)$ for $t > 0$ and $y > 0$. The right side is $F(v) = (1 + v^2)/v = 1/v + v$, so @eq:foe-homogeneous-v is $t v' = 1/v$. Separation gives $v \, dv = dt/t$, so $\tfrac12 v^2 = \ln t + C$, and
$$ y = t \sqrt{2 \ln t + 2C} . $$
The solution exists for $t > e^{-C}$. As $t$ decreases to $e^{-C}$, the solution goes to $0$ and its slope goes to infinity.
:::

The roots of $F(v) = v$ give constant solutions $v = c$ of @eq:foe-homogeneous-v, that is, solutions $y = ct$ of @eq:foe-homogeneous. These are the rays along which the field points along the ray itself.

## Bernoulli equations

::: definition def:foe-bernoulli (Bernoulli equation)
Let $n$ be a real number with $n \ne 0$ and $n \ne 1$, and let $p$ and $q$ be continuous on an interval. The equation
$$ y' + p(t) \, y = q(t) \, y^n $$ {#eq:foe-bernoulli}
is a **Bernoulli equation**.
:::

::: lean def:foe-bernoulli
:::

For $n = 0$ or $n = 1$ the equation is linear. For other $n$ it is not, but the power $y^{1 - n}$ satisfies a linear equation.

::: proposition prop:foe-bernoulli (The substitution w = y^{1-n})
Let $y$ be a positive differentiable function on an interval $J$, and let $w = y^{1 - n}$. Then $y$ solves @eq:foe-bernoulli on $J$ if and only if $w$ solves the linear equation
$$ w' + (1 - n) \, p(t) \, w = (1 - n) \, q(t) . $$ {#eq:foe-bernoulli-linear}
:::

::: proof
The chain rule gives $w' = (1 - n) y^{-n} y'$. If $y$ solves @eq:foe-bernoulli, then
$$ w' = (1 - n) y^{-n} \big( q y^n - p y \big) = (1 - n) \big( q - p \, y^{1 - n} \big) = (1 - n) (q - p w) , $$
which is @eq:foe-bernoulli-linear. Conversely, if $w$ solves @eq:foe-bernoulli-linear, then $y = w^{1/(1 - n)}$ and the same computation read backward gives @eq:foe-bernoulli, since $y^{-n} \ne 0$.
:::

::: lean prop:foe-bernoulli
:::

For integer $n$ the same proof works for negative solutions, and for each solution on an interval where $y \ne 0$. If $n > 0$, the function $y = 0$ is also a solution, and the substitution does not see it.

::: example ex:foe-logistic-bernoulli (The logistic equation again)
The logistic equation @eq:foe-logistic is $y' - r y = -(r/K) y^2$, a Bernoulli equation with $n = 2$. With $w = 1/y$, @eq:foe-bernoulli-linear is $w' + r w = r/K$, with the solutions $w = 1/K + C e^{-rt}$. So
$$ y(t) = \frac{1}{1/K + C e^{-rt}} = \frac{K}{1 + KC e^{-rt}} , $$
and $y(0) = y_0$ gives $KC = K/y_0 - 1$. This is the formula of N1, found now without partial fractions.
:::

::: example ex:foe-bernoulli-linear (A Bernoulli equation with blow-up)
Consider $y' = y - t y^2$. Here $p = -1$, $q = -t$ and $n = 2$, so $w = 1/y$ solves $w' + w = t$. By @eq:foe-linear-solution, $w = t - 1 + C e^{-t}$, and $y(0) = y_0$ gives $C = 1 + 1/y_0$. @fig:foe-bernoulli shows both families. For $y_0 > 0$ we have $C > 1$, and $w$ stays positive: its minimum, at $t = \ln C$, is $\ln C > 0$. So $y = 1/w$ exists for all $t \ge 0$ and decays like $1/t$. For $y_0 = -1$ we have $C = 0$ and $y = 1/(t - 1)$, which goes to $-\infty$ as $t \to 1$. The zero of the linear solution $w$ is the blow-up of the Bernoulli solution.
:::

::: figure fig:foe-bernoulli {fig=n4-foe-bernoulli width=1.0}
(a) The solutions $w = t - 1 + Ce^{-t}$ of $w' + w = t$, for $C = \tfrac32, 2, 3$ (ink) and $C = 0, \tfrac12$ (accent), all approaching the line $w = t - 1$. (b) The solutions $y = 1/w$ of $y' = y - ty^2$ with $y(0) = 2, 1, \tfrac12, -1, -2$. Where $w$ crosses $0$, at $t = 0.768$ and $t = 1$ (dashed), the solution $y$ goes to $-\infty$.
:::

## Riccati equations

::: definition def:foe-riccati (Riccati equation)
Let $q_0$, $q_1$ and $q_2$ be continuous on an interval $J$. The equation
$$ y' = q_0(t) + q_1(t) \, y + q_2(t) \, y^2 $$ {#eq:foe-riccati}
is a **Riccati equation**.
:::

::: lean def:foe-riccati
:::

For $q_2 = 0$ the equation is linear, and for $q_0 = 0$ it is a Bernoulli equation with $n = 2$. In general there is no formula for the solutions, and the equation $y' = y^2 - t$ of @fig:foe-opening is an example. But two substitutions make the equation linear.

::: theorem thm:foe-riccati-linear (Riccati equations become linear)
Consider @eq:foe-riccati on an interval $J$.

1. Let $y_1$ be a solution on $J$. A function $y = y_1 + 1/v$, with $v \ne 0$ differentiable, is a solution if and only if $v$ solves the linear equation
$$ v' = -\big( q_1 + 2 q_2 y_1 \big) v - q_2 . $$ {#eq:foe-riccati-known}
2. Let $q_2$ be of class $C^1$ with no zeros on $J$. A function $y = -u'/(q_2 u)$, with $u$ twice differentiable and with no zeros, is a solution if and only if $u$ solves the linear equation of second order
$$ u'' - \Big( q_1 + \frac{q_2'}{q_2} \Big) u' + q_0 q_2 \, u = 0 . $$ {#eq:foe-riccati-second}
:::

::: proof
1. We have $y' = y_1' - v'/v^2$, and, with $y_1' = q_0 + q_1 y_1 + q_2 y_1^2$,
$$ q_0 + q_1 y + q_2 y^2 = y_1' + \frac{q_1}{v} + \frac{2 q_2 y_1}{v} + \frac{q_2}{v^2} . $$
So $y$ is a solution if and only if $-v'/v^2 = (q_1 + 2 q_2 y_1)/v + q_2/v^2$. Multiply by $-v^2$ to get @eq:foe-riccati-known.

2. Let $z = q_2 y = -u'/u$. Then $z' = -u''/u + (u'/u)^2 = -u''/u + z^2$. On the other side, $y$ is a solution if and only if
$$ z' = q_2' y + q_2 y' = \frac{q_2'}{q_2} z + q_0 q_2 + q_1 z + z^2 . $$
Compare the two expressions for $z'$. The function $y$ is a solution if and only if $-u''/u = (q_1 + q_2'/q_2) z + q_0 q_2$, and with $z = -u'/u$ this is @eq:foe-riccati-second divided by $-u$.
:::

::: lean thm:foe-riccati-linear
:::

The first part says that one solution gives all others by two integrations, since @eq:foe-riccati-known is a linear equation of first order. The second part connects the Riccati equations with the linear equations of second order, the subject of Chapters 5 and 6. The zeros of $u$ are the points where $y$ goes to infinity.

::: example ex:foe-riccati-known (A known solution)
For $y' = (y - t)^2 + 1$ the function $y_1 = t$ is a solution: both sides equal $1$. Here $q_2 = 1$ and $q_1 = -2t$, so $q_1 + 2 q_2 y_1 = 0$, and @eq:foe-riccati-known is $v' = -1$. So $v = C - t$, and the other solutions are
$$ y = t + \frac{1}{C - t} , $$
each on an interval that ends or starts at $t = C$.
:::

::: example ex:foe-airy (The running example and the Airy function)
For $y' = y^2 - t$ we have $q_0 = -t$, $q_1 = 0$ and $q_2 = 1$. The substitution $y = -u'/u$ gives [Airy's equation]{.idx}
$$ u'' = t \, u . $$
Its solutions form a plane of functions spanned by the Airy functions $\mathrm{Ai}$ and $\mathrm{Bi}$, which Chapter 6 constructs by power series. For $t \to \infty$, $\mathrm{Ai}(t)$ decays and $\mathrm{Bi}(t)$ grows, both like $e^{\pm \frac23 t^{3/2}}$ times a power of $t$. A solution $u$ that grows has $u'/u \approx \sqrt{t}$, and gives $y \approx -\sqrt{t}$, a solution in the funnel of @ex:foe-funnel. The decaying solution $u = \mathrm{Ai}$ has $u'/u \approx -\sqrt{t}$, and gives the one solution $y = -\mathrm{Ai}'/\mathrm{Ai}$ in the antifunnel of @ex:foe-antifunnel. With $\mathrm{Ai}(0) = 3^{-2/3}/\Gamma(\tfrac23)$ and $\mathrm{Ai}'(0) = -3^{-1/3}/\Gamma(\tfrac13)$, its initial value is
$$ y(0) = -\frac{\mathrm{Ai}'(0)}{\mathrm{Ai}(0)} = \frac{3^{1/3} \, \Gamma(\tfrac23)}{\Gamma(\tfrac13)} = 0.72901 \ldots , $$
the number that the bisection found. Here $\Gamma$ is the [[gamma-function]].
:::

::: check chk:foe-substitutions
1. Solve $y' = y/t + 1$ as a homogeneous equation, and check the answer as a linear equation.
2. Which substitution turns $y' + y = t y^3$ into a linear equation, and what is that equation?
3. Show that $y = 1$ solves $y' = y^2 - 2y + 1$, and find the other solutions with @thm:foe-riccati-linear.
:::
