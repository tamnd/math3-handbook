---
title: Solving by radicals
---

The roots of $x^2 + bx + c$ are $(-b \pm \sqrt{b^2 - 4c})/2$. Each root comes from the coefficients by the four field operations and one square root. This section finds a formula of the same kind for the cubic, and then makes the phrase "by radicals" precise.

## Cardano's formula

The substitution $x = y - a/3$ turns $x^3 + ax^2 + bx + c$ into a cubic in $y$ with no square term. So it is enough to solve a depressed cubic $x^3 + px + q$. Try $x = u + v$. Since $(u + v)^3 = u^3 + v^3 + 3uv(u + v)$,
$$ x^3 + px + q = u^3 + v^3 + q + (3uv + p)(u + v) . $$
Choose $u$ and $v$ with $uv = -p/3$. Then the last term vanishes, and we need $u^3 + v^3 = -q$. So the cubes $u^3$ and $v^3$ have sum $-q$ and product $-p^3/27$. They are the two roots of the quadratic $z^2 + qz - p^3/27$, which the quadratic formula solves.

::: proposition prop:kumm-cardano (Cardano's formula)
Let $p, q \in \mathbb{C}$, not both 0. Choose a square root $d$ of $q^2/4 + p^3/27$ with $-q/2 + d \neq 0$, and a cube root $u$ of $-q/2 + d$. Put $v = -p/(3u)$. Then the roots of $x^3 + px + q$, with multiplicity, are
$$ u + v, \qquad \omega u + \omega^2 v, \qquad \omega^2 u + \omega v . $$
:::

::: proof
The choice of $d$ is possible. If $d = 0$ and $-q/2 + d = 0$, then $q = 0$ and $p^3 = 27d^2 = 0$, against the hypothesis. If $d \neq 0$, the two values $-q/2 \pm d$ differ, so one of them is not 0.

Since $(-q/2 + d)(-q/2 - d) = q^2/4 - d^2 = -p^3/27$, we get $v^3 = -p^3/(27u^3) = -q/2 - d$. So $u^3 + v^3 = -q$ and $uv = -p/3$. Next, expanding the right side with $\omega^3 = 1$ and $1 + \omega + \omega^2 = 0$ proves the identity
$$ a^3 + b^3 + c^3 - 3abc = (a + b + c)(a + \omega b + \omega^2 c)(a + \omega^2 b + \omega c) . $$
Put $a = -x$, $b = u$ and $c = v$. The left side becomes $-x^3 + u^3 + v^3 + 3uvx = -(x^3 + px + q)$. The right side is $(-x + u + v)(-x + \omega u + \omega^2 v)(-x + \omega^2 u + \omega v)$. Multiplying both sides by $-1$ gives
$$ x^3 + px + q = (x - (u + v))(x - (\omega u + \omega^2 v))(x - (\omega^2 u + \omega v)) . $$
:::

::: lean prop:kumm-cardano
:::

The three expressions of @prop:kumm-cardano are **Cardano's formula**. Written out, the first root is
$$ x = \sqrt[3]{-\frac q2 + \sqrt{\frac{q^2}{4} + \frac{p^3}{27}}} + \sqrt[3]{-\frac q2 - \sqrt{\frac{q^2}{4} + \frac{p^3}{27}}} , $$
where the two cube roots must have product $-p/3$. The algorithm below follows the proposition. It chooses the second cube root from the first, as the proof does.

::: algorithm alg:kumm-cardano (Cardano's formula)
1. let $d$ be a square root of $q^2/4 + p^3/27$
2. let $u$ be a cube root of $-q/2 + d$, and if $u = 0$, a cube root of $-q/2 - d$
3. if $u \neq 0$, put $v \gets -p/(3u)$, and otherwise $v \gets 0$
4. return $u + v$, $\omega u + \omega^2 v$, $\omega^2 u + \omega v$
:::

```go file=examples/A5/radicals/radicals.go region=cardano
d := cmplx.Sqrt(q*q/4 + p*p*p/27) // the square root in the formula
u := Cbrt(-q/2 + d)
if cmplx.Abs(u) < 1e-12 {
    u = Cbrt(-q/2 - d) // use the other sign when this cube root is 0
}
var v complex128
if u != 0 {
    v = -p / (3 * u) // choose v so that uv = -p/3
}
w := Omega
return [3]complex128{u + v, w*u + w*w*v, w*w*u + w*v}
```

::: example ex:kumm-bombelli (Three real roots from complex cube roots)
Take $x^3 - 15x - 4$, so $p = -15$ and $q = -4$. Then $q^2/4 + p^3/27 = 4 - 125 = -121$, and $d = 11i$. A cube root of $2 + 11i$ is $u = 2 + i$, since
$$ (2 + i)^3 = 8 + 12i - 6 - i = 2 + 11i . $$
Then $v = 15/(3(2 + i)) = 5/(2 + i) = 2 - i$, and the first root is $u + v = 4$. Since $v = \bar u$ and $\omega^2 = \bar\omega$, the other two roots are $2\operatorname{Re}(\omega u) = -2 - \sqrt 3$ and $2\operatorname{Re}(\omega^2 u) = -2 + \sqrt 3$.
:::

All three roots are real, but the formula reaches them through the complex numbers $2 \pm 11i$. This happens for every cubic with three distinct real roots: then $q^2/4 + p^3/27 < 0$, as @sec:kumm-cubic-quartic shows. When the cubic is irreducible, the old name for this case is the casus irreducibilis, and @exr:kumm-casus proves that then no formula with real radicals avoids it.

::: pitfall pit:kumm-pair-roots (The cube roots must be paired)
Each of the two cube roots in the written formula has three values, which gives nine sums. Only three of them are roots. For $x^3 - 15x - 4$, the sum $(2 + i) + \omega(2 - i)$ is not real, so it is not a root. The condition $uv = -p/3$ picks the right pairs.
:::

## Radical extensions

A formula by radicals builds its answer in steps. Each step takes an $n$-th root of an element already built. For $x^3 + px + q$ over a field $K \subseteq \mathbb{C}$, the steps are
$$ K \subseteq K(d) \subseteq K(d, \omega) \subseteq K(d, \omega, u) , $$
with $d^2 \in K$, $\omega^3 = 1 \in K$ and $u^3 = -q/2 + d \in K(d)$. Here $d$ is chosen as in @prop:kumm-cardano, so $u \neq 0$ unless $p = q = 0$. When $u \neq 0$, all three roots of the cubic lie in the last field, since $v = -p/(3u)$. When $p = q = 0$, the only root is 0.

::: definition def:kumm-radical-extension (Radical extension)
Let $K$ be a field of characteristic 0. A **radical tower** over $K$ is a chain of fields
$$ K = K_0 \subseteq K_1 \subseteq \dots \subseteq K_r $$
with $K_i = K_{i-1}(\alpha_i)$ and $\alpha_i^{n_i} \in K_{i-1}$ for some integer $n_i \geq 1$, for each $i$. An extension $L/K$ is a **radical extension** when $L = K_r$ for some radical tower over $K$.
:::

::: lean def:kumm-radical-extension
:::

For example, $\mathbb{Q}(\sqrt[3]{2}, \omega)$ is radical over $\mathbb{Q}$, with $\alpha_1 = \omega$, $n_1 = 3$, $\alpha_2 = \sqrt[3]{2}$ and $n_2 = 3$. The field $\mathbb{Q}(\sqrt{1 + \sqrt 2})$ is radical, with $\alpha_1 = \sqrt 2$ and $\alpha_2 = \sqrt{1 + \sqrt 2}$. A radical extension need not be normal: $\mathbb{Q}(\sqrt[3]{2})$ is radical but not normal over $\mathbb{Q}$.

We may take each $n_i$ prime. If $\alpha^{ab} \in K$, then $\beta = \alpha^b$ has $\beta^a \in K$, and $\alpha^b = \beta \in K(\beta)$. So the step $K \subseteq K(\alpha)$ splits into $K \subseteq K(\beta) \subseteq K(\beta, \alpha)$ with exponents $a$ and $b$. Repeating this splits every exponent into its prime factors.

::: definition def:kumm-solvable-radicals (Solvable by radicals)
Let $K$ be a field of characteristic 0. A polynomial $f \in K[x]$ is **solvable by radicals** over $K$ when there are a radical extension $R/K$ and a splitting field $L$ of $f$ over $K$ with $L \subseteq R$.
:::

::: lean def:kumm-solvable-radicals
:::

The tower above shows that every cubic over a subfield of $\mathbb{C}$ is solvable by radicals. The definition asks only that the roots lie in a radical extension. The splitting field itself need not be radical, as the next pitfall shows.

::: pitfall pit:kumm-contained (Solvable does not mean the splitting field is radical)
The roots of $x^3 - 3x + 1$ are $a_k = 2\cos(2\pi k/9)$ for $k = 1, 2, 4$, and $a_1^2 - 2 = a_2$, $a_2^2 - 2 = a_4$. So the splitting field is $L = \mathbb{Q}(a_1)$, of degree 3 and inside $\mathbb{R}$. It lies in the radical extension $\mathbb{Q}(\omega, \zeta)$ with $\zeta = e^{2\pi i/9}$ and $\zeta^3 = \omega$, since $a_1 = \zeta + \zeta^{-1}$. But $L$ is not radical over $\mathbb{Q}$. In a radical tower with top $L$ the degrees multiply to 3. So one step has degree 3 and the others have degree 1, and that step is $\mathbb{Q} \subseteq \mathbb{Q}(\beta) = L$ with $\beta^n \in \mathbb{Q}$. The conjugates of $\beta$ are roots of $x^n - \beta^n$, so they have the form $\eta\beta$ with $\eta^n = 1$. They lie in $L \subseteq \mathbb{R}$, since $L$ is a splitting field. The only real ones are $\pm\beta$. So $\beta$ has at most two conjugates, against degree 3.
:::

::: check chk:kumm-radicals
1. Solve $x^3 + 6x - 20$ by Cardano's formula. Show that $1 + \sqrt 3$ is a cube root of $10 + 6\sqrt 3$.
2. Write down a radical tower over $\mathbb{Q}$ whose top contains $\sqrt{2} + \sqrt[3]{1 + \sqrt 5}$.
3. Is $\mathbb{Q}(\sqrt 2, \sqrt 3)$ a radical extension of $\mathbb{Q}$? Is it normal?
:::
