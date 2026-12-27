---
title: Substitution
---

The chain rule gives the second rule of computation. At school it is the rule "put $u = g(x)$ and $du = g'(x) \, dx$". Here is the theorem behind it.

::: theorem thm:substitution (Substitution)
Let $g$ be differentiable on $[a, b]$ with a continuous derivative $g'$. Let $f$ be continuous on an interval $J$ that contains $g([a, b])$. Then
$$ \int_a^b f\big( g(x) \big) \, g'(x) \, dx = \int_{g(a)}^{g(b)} f(u) \, du . $$ {#eq:ftc-substitution}
:::

::: proof
The function $g$ is continuous on $[a, b]$, so by the extreme value theorem (@thm:extreme-value) and the intermediate value theorem (@thm:intermediate-value) its image $g([a, b])$ is a closed interval $[p, q]$ inside $J$. If $p = q$, then $g$ is constant, $g' = 0$, and both sides of @eq:ftc-substitution are 0. Let $p < q$.

We extend $f$ and $g$ to $\mathbb{R}$, so that the chain rule of @thm:chain-rule, which is stated on open intervals, applies. Let $\tilde f(u) = f(p)$ for $u < p$, $\tilde f(u) = f(u)$ for $p \le u \le q$, and $\tilde f(u) = f(q)$ for $u > q$. This function is continuous on $\mathbb{R}$. Let $\tilde g(x) = g(a) + g'(a)(x - a)$ for $x < a$, $\tilde g(x) = g(x)$ on $[a, b]$, and $\tilde g(x) = g(b) + g'(b)(x - b)$ for $x > b$. The one-sided derivatives at $a$ and $b$ match on both sides, so $\tilde g$ is differentiable on $\mathbb{R}$.

Let $F(u) = \int_{p}^{u} \tilde f$ for $u \in \mathbb{R}$, with the orientation convention @eq:ri-additivity-any-order. By @cor:ftc-continuous on each interval $[-r, r]$, $F$ is differentiable on $\mathbb{R}$ with $F' = \tilde f$. The chain rule gives, for each $x$ in $[a, b]$,
$$ (F \circ \tilde g)'(x) = \tilde f\big( \tilde g(x) \big) \, \tilde g'(x) = f\big( g(x) \big) \, g'(x) , $$
with one-sided derivatives at $a$ and $b$. The right side is continuous on $[a, b]$, so it is integrable. The second form (@thm:ftc-second) gives
$$ \int_a^b f\big( g(x) \big) \, g'(x) \, dx = F\big( g(b) \big) - F\big( g(a) \big) = \int_{g(a)}^{g(b)} f(u) \, du , $$
where the last step is additivity in the form @eq:ri-additivity-any-order.
:::

::: lean thm:substitution
:::

The theorem does not need $g$ to be increasing, or even injective. If $g$ goes up and comes back, the integral on the right is taken twice with opposite signs on the part that $g$ covers twice, and these contributions cancel. Also $g(b) < g(a)$ is allowed, with the orientation convention.

## The picture

@fig:ftc-substitution-stretch shows the rule for an increasing $g$. The map $u = g(x)$ stretches the interval $[a, b]$ onto $[g(a), g(b)]$. A short piece of width $\Delta x$ near $x$ goes to a piece of width about $g'(x) \Delta x$ near $g(x)$. So a rectangle of height $f(g(x))$ over the image piece has about the same area as a rectangle of height $f(g(x)) g'(x)$ over the original piece. The factor $g'(x)$ makes up for the stretch.

::: figure fig:ftc-substitution-stretch {fig=n1-substitution-stretch width=1}
The substitution $u = g(x) = x^2/2$ on $[0, 2]$, with $f(u) = 1 + 0.6u - 0.2u^2$. (a) The region under $f(g(x)) \, g'(x)$ on $[0, 2]$. (b) The region under $f$ on $[g(0), g(2)] = [0, 2]$. The marks $x_k = k/4$ are equally spaced in (a), and their images $u_k = x_k^2/2$ in (b) crowd near 0 and spread out near 2. Both regions have the area $8/3$.
:::

## Using the rule from left to right

In the first use, you recognize the left side of @eq:ftc-substitution: a function of $g(x)$ times the derivative $g'(x)$.

