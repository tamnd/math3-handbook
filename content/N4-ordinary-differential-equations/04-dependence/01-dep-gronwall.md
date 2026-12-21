---
title: Grönwall's inequality
---

N1 proved that a continuous function $u \ge 0$ with $u(t) \le C + L \int_{a}^t u$ is at most $C e^{L(t - a)}$ (@thm:gronwall). The constant $C$ and the constant $L$ are too rigid for this chapter. The difference of two solutions of perturbed equations satisfies an inequality with an extra term that grows with $t$, and the derivative of a solution satisfies one with a coefficient that changes along the solution. This section proves the general form.

## The integral form

The hypothesis says that $u$ is bounded by a given function plus an integral of $u$ itself. The conclusion removes $u$ from the right side.

::: theorem thm:dep-gronwall (Grönwall's inequality)
Let $u$, $\alpha$ and $\beta$ be continuous on $[a, b]$, with $\beta \ge 0$, and let
$$ u(t) \le \alpha(t) + \int_a^t \beta(s) u(s) \, ds \qquad \text{for all } t \in [a, b] . $$ {#eq:dep-gronwall-hyp}
Then
$$ u(t) \le \alpha(t) + \int_a^t \alpha(s) \beta(s) \exp\Big( \int_s^t \beta(r) \, dr \Big) \, ds \qquad \text{for all } t \in [a, b] . $$ {#eq:dep-gronwall-general}
If moreover $\alpha$ is increasing, then $u(t) \le \alpha(t) \exp\big( \int_a^t \beta(r) \, dr \big)$.
:::

::: proof
Let $v(t) = \int_a^t \beta(s) u(s) \, ds$ and $B(t) = \int_a^t \beta(r) \, dr$. By the fundamental theorem of calculus $v' = \beta u$, and by @eq:dep-gronwall-hyp and $\beta \ge 0$,
$$ v'(t) = \beta(t) u(t) \le \beta(t) \alpha(t) + \beta(t) v(t) . $$
So the derivative of $e^{-B(t)} v(t)$ is $e^{-B(t)} \big( v'(t) - \beta(t) v(t) \big) \le e^{-B(t)} \alpha(t) \beta(t)$. Integrate from $a$ to $t$ and use $v(a) = 0$:
$$ e^{-B(t)} v(t) \le \int_a^t e^{-B(s)} \alpha(s) \beta(s) \, ds . $$
Multiply by $e^{B(t)}$. Since $B(t) - B(s) = \int_s^t \beta$, this is $v(t) \le \int_a^t \alpha(s) \beta(s) e^{\int_s^t \beta} \, ds$, and @eq:dep-gronwall-general follows from $u \le \alpha + v$.

If $\alpha$ is increasing, then $\alpha(s) \le \alpha(t)$ for $s \le t$, so the integral in @eq:dep-gronwall-general is at most
$$ \alpha(t) \int_a^t \beta(s) e^{B(t) - B(s)} \, ds = \alpha(t) \Big[ -e^{B(t) - B(s)} \Big]_{s = a}^{s = t} = \alpha(t) \big( e^{B(t)} - 1 \big) . $$
Then $u(t) \le \alpha(t) + \alpha(t)(e^{B(t)} - 1) = \alpha(t) e^{B(t)}$.
:::

We call @thm:dep-gronwall and its special cases **Grönwall's inequality**. The theorem does not need $u \ge 0$, and $\alpha$ may be negative. With $\alpha = C$ and $\beta = L$ constant, it gives back the form of N1: $u(t) \le C e^{L(t - a)}$. The bound is attained: $u(t) = C e^{L(t - a)}$ satisfies the hypothesis with equality.

@fig:dep-gronwall shows a function that satisfies the hypothesis with $C = L = 1$, together with the right side of the hypothesis and the bound. The right side $U(t) = 1 + \int_0^t u$ lies between $u$ and $e^t$. This is the order of the proof: first $u \le U$, then $U \le e^t$ by a differential inequality for $U$.

::: figure fig:dep-gronwall {fig=n4-dep-gronwall width=0.55}
The function $u(t) = \exp\big( t/2 + \tfrac18 \sin 4t \big)$ on $[0, 2]$, which satisfies $u' = \tfrac12(1 + \cos 4t) u \le u$ and so $u(t) \le 1 + \int_0^t u$. The dashed curve is the right side $U(t) = 1 + \int_0^t u$, and the top curve is the bound $e^t$ of Grönwall's inequality. At $t = 2$ the three values are about $3.1$, $4.5$ and $7.4$.
:::

## The form with a constant rate and a constant error

The difference of two solutions of two different equations satisfies a hypothesis with a term that grows linearly in $t$. The next form handles it. It is the form that Mathlib uses, under the name `gronwallBound`.

::: corollary cor:dep-gronwall-affine (A rate and an error)
Let $u$ be continuous on $[a, b]$, let $C \ge 0$, $L > 0$ and $\varepsilon \ge 0$, and let
$$ u(t) \le C + \int_a^t \big( L u(s) + \varepsilon \big) \, ds \qquad \text{for all } t \in [a, b] . $$
Then
$$ u(t) \le C e^{L(t - a)} + \frac{\varepsilon}{L} \big( e^{L(t - a)} - 1 \big) \qquad \text{for all } t \in [a, b] . $$ {#eq:dep-gronwall-affine}
:::

::: proof
Let $w = u + \varepsilon / L$. Then
$$ w(t) \le C + \frac{\varepsilon}{L} + L \int_a^t u(s) \, ds + \varepsilon (t - a) = C + \frac{\varepsilon}{L} + L \int_a^t w(s) \, ds . $$
@thm:dep-gronwall with the constant $\alpha = C + \varepsilon/L$ and $\beta = L$ gives $w(t) \le (C + \varepsilon/L) e^{L(t - a)}$. Subtract $\varepsilon / L$.
:::

::: lean cor:dep-gronwall-affine
:::

For a small $L$ the bound @eq:dep-gronwall-affine is close to $C + \varepsilon (t - a)$, the bound that the hypothesis gives when $L = 0$. Indeed $(e^{Lx} - 1)/L \to x$ as $L \to 0$.

## The differential form

Often the information is a bound on the derivative. If $u$ is differentiable and $u' \le \beta u + \gamma$ on $[a, b]$ with continuous $\beta$ and $\gamma$, then integration gives $u(t) \le u(a) + \int_a^t \gamma + \int_a^t \beta u$, which is @eq:dep-gronwall-hyp. When $\beta \ge 0$ the theorem applies. But for the differential form the sign of $\beta$ does not matter, and the proof is shorter.

::: proposition prop:dep-gronwall-differential (The differential form)
Let $u$ be differentiable on $[a, b]$ with $u'(t) \le \beta(t) u(t)$, where $\beta$ is continuous of any sign. Then $u(t) \le u(a) \exp\big( \int_a^t \beta \big)$ on $[a, b]$.
:::

::: proof
With $B(t) = \int_a^t \beta$, the derivative of $e^{-B} u$ is $e^{-B}(u' - \beta u) \le 0$. So $e^{-B(t)} u(t) \le u(a)$.
:::

::: lean prop:dep-gronwall-differential
:::

The integral form needs $\beta \ge 0$. With $\beta = -1$ and $\alpha = 1$ on $[0, 1]$, the constant $u = \tfrac12$ satisfies $u(t) \le 1 - \int_0^t u = 1 - t/2$. The conclusion of the theorem would be $\tfrac12 \le e^{-t}$, which is false at $t = 1$. The differential form does not apply to this $u$, since $u' = 0$ is not at most $-u$.

::: example ex:dep-gronwall-norm (The norm of a solution of a linear system)
Let $\mathbf{x}$ solve $\mathbf{x}' = A(t) \mathbf{x}$ on $[a, b]$, where $A$ is a continuous matrix function. The integral equation gives
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}(a) \rVert + \int_a^t \lVert A(s) \rVert \, \lVert \mathbf{x}(s) \rVert \, ds , $$
with the operator norm $\lVert A(s) \rVert$. @thm:dep-gronwall with the constant $\alpha = \lVert \mathbf{x}(a) \rVert$ gives $\lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}(a) \rVert \exp \int_a^t \lVert A(s) \rVert \, ds$. For a constant matrix this is $\lVert e^{(t - a)A} \mathbf{x}(a) \rVert \le e^{(t - a) \lVert A \rVert} \lVert \mathbf{x}(a) \rVert$, the bound of Chapter 2.
:::

::: check chk:dep-gronwall
1. A continuous $u$ satisfies $u(t) \le 2 + \int_0^t 3u(s) \, ds$ on $[0, 1]$. Give a bound for $u(1)$.
2. A continuous $u$ satisfies $u(t) \le t + \int_0^t u(s) \, ds$ on $[0, 2]$. Give a bound for $u(t)$ from @cor:dep-gronwall-affine.
3. Why can the bound of Grönwall's inequality not be improved in general?
:::
