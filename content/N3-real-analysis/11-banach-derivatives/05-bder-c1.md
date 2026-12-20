---
title: Continuously differentiable maps
---

The inverse function theorem needs more than a derivative at one point. It needs the derivative near the point to stay close to the derivative at the point. The natural condition is that the derivative depends continuously on the point.

## The class $C^1$

Let $U \subseteq X$ be open, and let $f \colon U \to Y$ be differentiable. The derivative is then a map $Df \colon U \to L(X, Y)$ into a normed space, and we can ask whether it is continuous.

::: definition def:bder-c1 ($C^1$ map)
A map $f \colon U \to Y$ is a **$C^1$ map** when it is differentiable on $U$ and the map $Df \colon U \to L(X, Y)$ is continuous for the operator norm. We also say that $f$ is continuously differentiable, and write $f \in C^1(U, Y)$.
:::

::: lean def:bder-c1
:::

The continuity is for the operator norm: $\lVert Df(x) - Df(a) \rVert \to 0$ as $x \to a$. For $X = Y = \mathbb{R}$ the definition gives the functions with a continuous derivative. For $X = \mathbb{R}^n$ and $Y = \mathbb{R}^m$ the operator norm is equivalent to the max of the entries of the Jacobian matrix, so $f$ is $C^1$ exactly when its partial derivatives are continuous. The maps of the earlier sections are $C^1$.

1. A bounded linear map $A$ has the constant derivative $A$.
2. A bounded bilinear map $b$ has the derivative @eq:bder-bilinear, and $\lVert Db(x, y) - Db(x', y') \rVert \le 2 C \lVert (x - x', y - y') \rVert$.
3. For $g \in C^1(\mathbb{R})$ the superposition operator of @prop:bder-superposition has $\lVert DN(f) - DN(f_1) \rVert \le \lVert g' \circ f - g' \circ f_1 \rVert_\infty$. This tends to $0$ as $f_1 \to f$ by the uniform continuity of $g'$ on bounded intervals.
4. The inversion $B \mapsto B^{-1}$ of @prop:bder-inverse-operators has the derivative $H \mapsto -B^{-1} H B^{-1}$ at $B$. It depends continuously on $B$, since $B \mapsto B^{-1}$ is continuous.

When $Df$ is itself differentiable, its derivative $D^2 f(a)$ lies in $L(X, L(X, Y))$, and the classes $C^k$ follow in the same way. This chapter needs only $C^1$.

## Gâteaux derivatives that depend continuously on the point

@sec:bder-gateaux showed that a Gâteaux derivative at one point need not be a Fréchet derivative. If it exists on an open set and is continuous there, it is.

::: proposition prop:bder-gateaux-c1 (Continuous Gâteaux derivatives)
Let $f \colon U \to Y$ have a Gâteaux derivative $G(x) \in L(X, Y)$ at each $x \in U$, and let $G \colon U \to L(X, Y)$ be continuous. Then $f$ is a $C^1$ map, and $Df = G$.
:::

::: proof
Fix $a \in U$ and $\varepsilon > 0$. Choose $\delta > 0$ with $B(a, \delta) \subseteq U$ and $\lVert G(x) - G(a) \rVert \le \varepsilon$ for $x \in B(a, \delta)$. Let $\lVert h \rVert < \delta$, and put
$$ \varphi(t) = f(a + t h) - t \, G(a) h \qquad (0 \le t \le 1) . $$
For each $t$, the definition of the Gâteaux derivative at $a + t h$ in the direction $h$ gives
$$ \varphi'(t) = \lim_{s \to 0} \frac{f(a + t h + s h) - f(a + t h)}{s} - G(a) h = \big( G(a + t h) - G(a) \big) h . $$
So $\varphi$ is differentiable on $[0, 1]$, hence continuous, and $\lVert \varphi'(t) \rVert \le \varepsilon \lVert h \rVert$. By @lem:bder-mean-value-curve,
$$ \lVert f(a + h) - f(a) - G(a) h \rVert = \lVert \varphi(1) - \varphi(0) \rVert \le \varepsilon \lVert h \rVert . $$
This is @eq:bder-frechet with $A = G(a)$. So $Df(a) = G(a)$, and $Df = G$ is continuous.
:::

