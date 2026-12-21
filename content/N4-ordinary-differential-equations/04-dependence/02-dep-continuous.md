---
title: Continuous dependence
---

N3 proved that the solution of an initial value problem moves only a little when the initial value and the right side move a little (@thm:cmap-dependence). The proof needed a Lipschitz condition on a whole strip. The systems of Chapter 3 satisfy a Lipschitz condition only on compact sets, and their solutions may stop at a finite time. This section proves the estimate with the sharper bound of @cor:dep-gronwall-affine, and then proves that the flow of Chapter 3 is continuous on an open set.

## Two equations and two starts

Let $U \subseteq \mathbb{R} \times \mathbb{R}^n$ be open, and let $\mathbf{f}$ and $\mathbf{g}$ be continuous on $U$. We compare a solution of $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ with a solution of $\mathbf{y}' = \mathbf{g}(t, \mathbf{y})$. The second equation is a model of an error in the first: a constant of nature that is known to three digits, or a term that the model leaves out. A numerical method also solves a slightly different equation, as @sec:dep-one-step shows.

::: theorem thm:dep-continuous (Continuous dependence on the data)
Let $J$ be an interval with $t_0 \in J$, and let $\mathbf{x}, \mathbf{y} \colon J \to \mathbb{R}^n$ solve $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ and $\mathbf{y}' = \mathbf{g}(t, \mathbf{y})$. Let $D \subseteq U$ contain the graphs of $\mathbf{x}$ and $\mathbf{y}$, and let $L > 0$ and $\varepsilon \ge 0$ be numbers with
$$ \lVert \mathbf{f}(t, \mathbf{u}) - \mathbf{f}(t, \mathbf{v}) \rVert \le L \lVert \mathbf{u} - \mathbf{v} \rVert \quad \text{and} \quad \lVert \mathbf{f}(t, \mathbf{v}) - \mathbf{g}(t, \mathbf{v}) \rVert \le \varepsilon $$
for all $(t, \mathbf{u}), (t, \mathbf{v}) \in D$. Then for all $t \in J$
$$ \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert \, e^{L|t - t_0|} + \frac{\varepsilon}{L} \big( e^{L|t - t_0|} - 1 \big) . $$ {#eq:dep-continuous}
:::

::: proof
Let $t \ge t_0$ first, and let $u(s) = \lVert \mathbf{x}(s) - \mathbf{y}(s) \rVert$. The integral equation @eq:exu-integral for both solutions gives
$$ \mathbf{x}(s) - \mathbf{y}(s) = \mathbf{x}(t_0) - \mathbf{y}(t_0) + \int_{t_0}^{s} \big( \mathbf{f}(r, \mathbf{x}(r)) - \mathbf{f}(r, \mathbf{y}(r)) \big) \, dr + \int_{t_0}^{s} \big( \mathbf{f}(r, \mathbf{y}(r)) - \mathbf{g}(r, \mathbf{y}(r)) \big) \, dr . $$
The points $(r, \mathbf{x}(r))$ and $(r, \mathbf{y}(r))$ lie in $D$. So the first integrand has the norm at most $L u(r)$ and the second at most $\varepsilon$, and
$$ u(s) \le u(t_0) + \int_{t_0}^{s} \big( L u(r) + \varepsilon \big) \, dr \qquad (t_0 \le s \le t) . $$
@cor:dep-gronwall-affine on $[t_0, t]$ gives @eq:dep-continuous at $s = t$.

For $t < t_0$ reverse the time. The maps $\tilde{\mathbf{x}}(s) = \mathbf{x}(-s)$ and $\tilde{\mathbf{y}}(s) = \mathbf{y}(-s)$ solve $\tilde{\mathbf{x}}' = -\mathbf{f}(-s, \tilde{\mathbf{x}})$ and $\tilde{\mathbf{y}}' = -\mathbf{g}(-s, \tilde{\mathbf{y}})$ on $-J$. The new right sides satisfy the same two inequalities with the same $L$ and $\varepsilon$ on the reflected set. The first part, at the time $-t > -t_0$, gives the bound with $e^{L(t_0 - t)}$.
:::

::: lean thm:dep-continuous
:::

Two special cases are worth a name. With $\mathbf{g} = \mathbf{f}$ we may take $\varepsilon = 0$, and two solutions of one equation satisfy
$$ \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert \, e^{L|t - t_0|} . $$ {#eq:dep-two-starts}
With $\mathbf{x}(t_0) = \mathbf{y}(t_0)$ only the second term remains: an error $\varepsilon$ in the field gives an error of at most $\varepsilon (e^{L|t - t_0|} - 1)/L$ in the solution. For small $L|t - t_0|$ this is about $\varepsilon |t - t_0|$, the error of a constant drift. N3 had the bound $\big( \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert + \varepsilon (t - t_0) \big) e^{L(t - t_0)}$. Since $e^{Lx} - 1 = \int_0^x L e^{Ls} \, ds \le L x e^{Lx}$, the bound @eq:dep-continuous is never larger.

The constant $L$ needs to hold only on the set $D$ where the two solutions run, and $D$ does not need to be convex. A smaller set gives a smaller $L$ and a better bound. But the theorem asks for the graphs of both solutions in advance, and we often know only one of them. The lemma of the next part removes this gap.

@fig:dep-tube shows the theorem at work for the equation $y' = \sin y + \cos t$, with $L = 1$. Five solutions start in an interval of length $0.2$, and @eq:dep-two-starts keeps them in a tube about the middle one whose width grows like $0.2 e^t$. The true spread first grows a little and then shrinks. The bound only allows for growth at the largest rate.

::: figure fig:dep-tube {fig=n4-dep-tube width=0.55}
Five solutions of $y' = \sin y + \cos t$ with $y(0) = 0.4, 0.45, \dots, 0.6$ on $[0, 2]$, and the tube $|y - y_{\text{mid}}(t)| \le 0.1 e^t$ from @eq:dep-two-starts with $L = 1$. The spread of the five values grows from $0.2$ to about $0.27$ near $t = 0.6$ and then falls to about $0.10$ at $t = 2$, while the width of the tube grows to $0.2 e^2 \approx 1.48$.
:::

The tube is far too wide here. The bound uses the largest rate of growth at every point, but the solutions spend most of the time where $\partial f / \partial y = \cos y < 0$, and there they come together. The variational equation of @sec:dep-variational measures the true rate.

## Solutions that start near stay near

A solution through $\boldsymbol{\xi}$ exists on some compact interval $[t_0, t_1]$. The question is whether the solutions through nearby points exist on the same interval. They need not exist on a longer interval. For $x' = x^2$ the solution with $x(0) = 1$ exists on $[0, 1)$, and for each $\eta > 1$ the solution with $x(0) = \eta$ stops at $1/\eta < 1$ (@ex:exu-flow-quadratic). But on each compact interval inside the maximal interval, all solutions with a nearby start exist.

::: lemma lem:dep-near (Nearby solutions exist as long)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on $U$, and let $\mathbf{x}$ solve $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ on $[t_0, t_1]$ with $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Then there are numbers $\delta > 0$ and $L$ with the following property. For each $\boldsymbol{\eta}$ with $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$, the maximal solution $\mathbf{y}$ with $\mathbf{y}(t_0) = \boldsymbol{\eta}$ exists on $[t_0, t_1]$, and
$$ \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L(t - t_0)} \qquad (t_0 \le t \le t_1) . $$
The same holds on an interval $[t_1, t_0]$ to the left of $t_0$, with $e^{L(t_0 - t)}$.
:::

::: proof
For $r > 0$ let $K_r$ be the set of the points $(t, \mathbf{z})$ with $t_0 \le t \le t_1$ and $\lVert \mathbf{z} - \mathbf{x}(t) \rVert \le r$. It is closed and bounded, so it is compact. For $r = 0$ it is the graph of $\mathbf{x}$, a compact subset of $U$. We claim that $K_r \subseteq U$ for some $r > 0$. If not, there are points $(s_k, \mathbf{z}_k) \notin U$ with $s_k \in [t_0, t_1]$ and $\lVert \mathbf{z}_k - \mathbf{x}(s_k) \rVert \le 1/k$. A subsequence of $(s_k)$ converges to a point $s^* \in [t_0, t_1]$, and along it $\mathbf{z}_k \to \mathbf{x}(s^*)$ by the continuity of $\mathbf{x}$. The complement of $U$ is closed, so $(s^*, \mathbf{x}(s^*)) \notin U$. This is false, since the graph of $\mathbf{x}$ lies in $U$.

Fix such an $r$. By @lem:exu-compact-lipschitz there is an $L > 0$ with $\lVert \mathbf{f}(t, \mathbf{u}) - \mathbf{f}(t, \mathbf{v}) \rVert \le L \lVert \mathbf{u} - \mathbf{v} \rVert$ on $K_r$. Let $\delta = r e^{-L(t_1 - t_0)}$, let $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$, and let $\mathbf{y}$ be the maximal solution with $\mathbf{y}(t_0) = \boldsymbol{\eta}$, with the right end $\omega_+$ of its interval. Let $\tau$ be the supremum of the times $s < \min(t_1, \omega_+)$ such that $\lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert < r$ for all $t \in [t_0, s]$. On $[t_0, \tau)$ the graphs of $\mathbf{x}$ and $\mathbf{y}$ lie in $K_r$, and @eq:dep-two-starts with $D = K_r$ gives
$$ \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L(t - t_0)} < \delta e^{L(t_1 - t_0)} = r . $$ {#eq:dep-near-bound}
If $\omega_+ \le t_1$, then $\tau = \omega_+$, since otherwise the strict bound at $\tau$ and the continuity of $\mathbf{y} - \mathbf{x}$ would give a larger $s$. Then the graph of $\mathbf{y}$ on $[t_0, \omega_+)$ stays in the compact set $K_r$, which @thm:exu-blowup forbids. So $\omega_+ > t_1$. The same argument gives $\tau = t_1$, and @eq:dep-near-bound holds on $[t_0, t_1)$, and at $t_1$ by continuity.

For an interval to the left of $t_0$, apply this to the reversed equation $\mathbf{x}' = -\mathbf{f}(-t, \mathbf{x})$.
:::

## The flow is continuous

Now let $\mathbf{f} \colon W \to \mathbb{R}^n$ be locally Lipschitz on an open set $W \subseteq \mathbb{R}^n$, with the flow $\varphi$ on the set $\Omega$ of @def:exu-flow. Chapter 3 left two questions open: is $\Omega$ open, and is $\varphi$ continuous on it? The lemma answers both.

::: proposition prop:dep-flow-continuous (The flow is continuous)
The set $\Omega$ is open in $\mathbb{R} \times W$, and the flow $(t, \boldsymbol{\xi}) \mapsto \varphi_t(\boldsymbol{\xi})$ is continuous on $\Omega$.
:::

::: proof
Let $(t, \boldsymbol{\xi}) \in \Omega$. The maximal interval $J(\boldsymbol{\xi})$ is open and contains $0$ and $t$, so it contains an interval $[t_-, t_+]$ with $t_- < \min(0, t)$ and $t_+ > \max(0, t)$. @lem:dep-near on $[0, t_+]$ and on $[t_-, 0]$ gives numbers $\delta > 0$ and $L$ such that for $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$ the interval $J(\boldsymbol{\eta})$ contains $[t_-, t_+]$, and
$$ \lVert \varphi_s(\boldsymbol{\eta}) - \varphi_s(\boldsymbol{\xi}) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L|s|} \qquad (t_- \le s \le t_+) . $$
So the open set $(t_-, t_+) \times B(\boldsymbol{\xi}, \delta)$ contains $(t, \boldsymbol{\xi})$ and lies in $\Omega$. This proves that $\Omega$ is open. For $(s, \boldsymbol{\eta})$ in this set,
$$ \lVert \varphi_s(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L \max(|t_-|, t_+)} + \lVert \varphi_s(\boldsymbol{\xi}) - \varphi_t(\boldsymbol{\xi}) \rVert . $$
The first term is small when $\boldsymbol{\eta}$ is close to $\boldsymbol{\xi}$. The second is small when $s$ is close to $t$, since the solution $s \mapsto \varphi_s(\boldsymbol{\xi})$ is continuous.
:::

