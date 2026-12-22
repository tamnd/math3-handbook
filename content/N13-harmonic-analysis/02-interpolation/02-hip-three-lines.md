---
title: The three lines theorem
---

Let $S = \{ z \in \mathbb{C} : 0 \le \operatorname{Re} z \le 1 \}$, a closed strip. The maximum modulus principle bounds an analytic function on a bounded region by its values on the boundary. The strip is not bounded, so a condition at infinity must replace a part of the boundary. The proof of the next theorem multiplies the function by a factor that is close to $1$ on each bounded part of the strip and tends to $0$ at infinity.

::: theorem thm:hip-three-lines (Three lines theorem)
Let $F$ be continuous and bounded on $S$ and holomorphic inside $S$. For $0 \le x \le 1$ let $M_x = \sup_{y \in \mathbb{R}} |F(x + iy)|$. Then
$$ M_x \le M_0^{1 - x} M_1^{x} \qquad (0 < x < 1) . $$ {#eq:hip-three-lines}
:::

::: proof
Let $\delta > 0$, and put $m_0 = M_0 + \delta$ and $m_1 = M_1 + \delta$, so that no number is $0$. For $\varepsilon > 0$ let
$$ G(z) = F(z) \, m_0^{z - 1} m_1^{-z} , \qquad G_\varepsilon(z) = G(z) \, e^{\varepsilon (z^2 - 1)} . $$
With $z = x + iy$ we have $|m_0^{z-1} m_1^{-z}| = m_0^{x-1} m_1^{-x}$. This number is at most a constant on $S$, so $G$ is bounded, say $|G| \le K$. On the line $x = 0$ it is $m_0^{-1}$, and on the line $x = 1$ it is $m_1^{-1}$. So $|G| \le 1$ on both sides of the strip.

Next, $\operatorname{Re}(z^2 - 1) = x^2 - 1 - y^2 \le -y^2$ on $S$, so $|G_\varepsilon(z)| \le |G(z)| \, e^{-\varepsilon y^2}$. Choose $R$ with $K e^{-\varepsilon R^2} \le 1$. Then $|G_\varepsilon| \le 1$ on the four sides of the rectangle $0 \le x \le 1$, $|y| \le R$, and by @cor:cif-maximum-boundary also inside it. For $|y| \ge R$ the same bound holds by the choice of $R$. So $|G_\varepsilon| \le 1$ on $S$ for every $\varepsilon > 0$.

For fixed $z$ let $\varepsilon \to 0$. Then $|G(z)| \le 1$, that is, $|F(z)| \le m_0^{1-x} m_1^{x}$. Now let $\delta \to 0$.
:::

This is the **three lines theorem** of Hadamard. The three lines are $\operatorname{Re} z = 0$, $\operatorname{Re} z = x$ and $\operatorname{Re} z = 1$. The theorem holds for every strip $a \le \operatorname{Re} z \le b$ after the substitution $z \mapsto a + (b - a) z$. So $x \mapsto \log M_x$ lies below each of its chords: it is a convex function on $[0, 1]$, if $F$ is not $0$.

::: example ex:hip-three-lines (Two functions)
Let $m_0, m_1 > 0$ and $F(z) = m_0^{1-z} m_1^{z}$. Then $M_x = m_0^{1-x} m_1^x$, so the theorem gives the best bound that uses $M_0$ and $M_1$ only.

Let $F(z) = e^{3z^2 - 2z}$. Here $|F(x + iy)| = e^{3x^2 - 2x - 3y^2}$, so $M_x = e^{3x^2 - 2x}$, $M_0 = 1$ and $M_1 = e$. The theorem says that $M_x \le e^x$, that is, $3x^2 - 2x \le x$. At $x = \frac13$ the two sides of @eq:hip-three-lines are $0.7165$ and $1.3956$. @fig:hip-three-lines shows the two curves.
:::

::: figure fig:hip-three-lines {fig=n13-hip-three-lines width=0.7}
The supremum $M_x$ of $|e^{3z^2 - 2z}|$ on the line $\operatorname{Re} z = x$, on a logarithmic scale. The curve $\log M_x = 3x^2 - 2x$ is convex and lies below its chord from $x = 0$ to $x = 1$.
:::

## How much growth is allowed

A bounded function is more than the proof needs, but some condition is necessary. Take $F(z) = e^{-i e^{\pi i z}}$. For $z = x + iy$ we have $-i e^{\pi i z} = e^{-\pi y} (\sin \pi x - i \cos \pi x)$, so
$$ |F(x + iy)| = \exp\big( e^{-\pi y} \sin \pi x \big) . $$ {#eq:hip-bad-growth}
On the two sides of the strip $\sin \pi x = 0$ and $|F| = 1$. On the line $x = \frac12$ the function has no bound as $y \to -\infty$. Its size is $\exp(e^{\pi |y|})$, and this is the exact limit of what must be forbidden.

::: proposition prop:hip-growth (Three lines with growth) {lean="none: Mathlib has the bounded case, and its Phragmen-Lindelof file has a strip version with other hypotheses"}
Let $F$ be continuous on $S$ and holomorphic inside $S$. Suppose that there are constants $A < \infty$ and $a < \pi$ with
$$ |F(x + iy)| \le \exp\big( A e^{a |y|} \big) \qquad (0 \le x \le 1, \ y \in \mathbb{R}) . $$ {#eq:hip-growth}
If $|F| \le M_0$ on $\operatorname{Re} z = 0$ and $|F| \le M_1$ on $\operatorname{Re} z = 1$, then @eq:hip-three-lines holds.
:::

::: proof
Let $G$ be as in the last proof. It satisfies @eq:hip-growth with another $A$. Let $a < b < \pi$ with $b > 0$, and put $G_\varepsilon(z) = G(z) \exp\big( {-2\varepsilon} \cos( b (z - \frac12) ) \big)$. The real part of $\cos(b(z - \frac12))$ is $\cos(b(x - \frac12)) \cosh(by) \ge \cos(\frac b2) \cosh(by)$, and $c = \cos \frac b2 > 0$ because $b < \pi$. So
$$ |G_\varepsilon(x + iy)| \le |G(x + iy)| \, e^{-2\varepsilon c \cosh(by)} \le \exp\big( A e^{a|y|} - \varepsilon c \, e^{b|y|} \big) . $$
The right side tends to $0$ as $|y| \to \infty$, since $b > a$. On the two sides of the strip $|G_\varepsilon| \le |G| \le 1$. As before, the maximum principle on large rectangles gives $|G_\varepsilon| \le 1$ on $S$, and $\varepsilon \to 0$ gives $|G| \le 1$.
:::

The function of @eq:hip-bad-growth has $a = \pi$, so the condition $a < \pi$ cannot be weakened to $a \le \pi$. N8 met the same threshold in a sector: the map $z \mapsto e^{i\theta z}$ takes the strip to a sector of the angle $\theta$, and @prop:uncp-phragmen-lindelof allows growth of an order below $\frac{\pi}{\theta}$.

::: check chk:hip-three-lines
1. Let $F(z) = \frac{1}{1 + z}$. Find $M_x$, and check that $\log M_x$ is convex.
2. Suppose that $F$ is as in the theorem and $M_0 = 0$. What is $F$?
3. The function $e^{z^2}$ and the function $e^{-z^2}$ are both entire. Which one is bounded on $S$? Does @prop:hip-growth apply to the other one?
:::
