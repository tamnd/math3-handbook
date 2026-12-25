---
title: Integral solutions
---

As in @sec:pfo-generalized, we multiply the equation by a function $\psi \in C^1(\mathbb{R} \times [0, \infty))$ with compact support, whose values at $t = 0$ need not be $0$. If $u$ is a solution of class $C^1$ on $\mathbb{R} \times [0, \infty)$, integration by parts moves all derivatives to $\psi$. The equation that remains has a meaning for bounded functions.

::: definition def:pcs-integral-solution (Integral solution)
Let $f \in C^1(\mathbb{R})$, and let $g$ be bounded and measurable on $\mathbb{R}$. A bounded measurable function $u$ on $\mathbb{R} \times (0, \infty)$ is an **integral solution** of @eq:pcs-law if
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt + \int_{-\infty}^\infty g(x)\psi(x, 0) \, dx = 0 $$ {#eq:pcs-integral}
for every $C^1$ function $\psi$ on $\mathbb{R} \times [0, \infty)$ with compact support.
:::

::: lean def:pcs-integral-solution
:::

Many books say *weak solution*. The definition ignores changes of $u$ on a set of measure $0$. An integral solution of class $C^1$ on an open set solves the equation there: for test functions $\psi$ on this set, @eq:pcs-integral gives $\iint (u_t + f(u)_x)\psi = 0$, so the continuous function $u_t + f(u)_x$ is $0$.

In practice we check the equation for $t > 0$ and the data separately. For a function $w(t)$ we write $w(t) \to c$ as $t \to 0$ *for almost all $t$* if there is a set $N \subset (0, \infty)$ of measure $0$ such that $w(t) \to c$ as $t \to 0$ with $t \notin N$.

::: lemma lem:pcs-start (The data) {lean="none: needs a cutoff in time with integrals of the data over bounded intervals, a computation not done here"}
Let $u$ be bounded and measurable, let $\iint (u\psi_t + f(u)\psi_x) \, dx \, dt = 0$ for all test functions $\psi$ on $\mathbb{R} \times (0, \infty)$, and let
$$ \int_{-R}^R |u(x, t) - g(x)| \, dx \to 0 \quad \text{as } t \to 0 \text{ for almost all } t , \text{ for each } R > 0 . $$ {#eq:pcs-data}
Then $u$ is an integral solution of @eq:pcs-law.
:::

::: proof
Let $\psi$ be as in the definition, and let $\chi_\delta \in C^1(\mathbb{R})$ be a nondecreasing function that is $0$ for $t \le \delta$ and $1$ for $t \ge 2\delta$. Then $\psi\chi_\delta$ is a test function, so
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \chi_\delta \, dx \, dt + \int_\delta^{2\delta} \chi_\delta'(t) \Big( \int u\psi \, dx \Big) dt = 0 . $$
As $\delta \to 0$, the first term tends to the integral without $\chi_\delta$, by dominated convergence. By @eq:pcs-data the inner integral of the second term tends to $\int g(x)\psi(x, 0) \, dx$ as $t \to 0$ for almost all $t$. Since $\chi_\delta' \ge 0$ and $\int \chi_\delta' = 1$, the second term is a mean of these values over $[\delta, 2\delta]$ and has the same limit.
:::

## The speed of a jump

Now let $u$ jump along a curve $x = \sigma(t)$, where $\sigma$ is of class $C^1$ on an open interval $I$. Let $D \subset \mathbb{R} \times I$ be an open set that contains a piece of the curve, and let $D_-$ and $D_+$ be the parts of $D$ with $x < \sigma(t)$ and $x > \sigma(t)$. We say that $u$ has a jump along the curve in $D$ if

- $u$ is bounded, and it is of class $C^1$ with $u_t + f(u)_x = 0$ in $D_-$ and in $D_+$;
- the limits $u_-(t)$ and $u_+(t)$ of $u(x, t)$ for $x \to \sigma(t)$ from the left and from the right exist at each point of the curve in $D$, and they are continuous in $t$.

The jump may be $0$: we allow $u_- = u_+$. For a quantity $q$ we write $[q] = q_+ - q_-$ for the value on the right minus the value on the left. For example $[f(u)] = f(u_+) - f(u_-)$. @fig:pcs-jump shows the situation.

::: figure fig:pcs-jump {fig=n9-pcs-jump width=0.6}
A curve $x = \sigma(t)$ in the $(x, t)$ plane, with the limits $u_-$ on the left and $u_+$ on the right. The vector $(1, -\sigma'(t))$ is normal to the curve. The disc is the support of a test function.
:::

::: theorem thm:pcs-rankine-hugoniot (The speed of a jump) {lean="none: needs the divergence theorem on the two sides of a C1 curve in the plane, which Mathlib does not have"}
Let $f \in C^1(\mathbb{R})$ and let $u$ have a jump along the curve $x = \sigma(t)$ in $D$. Then
$$ \iint \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt = \int_I \big( \sigma'(t) \, [u] - [f(u)] \big) \, \psi(\sigma(t), t) \, dt $$ {#eq:pcs-jump-integral}
for each test function $\psi$ on $D$. So the left side is $0$ for all these $\psi$ if and only if
$$ \sigma'(t) \, [u] = [f(u)] $$ {#eq:pcs-rankine-hugoniot}
at each point of the curve in $D$.
:::

::: proof
We integrate over $x < \sigma(t) - \varepsilon$ first, then let $\varepsilon \to 0$, and do the same on the right.

Let $\psi$ be a test function on $D$, and set $u\psi = 0$ outside $D$. On $D_-$ the equation gives $u\psi_t + f(u)\psi_x = (u\psi)_t + (f(u)\psi)_x$.

For $\varepsilon > 0$ and $t \in I$ let $m(t) = \int_{-\infty}^{\sigma(t) - \varepsilon} u\psi \, dx$. The function $u\psi$ is of class $C^1$ on $x < \sigma(t)$ and $0$ for large $|x|$. So $m$ is differentiable, and it is $0$ near the ends of $I$. The derivative is
$$ m'(t) = \int_{-\infty}^{\sigma(t) - \varepsilon} (u\psi)_t \, dx + \sigma'(t) \, (u\psi)(\sigma(t) - \varepsilon, t) . $$
The integral of $(f(u)\psi)_x$ over the same half line is $(f(u)\psi)(\sigma(t) - \varepsilon, t)$. We add both terms and integrate over $t$. Since $\int_I m' \, dt = 0$,
$$ \int_I \int_{-\infty}^{\sigma(t) - \varepsilon} \big( u\psi_t + f(u)\psi_x \big) \, dx \, dt = \int_I \big( f(u) - \sigma'(t)u \big) \, \psi \, \Big|_{x = \sigma(t) - \varepsilon} \, dt . $$
Now let $\varepsilon \to 0$. All integrands are bounded and vanish outside a fixed compact set. So dominated convergence gives the integral over $x < \sigma(t)$ on the left side, and $f(u_-) - \sigma'u_-$ times $\psi(\sigma(t), t)$ on the right side.

On the half line $x > \sigma(t)$ the boundary terms have the opposite signs, so this part gives $-(f(u_+) - \sigma'u_+)$. The sum is @eq:pcs-jump-integral. If the bracket in @eq:pcs-jump-integral is $0$, so is the left side. If the bracket is not $0$ at some point of the curve, it has a fixed sign near this point, because it is continuous. For a test function $\psi \ge 0$ with a small support around the point and with $\psi > 0$ there, the integral is not $0$.
:::

The equation @eq:pcs-rankine-hugoniot is the **Rankine-Hugoniot condition**. For $[u] \ne 0$ it says that the speed $s = \sigma'$ of a jump is
$$ s = \frac{f(u_+) - f(u_-)}{u_+ - u_-} , $$ {#eq:pcs-speed}
the slope of the chord of the graph of $f$ between $u_-$ and $u_+$. By the mean value theorem it is the speed $f'(w)$ of a value $w$ between $u_-$ and $u_+$.

::: example ex:pcs-speeds (Two fluxes)
1. For Burgers' equation $s = \frac{u_+^2 - u_-^2}{2(u_+ - u_-)} = \frac12 (u_- + u_+)$, the mean of the two values. The data $1$ for $x < 0$ and $0$ for $x > 0$ have the integral solution $u = 1$ for $x < \frac t2$ and $u = 0$ for $x > \frac t2$. The data are taken in the sense of @eq:pcs-data, since $\int |u(x, t) - g| \, dx = \frac t2$.
2. For the traffic flux $s = 1 - u_- - u_+$. With $u_- = \alpha$ and $u_+ = 1$ this is $-\alpha$, the speed of the end of the queue in @sec:pcs-opening.
:::

If $[u] = 0$, the condition holds for every curve. So a continuous function that solves the equation on both sides of a curve satisfies the integral equation, even if its derivatives jump.

Later, several curves will meet at a point $p$. A single point does no harm. Let $u$ be bounded, and let the integral equation hold for all test functions whose support avoids $p$. Let $\omega_r$ be a $C^1$ function that is $0$ on the disc of radius $r$ around $p$ and $1$ outside the disc of radius $2r$, with $0 \le \omega_r \le 1$ and $|\nabla \omega_r| \le \frac2r$. We use $\psi\omega_r$. The terms with $\nabla \omega_r$ are at most a constant times $\frac1r$ on a set of area $4\pi r^2$, so they tend to $0$ with $r$. The integral equation for $\psi$ follows. The same argument works for the inequalities of @sec:pcs-entropy.

::: pitfall pit:pcs-multiply (The same smooth equation, another law)
Multiply Burgers' equation by $u$. For smooth $u$ the result $(\frac12 u^2)_t + (\frac13 u^3)_x = 0$ is equivalent where $u \ne 0$. For jumps it is another law, with another speed (@exr:pcs-other-law). The quantity that is conserved decides which law is right.
:::

::: check chk:pcs-integral
1. Find the speed of a jump from $u_- = 2$ to $u_+ = -1$ for the fluxes $\frac12 u^2$ and $u^3$.
2. Let $f(u) = bu$. Which speeds are possible? Compare with @ex:pfo-jump.
3. Is $u = 0$ for $x < \frac t2$ and $u = 1$ for $x > \frac t2$ an integral solution of Burgers' equation?
:::
