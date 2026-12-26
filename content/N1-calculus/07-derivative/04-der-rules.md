---
title: The rules of differentiation
---

The definition gives the derivatives of a few functions. The rules of this section give the derivatives of all functions built from these by sums, products, quotients and compositions, without a new limit for each function.

::: theorem thm:derivative-rules (Sum, product and quotient rules)
Let $f$ and $g$ be differentiable at $a$, and let $c$ be a number. Then $f + g$, $cf$ and $fg$ are differentiable at $a$, with
$$ (f + g)'(a) = f'(a) + g'(a) , \qquad (cf)'(a) = c f'(a) , \qquad (fg)'(a) = f'(a) g(a) + f(a) g'(a) . $$
If moreover $g(a) \ne 0$, then $f/g$ is defined near $a$ and differentiable at $a$, with
$$ \Big( \frac fg \Big)'(a) = \frac{f'(a) g(a) - f(a) g'(a)}{g(a)^2} . $$
:::

::: proof
The difference quotient of $f + g$ is the sum of those of $f$ and $g$, and that of $cf$ is $c$ times that of $f$. So the first two rules follow from @prop:cont-limit-algebra. For the product we add and subtract $f(a) g(a + h)$ in the numerator:
$$ \frac{f(a + h) g(a + h) - f(a) g(a)}{h} = \frac{f(a + h) - f(a)}{h} \, g(a + h) + f(a) \, \frac{g(a + h) - g(a)}{h} . $$
As $h \to 0$, the two quotients tend to $f'(a)$ and $g'(a)$, and $g(a + h) \to g(a)$ because $g$ is continuous at $a$ by @thm:differentiable-continuous. The limit rules give $f'(a) g(a) + f(a) g'(a)$.

For the quotient, $g$ is continuous at $a$ with $g(a) \ne 0$, so by @prop:cont-sign there is a $\delta > 0$ with $g(x) \ne 0$ for $|x - a| < \delta$. On this interval $1/g$ is defined, and for $0 < |h| < \delta$
$$ \frac1h \Big( \frac{1}{g(a + h)} - \frac{1}{g(a)} \Big) = - \frac{g(a + h) - g(a)}{h} \cdot \frac{1}{g(a + h) \, g(a)} . $$
This tends to $-g'(a)/g(a)^2$. So $(1/g)'(a) = -g'(a)/g(a)^2$. The product rule for $f \cdot (1/g)$ then gives
$$ \Big( \frac fg \Big)'(a) = \frac{f'(a)}{g(a)} - \frac{f(a) g'(a)}{g(a)^2} = \frac{f'(a) g(a) - f(a) g'(a)}{g(a)^2} . $$
:::

::: lean thm:derivative-rules
:::

The product rule has a picture. Let $f$ and $g$ be positive, and think of $f(x) g(x)$ as the area of a rectangle with the sides $f(x)$ and $g(x)$. When $x$ grows by $h$, the sides grow by $\Delta f = f(a + h) - f(a)$ and $\Delta g = g(a + h) - g(a)$, and @fig:der-product-rule-area shows the new area. The growth of the area is $\Delta f \, g(a) + f(a) \, \Delta g + \Delta f \, \Delta g$. Divided by $h$, the first two terms give the product rule, and the corner $\Delta f \, \Delta g / h$ tends to 0.

::: figure fig:der-product-rule-area {fig=n1-product-rule-area width=0.7}
The product $f(a) g(a)$ as the area of a rectangle. When $x$ grows from $a$ to $a + h$, the area grows by the two strips $\Delta f \, g(a)$ and $f(a) \, \Delta g$ and by the small corner $\Delta f \, \Delta g$. Each strip is of the size of $h$, and the corner is of the size of $h^2$.
:::

::: proposition prop:power-rule (Power rule)
For each integer $n \ge 1$ the function $x^n$ is differentiable on $\mathbb{R}$, with $(x^n)' = n x^{n - 1}$.
:::

::: proof
By induction on $n$. For $n = 1$, $(x)' = 1 = 1 \cdot x^0$ by @ex:der-from-definition. Let $(x^n)' = n x^{n - 1}$. Since $x^{n + 1} = x \cdot x^n$, the product rule gives
$$ (x^{n + 1})' = 1 \cdot x^n + x \cdot n x^{n - 1} = (n + 1) x^n . $$
:::

::: lean prop:power-rule
:::

With the sum rule, each polynomial is differentiable on $\mathbb{R}$, and its derivative is again a polynomial: for $p(x) = \sum_{k=0}^{n} c_k x^k$ we get $p'(x) = \sum_{k=1}^{n} k c_k x^{k - 1}$. With the quotient rule, each rational function $p/q$ is differentiable at each point where $q \ne 0$. @exr:der-integer-powers extends the power rule to all integers $n$.

::: example ex:der-rules (Using the rules)
1. $p(x) = 3x^4 - 5x^2 + 7$ has $p'(x) = 12x^3 - 10x$.
2. For $x \ne 1$,
$$ \Big( \frac{x^2 + 1}{x - 1} \Big)' = \frac{2x(x - 1) - (x^2 + 1) \cdot 1}{(x - 1)^2} = \frac{x^2 - 2x - 1}{(x - 1)^2} . $$
3. For $x > 0$ the product rule gives $(x \sqrt x)' = \sqrt x + x \cdot \frac{1}{2\sqrt x} = \frac32 \sqrt x$. So the power rule holds for $x^{3/2}$ too; @sec:der-inverse proves it for each rational power.
:::

The most useful rule is the rule for compositions. For $h(x) = (1 + x^2)^{10}$ we could expand the power into a polynomial of degree 20, but the **chain rule** gives the derivative at once. Its idea is in @fig:der-chain-rule-gears: near $a$ the function $g$ stretches small lengths by about the factor $g'(a)$, and near $g(a)$ the function $f$ stretches them by about $f'(g(a))$. So $f \circ g$ stretches them by about the product.

::: figure fig:der-chain-rule-gears {fig=n1-chain-rule-gears width=0.9}
The chain rule for $g(x) = x^2$ at $a = 1$ and $f(u) = u^{3/2}$ at $b = g(1) = 1$, with $g'(1) = 2$ and $f'(1) = \tfrac32$. The interval $[1, 1.1]$ of length $0.1$ goes to $[1, 1.21]$ under $g$, of length about $2 \cdot 0.1$, and then to $[1, 1.331]$ under $f$, of length about $\tfrac32 \cdot 2 \cdot 0.1 = 0.3$. The composition is $x^3$, with the derivative 3 at 1.
:::

::: theorem thm:chain-rule (Chain rule)
Let $g$ be defined on an open interval that contains $a$ and differentiable at $a$. Let $f$ be defined on an open interval $J$ that contains $b = g(a)$ and differentiable at $b$. Then $f \circ g$ is defined on an open interval that contains $a$, it is differentiable at $a$, and
$$ (f \circ g)'(a) = f'(g(a)) \, g'(a) . $$
:::

::: proof
The function $g$ is continuous at $a$ by @thm:differentiable-continuous, and $J$ contains an interval $(b - r, b + r)$ with $r > 0$. So there is a $\delta > 0$ with $|g(x) - b| < r$ for $|x - a| < \delta$, and $f \circ g$ is defined on $(a - \delta, a + \delta)$.

By @prop:linear-approximation there is a function $\varepsilon$ with
$$ f(b + k) = f(b) + f'(b) k + k \, \varepsilon(k) , $$
where $\varepsilon$ is continuous at 0 with $\varepsilon(0) = 0$. For $|h| < \delta$ put $k(h) = g(a + h) - g(a)$. Then $g(a + h) = b + k(h)$, and
$$ f(g(a + h)) - f(g(a)) = f'(b) \, k(h) + k(h) \, \varepsilon(k(h)) = \big( f'(b) + \varepsilon(k(h)) \big) \, k(h) . $$
For $h \ne 0$ we divide by $h$:
$$ \frac{f(g(a + h)) - f(g(a))}{h} = \big( f'(b) + \varepsilon(k(h)) \big) \, \frac{g(a + h) - g(a)}{h} . $$
As $h \to 0$ the last quotient tends to $g'(a)$. The function $h \mapsto k(h)$ is continuous at 0 with $k(0) = 0$, and $\varepsilon$ is continuous at 0, so by @thm:composition-continuous $\varepsilon(k(h)) \to \varepsilon(0) = 0$. The limit rules give the limit $f'(b) \, g'(a)$.
:::

::: lean thm:chain-rule
:::

In the notation of Leibniz, with $y = f(u)$ and $u = g(x)$, the chain rule reads
$$ \frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} , $$
which looks like the cancellation of $du$. The look is a good memory aid, but the proof needs more, as the pitfall below shows.

