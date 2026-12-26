---
title: Continuity
---

For a polynomial $p$, @ex:cont-limit-algebra found $\lim_{x \to a} p(x) = p(a)$: the limit is the value. For $H$ of @ex:cont-no-limit this fails at 0, and the graph of $H$ has a break there. At school a continuous function is one whose graph can be drawn without lifting the pen. The definition makes the idea precise at one point at a time: small changes of $x$ near $a$ give small changes of $f(x)$ near $f(a)$.

Take $f(x) = x^2$ at $a = 1$ again. To get $|x^2 - 1| < 0.01$ it is enough that $|x - 1| < 0.0033$, by the recipe $\delta = \min(1, \varepsilon/3)$ of @ex:cont-limit-proofs. This is the box of @fig:cont-epsilon-delta, but now the centre of the box is the point $(a, f(a))$ of the graph, and the point $x = a$ is allowed.

::: definition def:continuous-at (Continuity at a point)
Let $f : D \to \mathbb{R}$ and $a \in D$. The function $f$ is **continuous** at $a$ when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ |f(x) - f(a)| < \varepsilon \quad\text{for all } x \in D \text{ with } |x - a| < \delta . $$
If $f$ is not continuous at $a$, it is discontinuous at $a$, and $a$ is a discontinuity of $f$.
:::

::: lean def:continuous-at
:::

The definition differs from @def:function-limit in two ways: $a$ must be in $D$, and $L$ is $f(a)$. If $a$ is a point of $D$ with other points of $D$ arbitrarily close to it, then the two definitions agree: $f$ is continuous at $a$ exactly when $\lim_{x \to a} f(x) = f(a)$. This is the form we use most. If $a$ has no other points of $D$ near it, as $a = 1$ in $D = \{1, 2, 3\}$, then a small $\delta$ leaves only $x = a$, and each $f$ is continuous at $a$.

::: definition def:continuous-on (Continuity on a set)
Let $f : D \to \mathbb{R}$ and $S \subseteq D$. The function $f$ is continuous on $S$ when it is continuous at each point of $S$. A **continuous function** is a function that is continuous at each point of its domain.
:::

::: lean def:continuous-on
:::

With @thm:sequential-criterion, continuity is a statement about sequences, and this is how we use it in most proofs.

::: corollary cor:cont-sequential (Sequential continuity)
A function $f : D \to \mathbb{R}$ is continuous at $a \in D$ if and only if $f(x_n) \to f(a)$ for every sequence $(x_n)$ in $D$ with $x_n \to a$.
:::

::: proof
The terms with $x_n = a$ have $f(x_n) = f(a)$, so they change nothing. For the other terms, use @thm:sequential-criterion with $L = f(a)$. If $a$ has no other points of $D$ near it, each sequence in $D$ that tends to $a$ is equal to $a$ from some index on, and both sides are true.
:::

::: lean cor:cont-sequential
:::

So a continuous function commutes with limits of sequences: $f(\lim x_n) = \lim f(x_n)$. The rules of @sec:cont-limit-algebra give the first continuous functions.

::: theorem thm:continuity-algebra (Sums, products and quotients of continuous functions)
Let $f$ and $g$ be continuous at $a \in D$. Then $f + g$, $cf$ for each number $c$, and $fg$ are continuous at $a$. If $g(a) \ne 0$, then $f/g$ is continuous at $a$.
:::

::: proof
Let $x_n \to a$ in $D$. By @cor:cont-sequential, $f(x_n) \to f(a)$ and $g(x_n) \to g(a)$. Then @thm:limit-algebra gives $f(x_n) + g(x_n) \to f(a) + g(a)$, and the same for $cf$ and $fg$, so @cor:cont-sequential gives continuity. For $f/g$, the domain is the set of $x \in D$ with $g(x) \ne 0$, and for a sequence in this domain $g(x_n) \to g(a) \ne 0$, so $f(x_n)/g(x_n) \to f(a)/g(a)$.
:::

::: lean thm:continuity-algebra
:::

::: proposition prop:polynomials-continuous (Polynomials are continuous)
Each polynomial $p(x) = c_0 + c_1 x + \dots + c_k x^k$ is continuous on $\mathbb{R}$. Each rational function $p/q$, with polynomials $p$ and $q$, is continuous at each $a$ with $q(a) \ne 0$.
:::

::: proof
A constant function is continuous, with any $\delta$. The function $x \mapsto x$ is continuous, with $\delta = \varepsilon$. By @thm:continuity-algebra and induction on $j$, each power $x^j = x \cdot x^{j - 1}$ is continuous, so each $c_j x^j$ is continuous, and so is their sum. The statement on $p/q$ is the quotient part of @thm:continuity-algebra.
:::

::: lean prop:polynomials-continuous
:::

Some functions are not built from $x$ by the four operations. For them we go back to the definition.

