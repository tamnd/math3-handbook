---
title: L'Hôpital's rule
---

Chapter 5 computed limits such as $\lim_{x \to 0} \big(\sqrt{1 + x} - 1\big)/x = \tfrac12$ by algebra: multiply by $\sqrt{1 + x} + 1$. When both the numerator and the denominator tend to 0, the limit depends on how fast they do so, and the derivatives measure this. Near 0 the numerator is about $\tfrac12 x$ and the denominator is $x$, so the quotient is about $\tfrac12$. Cauchy's mean value theorem makes this exact.

::: theorem thm:lhopital (L'Hôpital's rule)
Let $f$ and $g$ be differentiable on $(a, b)$, with $g'(x) \ne 0$ for all $x \in (a, b)$. Suppose that $f(x) \to 0$ and $g(x) \to 0$ as $x \to a^+$, and that
$$ \frac{f'(x)}{g'(x)} \to L \quad \text{as } x \to a^+ . $$
Then $g(x) \ne 0$ for $x \in (a, b)$, and $f(x)/g(x) \to L$ as $x \to a^+$. The same holds for $x \to b^-$, for two-sided limits at an inner point, and for $L = \infty$ or $L = -\infty$.
:::

::: proof
Put $f(a) = g(a) = 0$. Then $f$ and $g$ are continuous on $[a, x]$ for each $x \in (a, b)$, and differentiable on $(a, x)$, with $g' \ne 0$ there. By @thm:cauchy-mean-value, $g(x) = g(x) - g(a) \ne 0$, and there is a $c_x \in (a, x)$ with
$$ \frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c_x)}{g'(c_x)} . $$
Let $\varepsilon > 0$, and take $\delta > 0$ with $|f'(t)/g'(t) - L| < \varepsilon$ for $a < t < a + \delta$. For $a < x < a + \delta$ the point $c_x$ lies in $(a, a + \delta)$, so $|f(x)/g(x) - L| < \varepsilon$. For $x \to b^-$ the proof is the same with $[x, b]$, and a two-sided limit is two one-sided limits (@prop:cont-two-sides). For $L = \infty$, replace the condition on $\varepsilon$ by $f'(t)/g'(t) > M$.
:::

::: lean thm:lhopital
:::

@fig:mvt-lhopital shows the rule for $f(x) = \sqrt{1 + x} - 1$ and $g(x) = x$ near 0.

::: figure fig:mvt-lhopital {fig=n1-lhopital width=1}
(a) The functions $f(x) = \sqrt{1 + x} - 1$ and $g(x) = x$ near 0. Both tend to 0, and near 0 the graph of $f$ is close to the line $\tfrac12 x$, drawn dashed. (b) The quotient $f(x)/g(x)$, with no value at 0, and the quotient of the derivatives $f'(x)/g'(x) = 1/\big(2\sqrt{1 + x}\big)$, drawn in colour. Both tend to $\tfrac12$ as $x \to 0$.
:::

::: example ex:mvt-lhopital (Limits by L'Hôpital's rule)
1. $\displaystyle\lim_{x \to 1} \frac{x^5 - 1}{x^3 - 1} = \lim_{x \to 1} \frac{5x^4}{3x^2} = \frac53$. The rule applies on intervals near 1 that do not contain 0, where $g'(x) = 3x^2 \ne 0$.
2. For $\displaystyle\lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2}$ the rule gives the quotient $\dfrac{\frac12 (1 + x)^{-1/2} - \frac12}{2x}$, which is again of the form $0/0$. Apply the rule to it once more: the quotient of the derivatives is $-\tfrac14 (1 + x)^{-3/2} / 2$, which tends to $-\tfrac18$. So the second quotient tends to $-\tfrac18$, and by the rule the first one does too.
3. With the derivatives $\sin' = \cos$ and $\cos' = -\sin$ of Chapter 16, and the limit $\sin x / x \to 1$ from the same chapter, $\displaystyle\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \lim_{x \to 0} \frac{\sin x}{2x} = \frac12$.
:::

In the second example the rule was used twice. Each step needs its hypotheses: both functions tend to 0, and the derivative of the denominator is not 0 near the point. The rule then goes backwards: the limit of the last quotient gives the limit of the one before.

The rule has other forms. For $x \to \infty$, put $F(t) = f(1/t)$ and $G(t) = g(1/t)$ for small $t > 0$. By @thm:chain-rule, $F'(t)/G'(t) = f'(1/t)/g'(1/t)$, so the rule at $0^+$ for $F$ and $G$ gives the rule at $\infty$ for $f$ and $g$. The rule also holds when $|g(x)| \to \infty$ instead of $f(x), g(x) \to 0$, with the same proof idea but more care; @exr:mvt-lhopital-infinity proves this form. With it and the derivatives of Chapter 16, one finds that $\ln x / x^{r} \to 0$ as $x \to \infty$ for each $r > 0$.

::: pitfall pit:mvt-lhopital-hypotheses
The rule needs the form $0/0$ (or $\infty/\infty$). For $\lim_{x \to 1} (x^2 + 1)/(x + 1)$ the quotient of the derivatives is $2x/1 \to 2$, but the limit is $2/2 = 1$, by continuity. Also, the rule gives no information when $f'/g'$ has no limit. For $f(x) = x^2 \sin(1/x)$ and $g(x) = x$, the quotient $f(x)/g(x) = x \sin(1/x)$ tends to 0, but $f'(x)/g'(x) = 2x \sin(1/x) - \cos(1/x)$ has no limit at 0 (Chapter 16).
:::

::: check chk:mvt-lhopital
1. Compute $\lim_{x \to 0} \big((1 + x)^{1/3} - 1\big)/x$.
2. Compute $\lim_{x \to 2} (x^4 - 16)/(x^3 - 8)$.
3. Compute $\lim_{x \to 0} \big((1 + x)^{1/2} - 1 - x/2 + x^2/8\big)/x^3$ with the rule three times.
:::
