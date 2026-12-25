---
title: The subgradient method
---

Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be convex, finite everywhere, and maybe not differentiable. At each point $x$ it has a subgradient $g \in \partial f(x)$ (@thm:cvxf-subgradient-exists), that is, a vector with $f(y) \ge f(x) + \langle g, y - x \rangle$ for all $y$ (@def:cvxf-subgradient). The simplest method replaces the gradient by a subgradient.

## The method

The **subgradient method** starts at $x_0$, and at step $k = 1, 2, \dots$ chooses a subgradient $g_{k-1} \in \partial f(x_{k-1})$ and a step $\alpha_k > 0$ and sets
$$ x_k = x_{k-1} - \alpha_k g_{k-1} . $$ {#eq:prox-subgradient-step}
N. Shor proposed it in the 1960s for large problems of planning [@shor1985].

::: algorithm alg:prox-subgradient (Subgradient method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and a rule that returns a subgradient at each point, a start $x_0$, the constants $R$ and $G$, and a count of steps $n$.
1. set $x = x_0$ and $f_{\mathrm{best}} = f(x_0)$
2. for $k = 1, 2, \dots, n$:
3. | choose $g \in \partial f(x)$; if $g = 0$: return $x$
4. | set $x = x - \frac{R}{G \sqrt{k}} \, g$
5. | set $f_{\mathrm{best}} = \min(f_{\mathrm{best}}, f(x))$
6. return $f_{\mathrm{best}}$ and the point where it was attained
:::

The method is not a descent method. Let $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ and take the point $(1, 0)$. By the rules of @prop:cvxf-subdifferential-rules, $\partial f(1, 0)$ is the segment of the vectors $(1, s)$ with $\lvert s \rvert \le 2$, and $g = (1, 2)$ is one of them. Along $-g$ we get $f(1 - t, -2t) = 1 + 3t$ for $0 \le t \le 1$, so every step in this direction goes up. So the method cannot use a line search. It fixes the steps $\alpha_k$ in advance and keeps the best value found so far.

What the method does decrease is the distance to a minimizer. Let $x^*$ be a minimizer and $f^* = f(x^*)$. Then
$$ \lVert x_k - x^* \rVert^2 = \lVert x_{k-1} - x^* \rVert^2 - 2 \alpha_k \langle g_{k-1}, x_{k-1} - x^* \rangle + \alpha_k^2 \lVert g_{k-1} \rVert^2 , $$
and the subgradient inequality at $x_{k-1}$ with $y = x^*$ gives $\langle g_{k-1}, x_{k-1} - x^* \rangle \ge f(x_{k-1}) - f^*$. Hence
$$ \lVert x_k - x^* \rVert^2 \le \lVert x_{k-1} - x^* \rVert^2 - 2 \alpha_k \big( f(x_{k-1}) - f^* \big) + \alpha_k^2 \lVert g_{k-1} \rVert^2 . $$ {#eq:prox-subgradient-one-step}
When $\alpha_k$ is small enough, the middle term wins, and the step moves toward every minimizer.

## The rate

::: theorem thm:prox-subgradient-rate (Rate of the subgradient method) {lean="none: Mathlib has no convergence rates for the subgradient method"}
Let $f$ be convex on $\mathbb{R}^n$ with a minimizer $x^*$, let $\lVert x_0 - x^* \rVert \le R$, and let $\lVert g_{k-1} \rVert \le G$ for each subgradient that the method uses. Then for each $k \ge 1$
$$ \min_{0 \le j \le k} f(x_j) - f^* \le \frac{R^2 + G^2 \sum_{j=1}^k \alpha_j^2}{2 \sum_{j=1}^k \alpha_j} . $$ {#eq:prox-subgradient-rate}
With the fixed step $\alpha_j = R/(G \sqrt{k})$ for $j = 1, \dots, k$, the bound is $RG/\sqrt{k}$. With $\alpha_j = R/(G \sqrt{j})$, it is at most $RG (2 + \ln k)/(2 \sqrt{k})$.
:::

The plan of the proof has two steps, and @exr:prox-subgradient-rate-proof asks for the details.

1. Sum @eq:prox-subgradient-one-step over the steps $1, \dots, k$. The distances telescope, and $\lVert x_k - x^* \rVert^2 \ge 0$ gives $2 \sum_j \alpha_j (f(x_{j-1}) - f^*) \le R^2 + G^2 \sum_j \alpha_j^2$.
2. Bound each $f(x_{j-1}) - f^*$ below by the best gap, and divide by $2 \sum_j \alpha_j$. For the two rules of steps, bound $\sum_j 1/j \le 1 + \ln k$ and $\sum_j 1/\sqrt{j} \ge \sqrt{k}$.

The fixed step needs $k$ in advance. The steps $R/(G\sqrt{j})$ do not, and lose a factor $\ln k$. With a fixed step $\alpha$ for ever, the bound tends to $G^2 \alpha / 2$ and not to $0$.

A gap $\varepsilon$ costs about $(RG/\varepsilon)^2$ steps, a hundred times more for each digit. Gradient descent on an L-smooth function needs $LR^2/(2\varepsilon)$ steps (@thm:gdes-convex-rate), and Nesterov's method of the order of $\sqrt{L/\varepsilon} R$. The subgradient method cannot do better on its class. Let $x_k$ lie in $x_0 + \operatorname{span}(g_0, \dots, g_{k-1})$ for each $k$, as in the model of @def:nest-first-order-model. Then for each $k < n$ there is a convex function $f$ on $\mathbb{R}^n$ with a minimizer at the distance $R$ from $x_0$, whose subgradients have norms at most $G$ on the ball $\lVert x - x_0 \rVert \le 2R$, such that
$$ \min_{0 \le j \le k} f(x_j) - f^* \ge \frac{RG}{2 (2 + \sqrt{k + 1})} . $$
The function is a maximum of $k + 1$ coordinates plus a quadratic [@nesterov2018, Section 3.2.1]. So the rate $1/\sqrt{k}$ is the best possible for this class of functions, up to a constant factor, and a faster method must use more than one subgradient per step. The proximal methods of this chapter use the structure of $f$ instead.

## A run

@fig:prox-subgradient runs @alg:prox-subgradient on $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ from $x_0 = (2, 1)$, with the subgradient $(\operatorname{sign} x, 2 \operatorname{sign} y)$ and $\operatorname{sign} 0 = 0$. The minimizer is $x^* = 0$, so $R = \lVert x_0 \rVert = \sqrt5$, and the subgradients have norms at most $G = \sqrt5$. The steps are $\alpha_k = R/(G\sqrt{k}) = 1/\sqrt{k}$. The function `Subgradient` in `examples/C4/proximal/` has the loop body

```go file=examples/C4/proximal/proximal.go region=subgradient
g := sub(x)
a := R / (G * math.Sqrt(float64(k+1))) // the step does not depend on f(x_k)
for i := range x {
    x[i] -= a * g[i]
}
```

Its loop counts from $k = 0$, so $k + 1$ is the step number of @alg:prox-subgradient.

::: figure fig:prox-subgradient {fig=c4-prox-subgradient width=1}
The subgradient method on $f(x, y) = \lvert x \rvert + 2 \lvert y \rvert$ from $(2, 1)$ with the steps $\alpha_k = 1/\sqrt{k}$. (a) The level sets $f = 1, 2, 3, 4$ and the iterates $x_0, \dots, x_{24}$. The iterates jump across the axis $y = 0$, where $f$ has its fold, and approach the minimizer $0$. (b) The values $f(x_k)$ (dots), the best value so far (solid) and the bound @eq:prox-subgradient-rate (dashed), against $k$ on logarithmic scales. The values go up at $499$ of the first $1000$ steps. The best value is $0.332$ at $k = 10$, $0.0313$ at $k = 100$ and $1.6 \cdot 10^{-5}$ at $k = 1000$, where the bound is $0.343$.
:::

The first step uses $g_0 = (1, 2)$ and $\alpha_1 = 1$ and lands on $x_1 = (1, -1)$, with $f(x_1) = 3$. The bound is far from tight here, since it must hold for the worst function of the class.

::: check chk:prox-subgradient
In the run of @fig:prox-subgradient, compute $x_2$ and $x_3$ and the values $f(x_2)$ and $f(x_3)$. At which of the first three steps does $f$ go up? Does $\lVert x_k - x^* \rVert^2$ fall at each of these steps? Compare $f(x_{k-1}) - f^*$ with $\alpha_k G^2/2$, the size that @eq:prox-subgradient-one-step needs for a sure decrease.
:::
