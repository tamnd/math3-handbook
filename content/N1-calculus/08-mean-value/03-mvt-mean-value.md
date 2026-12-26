---
title: The mean value theorem
---

Tilt the picture of Rolle's theorem so that the two end points are at different heights. The horizontal tangent becomes a tangent parallel to the chord. This is the mean value theorem, and the proof undoes the tilt.

::: theorem thm:mean-value (Mean value theorem)
Let $f$ be continuous on $[a, b]$ and differentiable on $(a, b)$, with $a < b$. Then there is a $c \in (a, b)$ with
$$ f'(c) = \frac{f(b) - f(a)}{b - a} . $$ {#eq:mvt-mean-value}
:::

::: proof
Let $m = \big(f(b) - f(a)\big)/(b - a)$ be the slope of the chord, and let $\ell(x) = f(a) + m(x - a)$ be the line through $(a, f(a))$ and $(b, f(b))$. The function $g = f - \ell$ is continuous on $[a, b]$ and differentiable on $(a, b)$, with $g'(x) = f'(x) - m$. Also $g(a) = 0$ and $g(b) = f(b) - f(a) - m(b - a) = 0$. By @thm:rolle there is a $c \in (a, b)$ with $g'(c) = 0$, that is $f'(c) = m$.
:::

::: lean thm:mean-value
:::

The **mean value theorem** is the name for @thm:mean-value. In the language of motion, let $f(t)$ be the position of a car at the time $t$. Then the right side of @eq:mvt-mean-value is the average speed on $[a, b]$, and $f'(c)$ is the speed at the time $c$. The theorem gives the moment of the introduction at which the speed equals the average. Two other forms of @eq:mvt-mean-value are useful. The first is
$$ f(b) - f(a) = f'(c)\,(b - a) . $$
The second puts $b = a + h$ and writes $c = a + \theta h$ with $0 < \theta < 1$:
$$ f(a + h) = f(a) + f'(a + \theta h)\, h . $$
Compare this with the linear approximation of @prop:linear-approximation. There the slope is $f'(a)$ and an error term is added. Here there is no error term, but the slope is taken at an unknown point between $a$ and $a + h$. This form also holds for $h < 0$, by the theorem on $[a + h, a]$.

::: example ex:mvt-root-101 (An estimate of a root)
Let $f(x) = \sqrt x$ on $[100, 101]$. The mean value theorem gives a $c \in (100, 101)$ with
$$ \sqrt{101} - 10 = \frac{1}{2\sqrt c} . $$
Since $10 < \sqrt c < \sqrt{101} < 11$, the right side lies between $\tfrac1{22}$ and $\tfrac1{20}$. So $10.045 < \sqrt{101} < 10.05$. In fact $\sqrt{101} = 10.0498\ldots$. The theorem gives a bound, not only an estimate, because we know the interval in which $c$ lies.
:::

Cauchy proved a form of the theorem with two functions. Let a point move in the plane, with the position $\big(g(t), f(t)\big)$ at the time $t$. The chord from the start to the end has the direction $\big(g(b) - g(a), f(b) - f(a)\big)$, and the velocity at the time $t$ is $\big(g'(t), f'(t)\big)$. The theorem says that at some time the velocity is parallel to the chord, as in @fig:mvt-cauchy-mvt.

::: theorem thm:cauchy-mean-value (Cauchy's mean value theorem)
Let $f$ and $g$ be continuous on $[a, b]$ and differentiable on $(a, b)$, with $a < b$. Then there is a $c \in (a, b)$ with
$$ \big(f(b) - f(a)\big)\, g'(c) = \big(g(b) - g(a)\big)\, f'(c) . $$
If moreover $g'(x) \ne 0$ for all $x \in (a, b)$, then $g(b) \ne g(a)$, and
$$ \frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)} . $$ {#eq:mvt-cauchy}
:::

::: proof
Let $h(x) = \big(f(b) - f(a)\big) g(x) - \big(g(b) - g(a)\big) f(x)$. It is continuous on $[a, b]$ and differentiable on $(a, b)$. Expand the products to find
$$ h(a) = f(b) g(a) - f(a) g(b) = h(b) . $$
By @thm:rolle there is a $c \in (a, b)$ with $h'(c) = 0$, which is the first claim. If $g' \ne 0$ on $(a, b)$, then $g(b) \ne g(a)$, since otherwise @thm:rolle for $g$ would give a root of $g'$. So we can divide by $g'(c)$ and by $g(b) - g(a)$, and get @eq:mvt-cauchy.
:::

::: lean thm:cauchy-mean-value
:::

::: figure fig:mvt-cauchy-mvt {fig=n1-cauchy-mvt width=0.75}
The curve $t \mapsto \big(g(t), f(t)\big) = (3t - t^2, t)$ for $0 \le t \le 2.5$, from $(0, 0)$ to $(1.25, 2.5)$, and its chord. At the time $t = 1.25$ the velocity $\big(g'(t), f'(t)\big) = (0.5, 1)$ is parallel to the chord, and the tangent line there is drawn in colour. The curve turns back at $t = 1.5$, so it is not the graph of a function of $g$.
:::

For $g(x) = x$ the theorem is the mean value theorem. One cannot prove it by applying the mean value theorem to $f$ and to $g$ separately: that gives two points $c_1$ and $c_2$, in general different, and @exr:mvt-cauchy-practice shows an example. Cauchy's form is the tool for L'Hôpital's rule in @sec:mvt-lhopital.

::: check chk:mvt-mean-value
1. Find all points $c$ that the mean value theorem gives for $x^3$ on $[0, 3]$.
2. Use the mean value theorem to prove $\sqrt{1 + x} < 1 + \tfrac x2$ for $x > 0$.
3. A car drives 100 kilometres in 70 minutes. Prove that at some moment its speed was above 85 kilometres per hour.
:::
