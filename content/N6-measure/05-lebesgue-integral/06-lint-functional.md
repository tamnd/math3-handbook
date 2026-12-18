---
title: Integrals over sets and changes of variable
---

This section integrates over a part of the space and moves an integral along a map. The last result shows that an integrable function has a small integral over every set of small measure.

## Integrals over a set

::: definition def:lint-set-integral (Integral over a set)
Let $A$ be a measurable set. For a measurable $f \ge 0$, and for an integrable $f$,
$$ \int_A f \, d\mu = \int_X f \mathbf{1}_A \, d\mu . $$
:::

For $f \ge 0$ the map $A \mapsto \int_A f \, d\mu$ is additive on disjoint sets by @thm:lint-additive, since $f \mathbf{1}_{A \cup B} = f \mathbf{1}_A + f \mathbf{1}_B$. Chapter 6 shows that it is a measure. For a simple $f$ this is the measure $\nu$ of @sec:lint-simple. For $f$ on $[a, b]$ we write $\int_a^b f(x) \, dx$, as in @thm:lint-riemann.

## Image measures

The image measure $T_*\mu$ of @def:mfn-image moves the mass of $\mu$ along $T$. To integrate $g$ for $T_*\mu$, we can integrate $g \circ T$ for $\mu$.

::: proposition prop:lint-translation (Change of variable)
1. Let $T : X \to Y$ be measurable and $g : Y \to [0, \infty]$ measurable. Then $\int_Y g \, d(T_*\mu) = \int_X g \circ T \, d\mu$. The same holds for every $g$ that is integrable for $T_*\mu$, and then $g \circ T$ is integrable for $\mu$.
2. For $f$ integrable on $\mathbb{R}^n$ and $y \in \mathbb{R}^n$, $\int f(x + y) \, dx = \int f(x) \, dx$.
3. For $f$ integrable on $\mathbb{R}^n$ and $r \ne 0$, $\int f(rx) \, dx = |r|^{-n} \int f(x) \, dx$.
:::

::: proof
1. For $g = \mathbf{1}_B$ both sides are $\mu(T^{-1}(B)) = T_*\mu(B)$, since $\mathbf{1}_B \circ T = \mathbf{1}_{T^{-1}(B)}$. Both sides are linear in $g$ for simple $g \ge 0$ (@prop:lint-well-defined), so they agree for simple $g$. For measurable $g \ge 0$ take staircases $\varphi_n \uparrow g$ (@thm:mfn-simple-approx). Then $\varphi_n \circ T$ are simple and increase to $g \circ T$, and @thm:lint-simple-increasing gives the same limit on both sides. For an integrable $g$ apply this to $|g|$, $g^+$ and $g^-$, and note $(g \circ T)^+ = g^+ \circ T$.
2. Let $T(x) = x + y$. Then $T_*m(E) = m(E - y) = m(E)$ by @prop:omeas-dilation, so $T_*m = m$. Part 1 gives $\int f \circ T \, dm = \int f \, d(T_*m) = \int f \, dm$.
3. Let $T(x) = rx$. Then $T_*m(E) = m(r^{-1}E) = |r|^{-n} m(E)$, so $T_*m = |r|^{-n} m$. For a constant $c > 0$, $\int f \, d(cm) = c \int f \, dm$, first for indicators, then for simple functions, then by staircases. Part 1 finishes the proof.
:::

For example, $\int_0^1 \sqrt{2x} \, dx = \frac12 \int_0^2 \sqrt{u} \, du$ by part 3 with $r = 2$ and $f = \sqrt{u} \, \mathbf{1}_{[0, 2]}(u)$. Both sides are $\frac{\sqrt{2}\cdot 2}{3}$. In probability, part 1 is the rule $\mathbb{E}[g(X)] = \int g \, d\mu_X$ for a random variable $X$ with distribution $\mu_X$.

## Absolute continuity

An integrable function can be large, but only on a set of small measure. @fig:lint-absolute-continuity shows this for $f(x) = x^{-1/2}$ on $(0, 1]$, which is not bounded. Its integral over $(0, \delta)$ is
$$ \int_0^\delta x^{-1/2} \, dx = 2 \sqrt{\delta} , $$
which tends to $0$ with $\delta$. The same holds for every integrable function.

::: figure fig:lint-absolute-continuity {fig=n6-lint-absolute-continuity width=0.8}
The function $x^{-1/2}$, drawn on $(0, 0.2]$ and cut off at the height $8$, with the area over $(0, \delta)$ shaded for $\delta = 0.04$ and $\delta = 0.01$. The function is not bounded near $0$, but the areas are $0.4$ and $0.2$, and they tend to $0$ with $\delta$.
:::

::: theorem thm:lint-absolute-continuity (Absolute continuity of the integral)
Let $f$ be integrable. For each $\varepsilon > 0$ there is a $\delta > 0$ such that $\int_A |f| \, d\mu < \varepsilon$ for every measurable $A$ with $\mu(A) < \delta$.
:::

::: proof
By @def:lint-nonnegative there is a simple $\varphi$ with $0 \le \varphi \le |f|$ and $\int \varphi \, d\mu > \int |f| \, d\mu - \varepsilon/2$. Then $\int (|f| - \varphi) \, d\mu < \varepsilon/2$, since $\int |f| = \int (|f| - \varphi) + \int \varphi$ by @thm:lint-additive. A simple function takes finitely many values, so $\varphi \le M$ for some $M > 0$. Let $\delta = \varepsilon / (2M)$. If $\mu(A) < \delta$, then
$$ \int_A |f| \, d\mu = \int_A (|f| - \varphi) \, d\mu + \int_A \varphi \, d\mu < \frac{\varepsilon}{2} + M \mu(A) < \varepsilon . $$
:::

This property is the **absolute continuity of the integral**. The proof splits $|f|$ into a bounded part and a part with a small integral. The property gives a quick proof that $F(x) = \int_a^x f(t) \, dt$ is continuous for integrable $f$, since $|F(y) - F(x)| \le \int_x^y |f| \, dt$ and $m([x, y]) = y - x$.

::: check chk:lint-functional
1. Compute $\int_{\mathbb{R}} e^{-|x - 5|} \, dx$ from $\int_{\mathbb{R}} e^{-|x|} \, dx = 2$.
2. Let $T(x) = x^2$ on $[0, 1]$ with Lebesgue measure. What is $\int_{[0, 1]} y \, d(T_*m)(y)$?
3. Give $\delta$ in @thm:lint-absolute-continuity for $f = x^{-1/2}$ on $(0, 1]$ and $\varepsilon = 0.1$.
:::