::: example ex:ftc-substitution-forward (Recognizing $g$ and its derivative)
1. In $\int_0^1 x (1 + x^2)^3 \, dx$, take $g(x) = 1 + x^2$, with $g'(x) = 2x$, and $f(u) = u^3/2$. Then
$$ \int_0^1 x (1 + x^2)^3 \, dx = \int_1^2 \frac{u^3}{2} \, du = \Big[ \frac{u^4}{8} \Big]_1^2 = \frac{16 - 1}{8} = \frac{15}{8} . $$
2. In $\int_0^2 x \sqrt{1 + x^2} \, dx$, the same $g$ and $f(u) = \sqrt{u}/2$ give
$$ \int_1^5 \frac{\sqrt{u}}{2} \, du = \Big[ \frac{u^{3/2}}{3} \Big]_1^5 = \frac{5 \sqrt5 - 1}{3} \approx 3.393 . $$
:::

The school notation $du = g'(x) \, dx$ is a memory aid for the factor $g'(x)$. Do not forget to change the limits: $x = a$ becomes $u = g(a)$.

::: corollary cor:ftc-linear-substitution (Linear substitutions)
Let $f$ be continuous on an interval that contains the points $c a + d$ and $c b + d$ and all points between them, and let $c \ne 0$. Then
$$ \int_a^b f(c x + d) \, dx = \frac1c \int_{ca + d}^{cb + d} f(u) \, du . $$
In particular $\int_a^b f(x + d) \, dx = \int_{a + d}^{b + d} f(u) \, du$ (a shift) and $\int_a^b f(c x) \, dx = \frac1c \int_{ca}^{cb} f(u) \, du$ (a stretch).
:::

::: proof
Apply @thm:substitution to $g(x) = c x + d$, which has $g'(x) = c$, and to the function $f/c$.
:::

::: lean cor:ftc-linear-substitution
:::

## Using the rule from right to left

In the second use, you start with $\int_\alpha^\beta f(u) \, du$ and put $u = g(x)$ for a function $g$ that you choose. You need $a$ and $b$ with $g(a) = \alpha$ and $g(b) = \beta$, and then @eq:ftc-substitution from right to left gives $\int_a^b f(g(x)) g'(x) \, dx$.

::: example ex:ftc-substitution-backward (A substitution that removes a root)
To compute $\int_0^3 \frac{u}{\sqrt{1 + u}} \, du$, put $u = g(x) = x^2 - 1$ on $[1, 2]$. Then $g(1) = 0$, $g(2) = 3$, $g'(x) = 2x$ and $\sqrt{1 + g(x)} = x$ for $x \ge 1$. So
$$ \int_0^3 \frac{u}{\sqrt{1 + u}} \, du = \int_1^2 \frac{x^2 - 1}{x} \, 2x \, dx = \int_1^2 (2x^2 - 2) \, dx = \Big[ \frac{2x^3}{3} - 2x \Big]_1^2 = \frac{8}{3} . $$
:::

::: pitfall pit:ftc-substitution-domain
The substitution must be differentiable on the whole interval $[a, b]$. The integral $\int_{-1}^1 \frac{dx}{1 + x^2}$ is positive, since the integrand is positive. Put $x = 1/u$, so that formally $dx = -du/u^2$ and $\frac{1}{1 + x^2} = \frac{u^2}{u^2 + 1}$. The new limits are $u = -1$ and $u = 1$, and the computation gives
$$ \int_{-1}^{1} \frac{u^2}{1 + u^2} \cdot \Big( -\frac{1}{u^2} \Big) \, du = -\int_{-1}^1 \frac{du}{1 + u^2} , $$
so the integral would equal its own negative, and it would be 0. The error: $x = 1/u$ is not defined at $u = 0$, so no differentiable $g$ on $[-1, 1]$ maps the interval to $[-1, 1]$ in this way.
:::

::: check chk:ftc-substitution
1. Compute $\int_0^1 x^2 (1 + x^3)^4 \, dx$ with $u = 1 + x^3$.
2. Use @cor:ftc-linear-substitution to compute $\int_0^1 (2x + 1)^5 \, dx$.
3. Let $f$ be continuous on $[-c, c]$ and odd, that is $f(-x) = -f(x)$. Use the substitution $u = -x$ to show that $\int_{-c}^{c} f = 0$.
:::