::: example ex:cont-sqrt (Two more continuous functions)
1. The absolute value. The inequality $\big||x| - |a|\big| \le |x - a|$ (from the triangle inequality, @thm:reals-triangle) shows that $\delta = \varepsilon$ works at each $a$. So $x \mapsto |x|$ is continuous on $\mathbb{R}$.
2. The square root on $[0, \infty)$. At $a > 0$,
$$ \left|\sqrt x - \sqrt a\right| = \frac{|x - a|}{\sqrt x + \sqrt a} \le \frac{|x - a|}{\sqrt a} , $$
so $\delta = \varepsilon\sqrt a$ works. At $a = 0$, $\sqrt x < \varepsilon$ when $0 \le x < \varepsilon^2$, so $\delta = \varepsilon^2$ works. The $\delta$ depends on $a$: near 0 it must be smaller. Chapter 6 returns to this question with uniform continuity.
:::

Next comes composition. If $g$ is continuous at $a$ and $f$ is continuous at $g(a)$, then a small change of $x$ gives a small change of $g(x)$, which gives a small change of $f(g(x))$. @fig:cont-composition draws the two steps.

::: figure fig:cont-composition {fig=n1-composition-continuity width=0.8}
Continuity of $f \circ g$ at $a$ in two steps. The target is the interval of half-width $\varepsilon$ around $f(b)$, with $b = g(a)$. Continuity of $f$ at $b$ gives an interval of half-width $\eta$ around $b$ that $f$ maps into the target. Continuity of $g$ at $a$ gives an interval of half-width $\delta$ around $a$ that $g$ maps into the middle interval.
:::

::: theorem thm:composition-continuous (Compositions of continuous functions)
Let $g : D \to \mathbb{R}$ and $f : E \to \mathbb{R}$ with $g(x) \in E$ for all $x \in D$. If $g$ is continuous at $a$ and $f$ is continuous at $b = g(a)$, then $f \circ g$ is continuous at $a$.
:::

::: proof
Let $\varepsilon > 0$. Since $f$ is continuous at $b$, there is an $\eta > 0$ with $|f(y) - f(b)| < \varepsilon$ for all $y \in E$ with $|y - b| < \eta$. Since $g$ is continuous at $a$, applied with $\eta$ in the place of $\varepsilon$, there is a $\delta > 0$ with $|g(x) - b| < \eta$ for all $x \in D$ with $|x - a| < \delta$. For such $x$ put $y = g(x)$: then $y \in E$ and $|y - b| < \eta$, so $|f(g(x)) - f(g(a))| < \varepsilon$.
:::

::: lean thm:composition-continuous
:::

For example $\sqrt{1 + x^2}$ is continuous on $\mathbb{R}$: it is the square root of a polynomial with positive values. In the same way $|p(x)|$ is continuous for each polynomial $p$. Continuity also keeps the sign of a value near the point, and Chapter 6 uses this fact in the proof of the intermediate value theorem.

::: proposition prop:cont-sign (Continuous functions keep their sign near a point)
Let $f$ be continuous at $a$ with $f(a) > 0$. Then there is a $\delta > 0$ such that $f(x) > f(a)/2 > 0$ for all $x \in D$ with $|x - a| < \delta$. The same holds with all signs reversed.
:::

::: proof
Apply @def:continuous-at with $\varepsilon = f(a)/2$. For $|x - a| < \delta$ we get $f(x) > f(a) - \varepsilon = f(a)/2$.
:::

::: lean prop:cont-sign
:::

::: pitfall pit:cont-limit-of-composition
For limits, as opposed to continuity, the outer function must be continuous. Let $g(x) = 0$ for all $x$, and let $f(y) = 1$ for $y \ne 0$ and $f(0) = 0$. Then $\lim_{x \to 0} g(x) = 0$ and $\lim_{y \to 0} f(y) = 1$, but $f(g(x)) = 0$ for all $x$, so $\lim_{x \to 0} f(g(x)) = 0 \ne 1$. The rule "$\lim f(g(x)) = f(\lim g(x))$" holds when $f$ is continuous at the limit of $g$ (@exr:cont-limit-composition).
:::

::: remark rem:cont-domain-matters (The domain matters)
Continuity depends on the domain. The function $H$ is not continuous at 0 as a function on $\mathbb{R}$. Its restriction to $[0, \infty)$ is the constant 1, which is continuous. The function $1/x$ on $D = \mathbb{R} \setminus \{0\}$ is continuous at each point of its domain, so it is a continuous function, although its graph has two pieces. It has no value at 0, so the question of continuity at 0 does not arise.
:::

::: check chk:cont-continuity
1. Give a $\delta$ for the continuity of $x^2$ at $a = 3$ with $\varepsilon = 0.1$.
2. At which points is $\dfrac{x + 1}{x^2 - 4}$ continuous? Name the results that you use.
3. Show with @cor:cont-sequential that $H$ is not continuous at 0, using one sequence.
:::