This gives a practical test. To show that a map is $C^1$, compute the directional derivatives, check that they form a bounded linear map, and check that this map depends continuously on the point. No bound on the remainder is needed. For maps on $\mathbb{R}^n$ a weaker test is enough: N2 shows that continuous partial derivatives give a $C^1$ map.

## Strict derivatives

The inverse function theorem uses one consequence of $C^1$: the linear map $Df(a)$ approximates the differences $f(x) - f(x')$ for all pairs of points near $a$, not only for the pairs with $x' = a$.

::: definition def:bder-strict (Strict derivative)
A map $f \colon U \to Y$ has the **strict derivative** $A \in L(X, Y)$ at $a \in U$ when
$$ \lim_{\substack{x, x' \to a \\ x \ne x'}} \frac{\lVert f(x) - f(x') - A (x - x') \rVert}{\lVert x - x' \rVert} = 0 . $$ {#eq:bder-strict}
We then say that $f$ is strictly differentiable at $a$.
:::

::: lean def:bder-strict
:::

With $x' = a$, @eq:bder-strict is @eq:bder-frechet, so a strict derivative is a Fréchet derivative. The converse fails. The function $f(x) = x^2 \sin(1/x)$ with $f(0) = 0$ has $f'(0) = 0$, since $|f(x)| \le x^2$. Take $x_n = 1/(2\pi n)$ and $x_n' = 1/(2\pi n + \pi/2)$. Then $f(x_n) = 0$ and $f(x_n') = x_n'^2$, and
$$ \frac{f(x_n) - f(x_n')}{x_n - x_n'} = -\frac{x_n'^2}{x_n - x_n'} = -\frac{2\pi n}{(2\pi n + \pi/2)(\pi/2)} \to -\frac{2}{\pi} . $$
The secant slopes near $0$ do not tend to $f'(0) = 0$, so $f$ is not strictly differentiable at $0$. A strict derivative matters for injectivity. The function $x + 2 x^2 \sin(1/x)$ has derivative $1$ at $0$, but it is not injective on any interval about $0$ (@exr:bder-strict-needed).

::: proposition prop:bder-c1-strict ($C^1$ maps are strictly differentiable)
Let $f \colon U \to Y$ be a $C^1$ map, and let $a \in U$. Then $f$ is strictly differentiable at $a$ with the strict derivative $Df(a)$. Moreover, for each $\varepsilon > 0$ there is $\delta > 0$ with
$$ \lVert f(x) - f(x') \rVert \le (\lVert Df(a) \rVert + \varepsilon) \lVert x - x' \rVert \qquad \text{for } x, x' \in B(a, \delta) . $$
:::

::: proof
Let $\varepsilon > 0$. By the continuity of $Df$ there is $\delta > 0$ with $B(a, \delta) \subseteq U$ and $\lVert Df(z) - Df(a) \rVert \le \varepsilon$ for $z \in B(a, \delta)$. The ball is convex, so for $x, x' \in B(a, \delta)$ the segment $[x', x]$ lies in it. The form @eq:bder-mean-value of the mean value inequality with $T = Df(a)$ gives
$$ \lVert f(x) - f(x') - Df(a)(x - x') \rVert \le \varepsilon \lVert x - x' \rVert . $$
This is @eq:bder-strict. The triangle inequality gives the Lipschitz bound.
:::

::: lean prop:bder-c1-strict
:::

The estimate in the proof is the form in which the inverse function theorem uses the hypothesis. Mathlib states its inverse function theorem for maps with a strict derivative, which is a weaker hypothesis than $C^1$.

::: check chk:bder-c1
1. Show that $f(x) = x |x|$ is $C^1$ on $\mathbb{R}$, and find its strict derivative at $0$.
2. Let $F(f) = \int_0^1 f^2$ on $C[0, 1]$. Show that $\lVert DF(f) - DF(g) \rVert = 2 \lVert f - g \rVert_1$.
3. Let $f$ be strictly differentiable at $a$ with $Df(a) = 0$. Show that for each $\varepsilon > 0$ the map $f$ is Lipschitz with constant $\varepsilon$ on a ball about $a$.
:::
