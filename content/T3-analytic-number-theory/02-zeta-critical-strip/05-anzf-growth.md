---
title: Growth in the strip
---

A little to the right of the strip, at $\sigma = 1 + \delta$, $\zeta$ is bounded. A little to the left, at $\sigma = -\delta$, it has the size $|t|^{1/2 + \delta}$ by @eq:anzf-factor and @prop:anzf-factor-size. The exponents of $|t|$ are about $0$ and $\frac12$. So one may guess that the exponent at $\sigma = \frac12$ is at most the mean, $\frac14$. The tool for such a guess is the maximum principle. But a strip is not bounded, and the principle needs help at infinity.

::: example ex:anzf-pl-failure (Bounded on the edges, large inside)
Let $f(s) = e^{\cos s}$ in the strip $-\frac\pi2 \le \sigma \le \frac\pi2$. Since $\operatorname{Re} \cos(\sigma + it) = \cos \sigma \cosh t$, on both edges $|f(s)| = 1$. On the middle line $f(it) = e^{\cosh t}$. This is $43$ at $t = 2$ and $7.2 \cdot 10^{11}$ at $t = 4$.
:::

The function of the example grows like $e^{\frac12 e^{|t|}}$. The next theorem says that a function that breaks the maximum principle in this strip must grow about so fast.