::: pitfall pit:der-chain-false-proof
A short proof of the chain rule multiplies and divides by $g(a + h) - g(a)$:
$$ \frac{f(g(a + h)) - f(g(a))}{h} = \frac{f(g(a + h)) - f(g(a))}{g(a + h) - g(a)} \cdot \frac{g(a + h) - g(a)}{h} . $$
This fails when $g(a + h) = g(a)$ for steps $h$ as close to 0 as we like. That happens for a constant $g$, and also for $g(x) = x^2 \sin(1/x)$ at 0, which is 0 at each $x = 1/(n\pi)$. The proof above never divides by $k(h)$, and so it works in all cases.
:::

::: example ex:der-chain (Using the chain rule)
1. $\big((1 + x^2)^{10}\big)' = 10 (1 + x^2)^9 \cdot 2x = 20x(1 + x^2)^9$, with $f(u) = u^{10}$ and $g(x) = 1 + x^2$.
2. $\big(\sqrt{1 + x^2}\big)' = \dfrac{1}{2\sqrt{1 + x^2}} \cdot 2x = \dfrac{x}{\sqrt{1 + x^2}}$, with $f(u) = \sqrt u$, which is differentiable for $u > 0$.
3. $\Big(\dfrac{1}{(1 + x^2)^3}\Big)' = -\dfrac{1}{(1 + x^2)^6} \cdot 3(1 + x^2)^2 \cdot 2x = -\dfrac{6x}{(1 + x^2)^4}$, with $f(u) = 1/u$ and $g(x) = (1 + x^2)^3$, and the chain rule once more for $g$.
4. Chapter 16 proves that $\sin' = \cos$. With this, $\big(\sin(x^2)\big)' = 2x \cos(x^2)$.
:::

::: check chk:der-rules
1. Differentiate $\dfrac{x^3 - 2x}{x^2 + 1}$.
2. Differentiate $(2x + 1)^5$ with the chain rule, and check the coefficient of $x^4$ in the derivative against the expansion of $(2x + 1)^5$.
3. Differentiate $\sqrt{x^2 - 2x + 5}$, and explain why it is differentiable on all of $\mathbb{R}$.
:::
