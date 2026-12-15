---
title: Integration by parts
---

Each rule for derivatives gives a rule for integrals through the second form. The product rule gives integration by parts.

::: theorem thm:integration-by-parts (Integration by parts)
Let $f$ and $g$ be differentiable on $[a, b]$, with $f'$ and $g'$ integrable on $[a, b]$. Then
$$ \int_a^b f(x) \, g'(x) \, dx = \big[ f g \big]_a^b - \int_a^b f'(x) \, g(x) \, dx . $$ {#eq:ftc-parts}
:::

::: proof
The product rule (@thm:derivative-rules) gives $(fg)' = f'g + fg'$ at each point of $[a, b]$, and at the end points the same proof works for one-sided derivatives. The functions $f$ and $g$ are continuous (@thm:differentiable-continuous), so they are integrable. A product of integrable functions is integrable (@exr:ri-product), so $f'g$ and $fg'$ are integrable, and by linearity their sum $(fg)'$ is integrable. The second form (@thm:ftc-second) applied to $fg$ gives
$$ \int_a^b f'g + \int_a^b fg' = [fg]_a^b , $$
which is @eq:ftc-parts. If $f'$ and $g'$ are continuous, the products are continuous and you do not need @exr:ri-product.
:::

::: lean thm:integration-by-parts
:::

## The picture

@fig:ftc-parts-area shows the rule for increasing functions. Write $u = f(x)$ and $v = g(x)$. As $x$ runs from $a$ to $b$, the point $(u, v)$ runs along a curve from $(u(a), v(a))$ to $(u(b), v(b))$. The integral $\int v \, du$ is the area under the curve, and $\int u \, dv$ is the area to the left of it. The two regions and the small rectangle at the corner fill the large rectangle:
$$ \int v \, du + \int u \, dv = u(b) v(b) - u(a) v(a) . $$
In the notation of @eq:ftc-parts, $\int v \, du = \int_a^b g f'$ and $\int u \, dv = \int_a^b f g'$.

::: figure fig:ftc-parts-area {fig=n1-parts-area width=0.7}
The curve $v = 0.4 + 0.5u^2$ for $u$ from $0.6$ to $2$. The area under the curve is $\int v \, du = 1393/750 \approx 1.8573$, and the area to its left is $\int u \, dv = 1946/750 \approx 2.5947$. Their sum is $4.452 = 2 \cdot 2.4 - 0.6 \cdot 0.58$, the large rectangle minus the small one.
:::

## How to use it

The rule moves a derivative from one factor to the other. It helps when $f'$ is simpler than $f$, and when you know an antiderivative $g$ of the other factor. In the rule, you choose the factor $g'$ and you find $g$ by an antiderivative.

::: example ex:ftc-parts-polynomial (A product of polynomials)
To compute $\int_0^1 x (1 - x)^4 \, dx$, take $f(x) = x$ and $g'(x) = (1 - x)^4$, with $g(x) = -(1 - x)^5/5$. Check with the chain rule: $g'(x) = -\tfrac15 \cdot 5 (1 - x)^4 \cdot (-1) = (1 - x)^4$. Then
$$ \int_0^1 x (1 - x)^4 \, dx = \Big[ -\frac{x (1 - x)^5}{5} \Big]_0^1 + \frac15 \int_0^1 (1 - x)^5 \, dx = 0 + \frac15 \cdot \Big[ -\frac{(1 - x)^6}{6} \Big]_0^1 = \frac{1}{30} . $$
You can expand $(1 - x)^4$ and integrate five powers instead, but the rule is shorter, and for $(1 - x)^{40}$ it is much shorter.
:::

::: example ex:ftc-parts-recursion (A recursion)
Let $I_n = \int_0^1 (1 - x^2)^n \, dx$ for $n \ge 0$. Then $I_0 = 1$. For $n \ge 1$ take $f(x) = (1 - x^2)^n$ and $g'(x) = 1$, $g(x) = x$. Then $f'(x) = -2n x (1 - x^2)^{n-1}$, and the boundary term is $[x (1 - x^2)^n]_0^1 = 0$. So
$$ I_n = 2n \int_0^1 x^2 (1 - x^2)^{n-1} \, dx = 2n \int_0^1 \big( 1 - (1 - x^2) \big) (1 - x^2)^{n-1} \, dx = 2n (I_{n-1} - I_n) . $$
Thus $(2n + 1) I_n = 2n \, I_{n-1}$, and
$$ I_1 = \tfrac23 , \qquad I_2 = \tfrac45 \cdot \tfrac23 = \tfrac{8}{15} , \qquad I_3 = \tfrac67 \cdot \tfrac{8}{15} = \tfrac{16}{35} . $$
@exr:ftc-wallis-integrals finds the general formula, and Chapter 12 uses the same recursion for Wallis's product.
:::

The second example shows a common pattern. The rule gives back the integral that you started with, and you solve for it. Chapter 12 uses this pattern for the integral of $\exp(x) \sin(x)$.

::: example ex:ftc-parts-sine (A product with the sine)
With the functions $\sin$ and $\cos$ of Chapter 16, where $\sin' = \cos$ and $\cos' = -\sin$, take $f(x) = x$ and $g'(x) = \sin x$, $g(x) = -\cos x$. Then
$$ \int_0^\pi x \sin x \, dx = \big[ -x \cos x \big]_0^\pi + \int_0^\pi \cos x \, dx = \pi + [\sin x]_0^\pi = \pi . $$
:::

::: pitfall pit:ftc-parts-wrong-choice
The rule does not decide which factor is $f$ and which is $g'$. In @ex:ftc-parts-polynomial the other choice, $f(x) = (1 - x)^4$ and $g'(x) = x$, gives the integral of $x^2 (1 - x)^3$ on the right, which is harder than the integral on the left. If the new integral is harder, go back and exchange the roles.
:::

::: check chk:ftc-parts
1. Compute $\int_0^1 x (1 - x)^3 \, dx$ by parts.
2. Use the recursion of @ex:ftc-parts-recursion to find $I_4$.
3. Let $f$ and $g$ be as in @thm:integration-by-parts, with $f(a) = f(b) = 0$. Show that $\int_a^b f g' = -\int_a^b f' g$.
:::
