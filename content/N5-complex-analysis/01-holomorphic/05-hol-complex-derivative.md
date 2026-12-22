---
title: Complex derivatives
---

N1 defines the [[derivative]] of a real function as the limit of difference quotients (@def:derivative). The same definition makes sense for a complex function, since we can divide by a complex increment. The definition looks the same, but the limit is now taken as $h \to 0$ in the plane, from all directions at once. This makes the complex derivative a much stronger condition than the real one.

## The definition

::: definition def:hol-complex-differentiable (Complex derivative)
Let $U \subseteq \mathbb{C}$ be open, $f \colon U \to \mathbb{C}$ and $a \in U$. The function $f$ is **complex differentiable** at $a$ when the limit
$$ f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} $$ {#eq:hol-difference-quotient}
exists, where $h$ runs through the complex numbers $h \neq 0$ with $a + h \in U$. The number $f'(a)$ is the **complex derivative** of $f$ at $a$.
:::

::: lean def:hol-complex-differentiable
:::

As in N1, the definition can be put in a form without division.

::: proposition prop:hol-linear-approximation (Differentiability by a linear approximation)
The function $f$ is complex differentiable at $a$ with $f'(a) = c$ exactly when
$$ f(a + h) = f(a) + c h + r(h) h, \qquad \text{where } r(h) \to 0 \text{ as } h \to 0 , $$ {#eq:hol-linear-approximation}
with $r(0) = 0$. In this case $f$ is continuous at $a$.
:::

::: proof
Given the limit, put $r(h) = (f(a + h) - f(a))/h - c$ for $h \neq 0$. Conversely, @eq:hol-linear-approximation gives $(f(a + h) - f(a))/h = c + r(h) \to c$. Then $f(a + h) - f(a) = (c + r(h)) h \to 0$.
:::

::: lean prop:hol-linear-approximation
:::

So near $a$ the function $f$ is close to the map $z \mapsto f(a) + c(z - a)$. By @sec:hol-polar this map turns by an argument of $c$ and scales by $|c|$, when $c \neq 0$. The complex derivative asks that $f$ look like a turn and a scaling near $a$, and this is the source of its strength.

## The rules

::: proposition prop:hol-rules (Rules of complex differentiation)
Let $f$ and $g$ be complex differentiable at $a$. Then $f + g$, $fg$ and, when $g(a) \neq 0$, $f/g$ are complex differentiable at $a$, with
$$ (f + g)' = f' + g', \qquad (fg)' = f'g + fg', \qquad \Big(\frac fg\Big)' = \frac{f'g - fg'}{g^2} . $$
If $f$ is complex differentiable at $a$ and $g$ at $f(a)$, then $g \circ f$ is complex differentiable at $a$ with $(g \circ f)'(a) = g'(f(a)) f'(a)$.
:::

::: proof
The proofs of N1 for the sum, product and quotient (@thm:derivative-rules) and the chain rule (@thm:chain-rule) use only the field operations, the continuity of $f$ and $g$ at $a$, and the rules for limits. All of these hold for complex numbers, so the proofs carry over word for word. For the chain rule, the form @eq:hol-linear-approximation avoids division by $f(a + h) - f(a)$, which may be $0$.
:::

::: lean prop:hol-rules
:::

The constant functions have the derivative $0$, and $z' = 1$. So the product rule and induction give $(z^n)' = n z^{n - 1}$ for $n \ge 1$, and each polynomial $p(z) = \sum_{k=0}^{n} c_k z^k$ with complex coefficients is complex differentiable at each point, with $p'(z) = \sum_{k=1}^{n} k c_k z^{k - 1}$. A rational function $p/q$ is complex differentiable at each point where $q \neq 0$. For example $(1/z)' = -1/z^2$ for $z \neq 0$.

## A function with no complex derivative

The function $z \mapsto \bar z$ is as smooth as a function of two real variables can be: it is the linear map $(x, y) \mapsto (x, -y)$. But it has no complex derivative.

::: proposition prop:hol-conjugate-nowhere (Conjugation has no complex derivative)
The function $f(z) = \bar z$ is not complex differentiable at any point.
:::

::: proof
The difference quotient is $(\overline{a + h} - \bar a)/h = \bar h / h$. For real $h$ it is $1$, and for purely imaginary $h$ it is $-1$. So it has no limit as $h \to 0$.
:::

::: lean prop:hol-conjugate-nowhere
:::

The same test shows that $\operatorname{Re} z$, $\operatorname{Im} z$ and $|z|$ have no complex derivative anywhere: along the real direction and the imaginary direction the difference quotients have different limits. The reason is geometric. @fig:hol-conjugate shows a small square and its image under $z \mapsto \bar z$. The image is a reflected square, and its corners run in the opposite direction. A map $z \mapsto cz$ turns and scales, and it never reflects.

::: figure fig:hol-conjugate {fig=n5-hol-conjugate width=0.35}
A square above the real axis with its corners $1$ to $4$ in counterclockwise order, and its image under $z \mapsto \bar z$. The image corners run clockwise. The signed areas of the two squares are $0.36$ and $-0.36$.
:::

::: pitfall
The limit @eq:hol-difference-quotient must exist along all ways of approach, not only along lines. The function $f(z) = z^5 / |z|^4$ for $z \neq 0$ and $f(0) = 0$ has $f(tv)/(tv) = v^4/|v|^4$ for real $t \neq 0$ and $|v| = 1$. The limit along the line through $v$ exists, but it depends on $v$: it is $1$ for $v = 1$ and $-1$ for $v = (1 + i)/\sqrt2$, since then $v^2 = i$. So $f$ is not complex differentiable at $0$.
:::

::: check chk:hol-complex-derivative
1. Compute the complex derivative of $(z^2 + 1)^3$ and of $z/(z - i)$.
2. Show from the definition that $f(z) = z \bar z$ is complex differentiable at $0$.
3. At which points is $\operatorname{Re} z$ complex differentiable?
:::
