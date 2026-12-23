---
title: Kruzkov's entropy solutions
---

The condition @eq:pcs-down speaks of jumps along smooth curves. We need a condition that makes sense for every bounded measurable $u$. It comes from a small effect that the law leaves out.

## The source: a small viscosity

Real fluids have friction, and drivers look ahead and react to the change of the density. The simplest term of this kind is $\varepsilon u_{xx}$ with a small $\varepsilon > 0$:
$$ u_t + f(u)_x = \varepsilon u_{xx} . $$ {#eq:pcs-viscous-law}
This is a heat equation with an extra term, and jumps are smoothed at once. Suppose that $u^\varepsilon$ is a solution of class $C^2$ for $t > 0$, that $|u^\varepsilon| \le B$ for all $\varepsilon$, and that $u^\varepsilon \to u$ almost everywhere as $\varepsilon \to 0$.

Let $\eta \in C^2(\mathbb{R})$ be convex, and let $q$ be a function with $q' = \eta'f'$. We multiply @eq:pcs-viscous-law by $\eta'(u^\varepsilon)$. By the chain rule
$$ \eta(u^\varepsilon)_t + q(u^\varepsilon)_x = \varepsilon \eta(u^\varepsilon)_{xx} - \varepsilon \eta''(u^\varepsilon) (u^\varepsilon_x)^2 \le \varepsilon \eta(u^\varepsilon)_{xx} . $$ {#eq:pcs-entropy-viscous}
We do not know that $\varepsilon (u^\varepsilon_x)^2$ tends to $0$, and at a shock it does not. But we know its sign. Multiply by a test function $\psi \ge 0$ of class $C^2$ on $t > 0$ and integrate by parts:
$$ \iint \big( \eta(u^\varepsilon)\psi_t + q(u^\varepsilon)\psi_x \big) \, dx \, dt \ge -\varepsilon \iint \eta(u^\varepsilon)\psi_{xx} \, dx \, dt . $$
As $\varepsilon \to 0$ the right side tends to $0$. On the left side dominated convergence gives the integral for $u$, so it is $\ge 0$. A pair $(\eta, q)$ with $\eta$ convex and $q' = \eta'f'$ is called an entropy with its flux.

Kruzkov saw that the functions $\eta(u) = |u - k|$ with constants $k$ are enough. Here $\eta' = \operatorname{sgn}(u - k)$, with $\operatorname{sgn} 0 = 0$, and the flux is
$$ Q(u, k) = \operatorname{sgn}(u - k) \, \big( f(u) - f(k) \big) . $$ {#eq:pcs-kruzkov-flux}
We get this pair from smooth ones. Let $\eta_\delta(u) = \sqrt{(u - k)^2 + \delta^2}$ and $q_\delta(u) = \int_k^u \eta_\delta'(w)f'(w) \, dw$. As $\delta \to 0$, $\eta_\delta(u) \to |u - k|$ and $\eta_\delta'(w) \to \operatorname{sgn}(w - k)$. So $q_\delta(u) \to Q(u, k)$, by dominated convergence, because $|\eta_\delta'| \le 1$.

::: definition def:pcs-entropy-solution (Entropy solution)
Let $f \in C^1(\mathbb{R})$, and let $g$ be bounded and measurable on $\mathbb{R}$. A bounded measurable function $u$ on $\mathbb{R} \times (0, \infty)$ is an **entropy solution** of @eq:pcs-law if

1. for each $k \in \mathbb{R}$ and each test function $\psi \ge 0$ on $\mathbb{R} \times (0, \infty)$
$$ \iint \big( |u - k| \, \psi_t + Q(u, k) \, \psi_x \big) \, dx \, dt \ge 0 ; $$ {#eq:pcs-entropy}
2. for each $R > 0$, $\int_{-R}^R |u(x, t) - g(x)| \, dx \to 0$ as $t \to 0$ for almost all $t$.
:::

::: lean def:pcs-entropy-solution
:::

Part 2 says in which sense the data are taken. Part 1 contains the equation. If $|u| \le B$ and $k = B$, then $|u - k| = B - u$ and $Q(u, k) = f(B) - f(u)$. The constants give the integral $0$, and @eq:pcs-entropy becomes $\iint (u\psi_t + f(u)\psi_x) \le 0$. For $k = -B$ we get $\ge 0$. So equality holds for $\psi \ge 0$. Each test function is a difference of two such functions: if $0 \le \omega \in C^1$ has compact support and $\omega \ge |\psi|$, then $\psi = (\psi + \omega) - \omega$. By @lem:pcs-start every entropy solution is an integral solution.

Constants are entropy solutions, by integration by parts. Two short formulas will help. With $\max$ and $\min$ of two numbers,
$$ |u - k| = \max(u, k) - \min(u, k) , \qquad Q(u, k) = f(\max(u, k)) - f(\min(u, k)) . $$ {#eq:pcs-max-min}
In particular $Q$ is symmetric. If $|u|, |k| \le B$, then $|Q(u, k)| \le M|u - k|$ with the number $M$ of @eq:pcs-speed-bound, and $Q$ is Lipschitz with the constant $M$ in each variable.

## Which jumps are entropy solutions

::: proposition prop:pcs-entropy-jump (Jumps in an entropy solution) {lean="none: needs the divergence theorem on the two sides of a C1 curve in the plane, which Mathlib does not have"}
Let $f \in C^1(\mathbb{R})$, and let $u$ have a jump along the curve $x = \sigma(t)$ in $D$. Then @eq:pcs-entropy holds for all $k$ and all test functions $\psi \ge 0$ on $D$ if and only if two conditions hold at each point of the curve in $D$. The first one is the Rankine-Hugoniot condition. The second one is, for every $k$ between $u_-$ and $u_+$,
$$ f(k) \le f(u_-) + \sigma'(k - u_-) \ \text{ if } u_- > u_+ , \qquad f(k) \ge f(u_-) + \sigma'(k - u_-) \ \text{ if } u_- < u_+ . $$ {#eq:pcs-chord}
:::

In words: for a jump down the graph of $f$ lies below the chord between the two values, and for a jump up it lies above the chord. For a general flux $f$ this is the entropy condition, and a jump that satisfies it is a shock.

::: proof
In $D_-$ and $D_+$ the function $u$ is a $C^1$ solution, so $\eta_\delta(u)_t + q_\delta(u)_x = 0$ there. The proof of @thm:pcs-rankine-hugoniot used only that $u$ and $f(u)$ are of class $C^1$ off the curve with $u_t + f(u)_x = 0$. It works for $\eta_\delta(u)$ and $q_\delta(u)$ in their place. Then $\delta \to 0$ gives, by dominated convergence,
$$ \iint \big( |u - k| \, \psi_t + Q(u, k) \, \psi_x \big) \, dx \, dt = \int_I E_k(t) \, \psi(\sigma(t), t) \, dt , $$
$$ E_k = Q(u_-, k) - Q(u_+, k) - \sigma' \big( |u_- - k| - |u_+ - k| \big) . $$
Here $E_k$ is continuous in $t$. So the inequality holds for all $\psi \ge 0$ if and only if $E_k \ge 0$ at each point of the curve.

Let $\ell(k) = f(k) - \sigma'k$. If $k$ is at least as large as $u_-$ and $u_+$, then $E_k = \ell(u_+) - \ell(u_-)$. If $k$ is at most as large as both, then $E_k = \ell(u_-) - \ell(u_+)$. So these $k$ together give $\ell(u_-) = \ell(u_+)$, which is the Rankine-Hugoniot condition. Suppose that it holds. For $u_+ < k < u_-$ we get $E_k = \ell(u_-) + \ell(u_+) - 2\ell(k) = 2(\ell(u_-) - \ell(k))$, and $E_k \ge 0$ is the first part of @eq:pcs-chord. For $u_- < k < u_+$ all signs change, and we get the second part.
:::

For strictly convex $f$ the graph lies below each chord. So a jump down is allowed, and a jump up is not. This is @eq:pcs-down. For strictly concave $f$ it is the other way round, as we expect for traffic. For $f(u) = u^3$ and jumps between $-1$ and $1$, neither is allowed, since the graph crosses the chord (@exr:pcs-cubic).

::: example ex:pcs-entropy-loss (What is lost at a shock)
Let $u = 1$ for $x < \frac t2$ and $u = 0$ for $x > \frac t2$, with $f(u) = \frac12 u^2$. For $0 < k < 1$ we get $E_k = \frac12 (1 - k^2) - \frac12 k^2 - \frac12 (1 - 2k) = k(1 - k) > 0$. The amount of $|u - k|$ in an interval around the shock grows more slowly than the flux through the ends predicts, by $k(1 - k)$ per time. For the jump up all signs change, and the law would have to create this amount.
:::

::: check chk:pcs-entropy
1. Compute $Q(u, k)$ for $f(u) = \frac12 u^2$ and $k = 0$.
2. For $f(u) = bu$, which integral solutions are entropy solutions? Use @prop:pfo-integrated.
3. Show with @eq:pcs-chord that a jump from $0$ up to $1$ is allowed for $f(u) = u(1 - u)$. What is its speed?
:::
