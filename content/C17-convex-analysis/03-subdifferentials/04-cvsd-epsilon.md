---
title: Approximate subgradients
---

In @sec:cvsd-opening the function had no subgradient at $x$, but the vectors $y^{(N)}$ missed the subgradient inequality only by $\varepsilon_N$. If we allow such an error, a function of $\Gamma_0(X)$ has approximate subgradients at each point of its domain, and the sum rule holds with no hypothesis of continuity.

## The $\varepsilon$-subdifferential

::: definition def:cvsd-epsilon-subdifferential ($\varepsilon$-subdifferential) {lean="none: Mathlib has no subdifferential of an extended real valued function on a locally convex space"}
Let $X$ be a locally convex space, let $f \colon X \to (-\infty, +\infty]$, let $x \in \operatorname{dom} f$, and let $\varepsilon \ge 0$. The **$\varepsilon$-subdifferential** of $f$ at $x$ is
$$ \partial_\varepsilon f(x) = \{ y \in X^* : f(u) \ge f(x) + \langle u - x, y \rangle - \varepsilon \text{ for all } u \in X \} . $$
Its elements are the $\varepsilon$-subgradients of $f$ at $x$.
:::

As for $\partial f(x)$, the set $\partial_\varepsilon f(x)$ is convex and weak-star closed. It grows with $\varepsilon$, $\partial_0 f(x) = \partial f(x)$, and $\bigcap_{\varepsilon > 0} \partial_\varepsilon f(x) = \partial f(x)$. The proof of part 1 of @prop:cvsd-inverse uses no norm. It gives, for a proper $f$ on a locally convex space,
$$ y \in \partial_\varepsilon f(x) \iff f(x) + f^*(y) - \langle x, y \rangle \le \varepsilon . $$ {#eq:cvsd-eps-gap}
So the $\varepsilon$-subgradients are the $y$ with a Fenchel-Young gap of at most $\varepsilon$. In @sec:cvsd-opening, @eq:cvsd-opening-gap gives $y^{(N)} \in \partial_{\varepsilon_N} f(x)$.

If $f \in \Gamma_0(X)$ and $\varepsilon > 0$, then $\partial_\varepsilon f(x) \ne \emptyset$. Indeed $f(x) = f^{**}(x) = \sup_y (\langle x, y \rangle - f^*(y))$ by @thm:lcvf-fenchel-moreau, so some $y$ has $\langle x, y \rangle - f^*(y) > f(x) - \varepsilon$.

## Two computations

For $f(t) = \lvert t \rvert$ on $\mathbb{R}$ the conjugate is $f^* = \iota_{[-1, 1]}$. At $x = 1$ the gap of $y \in [-1, 1]$ is $1 - y$, so
$$ \partial_\varepsilon \lvert \cdot \rvert (1) = [\max(1 - \varepsilon, -1), 1] . $$
For $f(t) = t^2 / 2$ the conjugate is $f^*(y) = y^2 / 2$, and the gap is $(x - y)^2 / 2$. So
$$ \partial_\varepsilon f(x) = [x - \sqrt{2 \varepsilon}, x + \sqrt{2 \varepsilon}] . $$
@fig:cvsd-epsilon shows the two extreme lines. Each passes through $(x, f(x) - \varepsilon)$ and touches the parabola.

::: figure fig:cvsd-epsilon {fig=c17-cvsd-epsilon width=0.95}
(a) The parabola $f(t) = t^2/2$ with $x = 1$ and $\varepsilon = \frac12$. The lines through $(1, 0)$ with the slopes $0$ and $2$ touch the parabola at $t = 0$ and $t = 2$, and $\partial_\varepsilon f(1) = [0, 2]$. (b) The set $\partial_\varepsilon \iota_A(0)$ for the set $A$ of @ex:cvsd-sum-fails and $\varepsilon = \frac12$: the region on and below the parabola $b = -a^2/(4\varepsilon)$, and the ray $\partial_\varepsilon \iota_B(0)$ up the vertical axis (arrow).
:::

## The support function

The next theorem gives $\partial_\varepsilon f(x)$ by its support function on the pair $(X^*, X)$. This function determines the set, because the set is weak-star closed and convex.

::: theorem thm:cvsd-epsilon-support (Support function of $\partial_\varepsilon f$) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $X$ be a locally convex space, let $f \in \Gamma_0(X)$, let $x \in \operatorname{dom} f$, and let $\varepsilon > 0$. Then for each $d \in X$
$$ \sigma_{\partial_\varepsilon f(x)}(d) = \sup_{y \in \partial_\varepsilon f(x)} \langle d, y \rangle = \inf_{t > 0} \frac{f(x + t d) - f(x) + \varepsilon}{t} . $$ {#eq:cvsd-eps-support}
The set $\partial_\varepsilon f(x)$ is the set of the $y \in X^*$ with $\langle d, y \rangle \le \sigma_{\partial_\varepsilon f(x)}(d)$ for all $d \in X$.
:::

::: proof
Let $F(u) = f(x + u) - f(x) + \varepsilon$. Then $F \in \Gamma_0(X)$, $F(0) = \varepsilon$, and $F^*(y) = f^*(y) - \langle x, y \rangle + f(x) - \varepsilon$. By @eq:cvsd-eps-gap, $y \in \partial_\varepsilon f(x)$ if and only if $F^*(y) \le 0$. Also $F^*(y) \ge \langle 0, y \rangle - F(0) = -\varepsilon$ for all $y$, and $\inf F^* = -F^{**}(0) = -\varepsilon < 0$ by @thm:lcvf-fenchel-moreau. So some $y_0$ has $F^*(y_0) < 0$. Let $s$ be the left side of @eq:cvsd-eps-support, and $r$ the right side.

"$s \le r$". For $F^*(y) \le 0$ and $t > 0$ we have $F(t d) \ge \langle t d, y \rangle - F^*(y) \ge t \langle d, y \rangle$, so $\langle d, y \rangle \le F(t d) / t$.

"$r \le s$". We may let $s < \infty$, and $s > -\infty$ since the set is not empty. In $\mathbb{R}^2$ let
$$ M = \{ (a, b) : a \ge F^*(y) , \ b \le \langle d, y \rangle \text{ for some } y \in \operatorname{dom} F^* \} , \qquad N = (-\infty, 0) \times (s, \infty) . $$
Both are convex, $N$ is open, and they are disjoint by the definition of $s$. Part 1 of @thm:csep-separation gives $(\mu, \nu) \ne (0, 0)$ with $\mu a - \nu b \ge \mu a' - \nu b'$ for $(a, b) \in M$ and $(a', b') \in N$. As $M$ is unbounded above in $a$ and below in $b$, we get $\mu, \nu \ge 0$, and the supremum over $N$ is $-\nu s$. So $\mu F^*(y) - \nu \langle d, y \rangle \ge -\nu s$ for all $y$. If $\nu = 0$, then $\mu > 0$ and $F^* \ge 0$, which $y_0$ contradicts. So we can take $\nu = 1$, and with $\kappa = \mu \ge 0$,
$$ \langle d, y \rangle - \kappa F^*(y) \le s \qquad \text{for all } y \in \operatorname{dom} F^* . $$
Let $\kappa' > \kappa$. By @thm:lcvf-fenchel-moreau, with the supremum over $\operatorname{dom} F^*$, and by $F^* \ge -\varepsilon$,
$$ \kappa' F(d / \kappa') = \sup_y \bigl( \langle d, y \rangle - \kappa F^*(y) - (\kappa' - \kappa) F^*(y) \bigr) \le s + (\kappa' - \kappa) \varepsilon . $$
With $t = 1/\kappa'$ the left side is $F(t d)/t \ge r$. Let $\kappa' \downarrow \kappa$ to get $r \le s$.

The last claim is part 3 of @prop:csep-support-function for the pair $(X^*, X)$, since $\partial_\varepsilon f(x)$ is convex and weak-star closed.
:::

Check the theorem on $\lvert t \rvert$ at $x = 1$ with $d = -1$ and $\varepsilon \le 2$. For $t \le 1$ the quotient is $(\varepsilon - t)/t$, and for $t \ge 1$ it is $1 - (2 - \varepsilon)/t$. Both are smallest at $t = 1$, with the value $\varepsilon - 1$. This is $-\min \partial_\varepsilon \lvert \cdot \rvert (1) = -(1 - \varepsilon)$, as it should be.

## The sum rule with approximate subgradients

::: theorem thm:cvsd-hiriart-urruty-phelps (Hiriart-Urruty and Phelps) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $X$ be a locally convex space, let $f, g \in \Gamma_0(X)$, and let $x \in \operatorname{dom} f \cap \operatorname{dom} g$. Then
$$ \partial (f + g)(x) = \bigcap_{\varepsilon > 0} \overline{\partial_\varepsilon f(x) + \partial_\varepsilon g(x)}^{\, w^*} , $$
where the bar is the weak-star closure.
:::

::: proof
"$\supseteq$". Adding the two inequalities gives $\partial_\varepsilon f(x) + \partial_\varepsilon g(x) \subseteq \partial_{2 \varepsilon}(f + g)(x)$. The right side is weak-star closed, so it contains the closure. The intersection over $\varepsilon$ of $\partial_{2 \varepsilon}(f + g)(x)$ is $\partial (f + g)(x)$.

"$\subseteq$". Let $y \in \partial (f + g)(x)$, let $\varepsilon > 0$, and let $W$ be a weak-star neighbourhood of $y$. Put $\eta = \varepsilon / 2$ and $W' = W \cap \{ v : \lvert \langle x, v - y \rangle \rvert < \eta \}$. By @cor:lcvf-sum-conjugate, $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$ with the closure in $\sigma(X^*, X)$, so @eq:lcvf-closure gives $\inf_{W'} (f^* \mathbin{\square} g^*) \le (f + g)^*(y)$. By @eq:cvsd-eps-gap with $\varepsilon = 0$, $(f + g)^*(y) = \langle x, y \rangle - f(x) - g(x)$ is finite. So there are $y_1, y_2$ with $v = y_1 + y_2 \in W'$ and $f^*(y_1) + g^*(y_2) < (f + g)^*(y) + \eta$. The sum of the two Fenchel-Young gaps is
$$ f(x) + f^*(y_1) - \langle x, y_1 \rangle + g(x) + g^*(y_2) - \langle x, y_2 \rangle < \langle x, y - v \rangle + \eta < 2 \eta = \varepsilon . $$
Each gap is at least $0$, so each is less than $\varepsilon$. By @eq:cvsd-eps-gap, $y_1 \in \partial_\varepsilon f(x)$ and $y_2 \in \partial_\varepsilon g(x)$, and $y_1 + y_2 \in W$.
:::

The theorem needs no point of continuity. The price is the closure and the limit $\varepsilon \to 0$, and the sets $\partial_\varepsilon f(x)$ instead of $\partial f(x)$.

## The two sets again

Return to @ex:cvsd-sum-fails. A pair $(a, -c)$ lies in $\partial_\varepsilon \iota_A(0)$ when $a s - c t \le \varepsilon$ for all $t \ge s^2$. This needs $c \ge 0$, and then the worst $t$ is $s^2$, so the condition is $\sup_s (a s - c s^2) \le \varepsilon$. For $c > 0$ the supremum is $a^2 / (4 c)$, and for $c = 0$ it is finite only when $a = 0$. So
$$ \partial_\varepsilon \iota_A(0) = \{ (a, -c) : c \ge 0 , \ a^2 \le 4 c \varepsilon \} , \qquad \partial_\varepsilon \iota_B(0) = \{ 0 \} \times [0, \infty) . $$
Given $(a, b) \in \mathbb{R}^2$, take $c \ge \max(a^2 / (4 \varepsilon), -b)$. Then $(a, b) = (a, -c) + (0, b + c)$ lies in the sum. So $\partial_\varepsilon \iota_A(0) + \partial_\varepsilon \iota_B(0) = \mathbb{R}^2$ for each $\varepsilon > 0$, and @thm:cvsd-hiriart-urruty-phelps gives the correct answer $\mathbb{R}^2$. To reach $(1, 0)$ the vector $(1, -c)$ needs $c \ge 1/(4 \varepsilon)$, so the two pieces grow without bound as $\varepsilon \to 0$.

::: check chk:cvsd-epsilon
1. Find $\partial_\varepsilon f(0)$ for the linear function $f(t) = 3 t$ on $\mathbb{R}$.
2. Find $\partial_\varepsilon f(1)$ for $f(t) = t^2$, and check @eq:cvsd-eps-support at $d = 1$.
3. Show that $\partial_\varepsilon (\lambda f)(x) = \lambda \, \partial_{\varepsilon / \lambda} f(x)$ for $\lambda > 0$.
:::