In particular each time-$t$ map $\varphi_t$ is defined on an open set $W_t = \{ \boldsymbol{\xi} : t \in J(\boldsymbol{\xi}) \}$ and is continuous there. By @thm:exu-flow it maps $W_t$ one to one onto $W_{-t}$, with the inverse $\varphi_{-t}$, which is continuous as well. So each time-$t$ map is a homeomorphism between open sets. For $x' = x^2$, $W_t = (-\infty, 1/t)$ for $t > 0$, which is open, as the proposition says.

The continuity holds on each compact interval of time, but the constants depend on the interval. For $x' = x$ the flow is $\varphi_t(\xi) = \xi e^t$, and two starts at the distance $d$ are at the distance $d e^t$ at the time $t$. The number $\delta = \varepsilon e^{-T}$ keeps the distance below $\varepsilon$ up to the time $T$, but no $\delta$ works for all $T$. Continuity is a statement about a fixed time, and @sec:dep-sensitive returns to the long times.

## Parameters

Many equations contain numbers that are known only roughly: a rate of growth, a mass, a coefficient of friction. Let $P \subseteq \mathbb{R}^m$ be open, and consider
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \boldsymbol{\mu}) , \qquad \mathbf{x}(t_0) = \boldsymbol{\xi} , $$ {#eq:dep-parameter-system}
where $\mathbf{f}$ is continuous on an open set $V \subseteq \mathbb{R} \times \mathbb{R}^n \times P$ and locally Lipschitz in $(\mathbf{x}, \boldsymbol{\mu})$. Let $\mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ be the maximal solution. The trick is to treat the parameter as a further unknown that does not change.

::: proposition prop:dep-parameters (Dependence on parameters)
Let $\mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ exist on $[t_0, t_1]$. Then there is a $\delta > 0$ such that for $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert + \lVert \boldsymbol{\nu} - \boldsymbol{\mu} \rVert < \delta$ the solution $\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu})$ exists on $[t_0, t_1]$, and $\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}) \to \mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ uniformly in $t \in [t_0, t_1]$ as $(\boldsymbol{\eta}, \boldsymbol{\nu}) \to (\boldsymbol{\xi}, \boldsymbol{\mu})$.
:::