::: theorem thm:anzf-phragmen-lindelof (Phragmén-Lindelöf theorem for a strip)
Let $a < b$. Let $f$ be continuous for $a \le \sigma \le b$ and holomorphic for $a < \sigma < b$. Suppose that there are constants $C > 0$ and $0 < c < \frac{\pi}{b - a}$ with
$$ |f(\sigma + it)| \le \exp\big( C e^{c|t|} \big) \qquad \text{in the strip.} $$ {#eq:anzf-pl-growth}
If $|f(s)| \le M$ on both lines $\sigma = a$ and $\sigma = b$, then $|f(s)| \le M$ in the whole strip.

The same holds for the half-strip $a \le \sigma \le b$, $t \ge t_0$, if $|f(s)| \le M$ on its whole boundary.
:::

This is the **Phragmén-Lindelöf theorem for a strip**. In the example $b - a = \pi$ and $c = 1$, so the condition on $c$ cannot be weakened.

::: proof
We multiply $f$ by a function that is near $1$ and tends to $0$ faster than $f$ can grow. We may suppose $M > 0$. Let $m = \frac{a + b}{2}$, choose $d$ with $c < d < \frac{\pi}{b - a}$, and let $\varepsilon > 0$. Put $g(s) = f(s) \exp\big( -\varepsilon \cos(d(s - m)) \big)$. For $s$ in the strip, $|d(\sigma - m)| \le \frac{d(b - a)}{2} < \frac\pi2$. With $\kappa = \cos\frac{d(b - a)}{2} > 0$ we get $\operatorname{Re} \cos(d(s - m)) = \cos(d(\sigma - m)) \cosh(dt) \ge \kappa \cosh(dt) > 0$. So $|g| \le |f|$, and $|g(s)| \le \exp\big( C e^{c|t|} - \frac12 \varepsilon \kappa e^{d|t|} \big)$. Since $d > c$ this tends to $0$ as $|t| \to \infty$. Choose $T$ with $|g(s)| \le M$ for $|t| \ge T$. On the boundary of the rectangle $a \le \sigma \le b$, $|t| \le T$ we have $|g| \le M$, and by @cor:cif-maximum-boundary this holds inside too. So $|g(s)| \le M$ in the whole strip. For fixed $s$ let $\varepsilon \to 0$. Then $g(s) \to f(s)$, and $|f(s)| \le M$. In a half-strip, use the rectangle $t_0 \le t \le T$.
:::

## The convexity bound

For $\zeta$ there are two obstacles. The first is the pole at $1$. One can remove it with the factor $s - 1$, or leave it out with a half-strip $t \ge 1$, as we do. The second is that $\zeta$ is not bounded on the left edge. So we divide it by a holomorphic function of the expected size.

::: theorem thm:anzf-convexity (Convexity bound)
Let $\varepsilon > 0$. For $0 \le \sigma \le 1$ and $|t| \ge 1$,
$$ \zeta(\sigma + it) = O_\varepsilon\big( |t|^{\frac{1 - \sigma}{2} + \varepsilon} \big) . $$ {#eq:anzf-convexity}
In particular $\zeta(\frac12 + it) = O_\varepsilon(|t|^{1/4 + \varepsilon})$.
:::

::: proof
Since $\zeta(\bar s) = \overline{\zeta(s)}$, let $t \ge 1$. We may suppose $\varepsilon \le \frac12$, and we put $\delta = 2\varepsilon$. In the half-strip $H$ given by $-\delta \le \sigma \le 1 + \delta$, $t \ge 1$, the number $-is = t - i\sigma$ has a positive real part. So $G(s) = \zeta(s) \exp\big( -\frac12 (1 + \delta - s) \log(-is) \big)$ is holomorphic in $H$. The real part of $(1 + \delta - s) \log(-is)$ is $(1 + \delta - \sigma) \log|s| + t \arg(-is)$, and $|t \arg(-is)| = |t \arctan\frac\sigma t| \le |\sigma| \le 2$. So
$$ |G(s)| = |\zeta(s)| \cdot |s|^{-\frac{1 + \delta - \sigma}{2}} \cdot e^{\eta} \qquad \text{with } |\eta| \le 1 . $$ {#eq:anzf-convexity-weight}
We check the boundary of $H$. For $\sigma = 1 + \delta$ the power is $1$ and $|\zeta(s)| \le \zeta(1 + \delta)$. For $\sigma = -\delta$, $|\zeta(s)| = |X(s)| \, |\zeta(1 + \delta - it)| = O_\delta(t^{1/2 + \delta})$ by @prop:anzf-factor-size, and the power in @eq:anzf-convexity-weight has the exponent $-\frac12 - \delta$. The segment at $t = 1$ is compact. So $|G| \le M$ on the boundary, and $M$ depends only on $\delta$. By @cor:anzf-polynomial-growth $\zeta$ grows in $H$ at most like a power of $t$, so @eq:anzf-pl-growth holds for each $c > 0$. By the theorem of Phragmén and Lindelöf, $|G| \le M$ in $H$. Since $|s| \le 3t$, this gives $\zeta(s) = O_\delta(t^{(1 + \delta - \sigma)/2})$, and $\frac\delta2 = \varepsilon$.
:::

The exponent $\frac14$ on the critical line is called the **convexity bound**, because the exponents lie on a line segment between the two edges (@fig:anzf-growth). Numbers suggest that the truth is lower. The largest value of $|\zeta(\frac12 + it)|$ for $1 \le t \le T$ is $1.55$ for $T = 10$, $4.48$ for $T = 100$ and $9.41$ for $T = 1000$.

::: figure fig:anzf-growth {fig=t3-anzf-growth width=0.75}
Exponents $a$ with $\zeta(\sigma + it) = O_\varepsilon(|t|^{a + \varepsilon})$. For $\sigma \ge 1$ and $\sigma \le 0$ the exponent is known (solid). Between them the convexity bound is the segment (dashed). The Lindelöf hypothesis gives the lowest possible curve (dotted). The point at $\sigma = \frac12$ is the value $\frac{13}{84}$.
:::

Three facts are stated here without proof. The exponent $\frac16$ on the critical line is due to Hardy, Littlewood and Weyl [@titchmarsh1986, Chapter 5]. The best exponent known in 2026 is $\frac{13}{84} = 0.1547\ldots$ [@bourgain2017]. The Lindelöf hypothesis says that the exponent is $0$, so that $\zeta(\frac12 + it) = O_\varepsilon(|t|^\varepsilon)$ [@lindelof1908]. It has no refereed proof as of December 2026. Chapter 12 shows that it follows from the Riemann hypothesis. A preprint of OpenAI, dated December 11, 2026, claims the Riemann hypothesis [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. The maximum of $|\zeta(\frac12 + it)|$ for $1 \le t \le T$ is not bounded as $T$ grows, by @exr:anzf-unbounded.

## Near the line 1

Chapters 3 and 6 work close to the line $\sigma = 1$. There a logarithm takes the place of the power.

::: proposition prop:anzf-near-one (Bounds near the line 1)
Let $A > 0$. For $|t| \ge 2$, $\sigma \ge \frac12$ and $\sigma \ge 1 - \frac{A}{\log|t|}$,
$$ \zeta(\sigma + it) = O_A(\log |t|) , \qquad \zeta'(\sigma + it) = O_A(\log^2 |t|) . $$ {#eq:anzf-near-one}
:::

::: proof
For $\sigma \ge 2$ both functions are bounded by their values at $2$. We prove the first bound for $\sigma \le 2$ in a wider region, with $\sigma \ge \frac18$ and $|t| \ge \frac32$. Take $x = |t|$ in @lem:anzf-approximation. For $n \le |t|$ we have $n^{-\sigma} \le n^{-1} n^{A/\log|t|} \le \frac{e^A}{n}$, so the sum is at most $e^A (1 + \log|t|)$. The next term is at most $\frac{|t|^{1 - \sigma}}{|t|} \le 1$, and the error is $O(1)$.

For the derivative, let $\sigma \le 2$ and $r = \frac{1}{4 \log|t|} \le 0.37$. A point $s' = \sigma' + it'$ with $|s' - s| = r$ has $\sigma' \ge \frac18$ and $|t'| \ge \frac32$. Moreover $\log|t'| \le 2 \log|t|$, so $\sigma' \ge 1 - \frac{A + 1}{\log|t|} \ge 1 - \frac{2A + 2}{\log|t'|}$. So the first bound holds at $s'$ with $2A + 2$ in place of $A$. Cauchy's estimate @eq:cif-estimates on the circle gives $|\zeta'(s)| \le \frac1r O_A(\log|t|) = O_A(\log^2|t|)$.
:::

::: check chk:anzf-growth
1. What does @thm:anzf-convexity give for $\zeta(\frac34 + it)$?
2. A function is holomorphic and in absolute value at most $e^{|t|}$ in the strip $0 \le \sigma \le 1$, and in absolute value at most $5$ on both edges. How large can it be inside?
3. Why can we not use @thm:anzf-phragmen-lindelof for $\zeta$ itself in the strip $-1 \le \sigma \le 2$?
:::