::: proof
The system
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \mathbf{m}) , \qquad \mathbf{m}' = \mathbf{0} $$
for the unknown $(\mathbf{x}, \mathbf{m})$ in $\mathbb{R}^{n + m}$ has a continuous right side that is locally Lipschitz in $(\mathbf{x}, \mathbf{m})$. Its solution with the initial value $(\boldsymbol{\eta}, \boldsymbol{\nu})$ is $(\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}), \boldsymbol{\nu})$, since $\mathbf{m}$ stays equal to $\boldsymbol{\nu}$. Use the norm $\lVert \mathbf{x} \rVert + \lVert \mathbf{m} \rVert$ on $\mathbb{R}^{n + m}$, and apply @lem:dep-near to this system. It gives the existence on $[t_0, t_1]$ and the bound $\lVert \mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}) - \mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu}) \rVert \le \big( \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert + \lVert \boldsymbol{\nu} - \boldsymbol{\mu} \rVert \big) e^{L(t_1 - t_0)}$.
:::

The same trick removes the time from the right side. For the unknown $(\tau, \mathbf{x})$ the autonomous system $\tau' = 1$, $\mathbf{x}' = \mathbf{f}(\tau, \mathbf{x})$ has the solution $(t_0 + t, \mathbf{x}(t_0 + t))$ for the start $(t_0, \boldsymbol{\xi})$. Its flow contains the solutions for all initial times at once. For the flow of this system to be continuous we need a field that is locally Lipschitz in $(\tau, \mathbf{x})$, which holds when $\mathbf{f}$ is of class $C^1$. Then @prop:dep-flow-continuous says that the solution depends continuously on $(t, t_0, \boldsymbol{\xi})$ together. The cost of the trick is one more dimension, and the gain is that each theorem about autonomous systems applies to all systems.

::: example ex:dep-parameter-growth (A rate of growth)
For $x' = \mu x$, $x(0) = \xi$, the solution is $x(t; \xi, \mu) = \xi e^{\mu t}$. It is continuous in $(t, \xi, \mu)$, as the proposition says. With $\xi = 1$, an error of $0.01$ in $\mu = 1$ changes $x(t)$ by about $0.01\, t e^t$: by about $0.03$ at $t = 1$ and by about $7.4$ at $t = 5$. On a long interval a small error in a parameter gives a large error in the solution, and the factor $t$ in front of $e^t$ is a first sign of the secular terms of @sec:dep-differentiable.
:::

::: check chk:dep-continuous
1. Two solutions of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ with a Lipschitz constant $L = 2$ start at the distance $10^{-6}$. Bound their distance at $t = 3$.
2. The field $\mathbf{g}$ differs from $\mathbf{f}$ by at most $10^{-3}$, and $L = 1$. Two solutions start at the same point. Bound their distance at $t = 2$.
3. Why does @lem:dep-near need a compact interval $[t_0, t_1]$ inside the maximal interval?
:::
