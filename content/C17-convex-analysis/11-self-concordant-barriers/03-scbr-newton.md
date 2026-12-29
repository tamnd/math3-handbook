---
title: Newton's method with this ruler
---

In C4 the bound for damped Newton on a strongly convex function depends on constants $\mu$, $M$ and $L$ of the Hessian (@thm:qnwt-damped). These constants change with the coordinates, but Newton's method does not: it makes the same steps after a linear change of variables. Can we count the steps with numbers that do not change either?

In this section $\phi$ is closed, self-concordant and nondegenerate on $Q$, so $\phi''(x)$ is positive definite for each $x \in Q$. The *Newton step* at $x$ is $n(x) = -\phi''(x)^{-1} \phi'(x)$, and the [[newton-decrement|Newton decrement]] (@def:qnwt-decrement) is
$$ \lambda(x) = \langle \phi'(x), \phi''(x)^{-1} \phi'(x) \rangle^{1/2} = \lVert n(x) \rVert_x = \max \{ \langle \phi'(x), h \rangle : \lVert h \rVert_x \le 1 \} . $$
The last form follows from Cauchy-Schwarz for the inner product $\langle \phi''(x) u, v \rangle$, since $\langle \phi'(x), h \rangle = -\langle \phi''(x) n(x), h \rangle$. All three are unchanged by a linear change of variables.

We use one fact on matrices. If $A$ and $B$ are positive definite and $A \preceq B$, then $B^{-1} \preceq A^{-1}$. Indeed, $C = A^{-1/2} B A^{-1/2} \succeq I$, so $C^{-1} \preceq I$, and $C^{-1} = A^{1/2} B^{-1} A^{1/2}$.

::: theorem thm:scbr-newton (Newton steps) {lean="none: Mathlib has no self-concordant functions"}
Let $x \in Q$, $\lambda = \lambda(x)$ and $n = n(x)$.

1. The damped step $x^+ = x + n/(1 + \lambda)$ lies in $Q$, and $\phi(x^+) \le \phi(x) - \omega(\lambda)$.
2. If $\lambda < 1$, then the full step $y = x + n$ lies in $Q$, and $\lambda(y) \le \big( \lambda/(1 - \lambda) \big)^2$.
:::

::: proof
Part 1. The step $h = n/(1 + \lambda)$ has $\lVert h \rVert_x = r = \lambda/(1 + \lambda) < 1$, so $x^+ \in Q$ by @thm:scbr-dikin. Also $\langle \phi'(x), h \rangle = -\lambda^2/(1 + \lambda)$. Part 4 of that theorem gives
$$ \phi(x^+) - \phi(x) \le -\frac{\lambda^2}{1 + \lambda} - \frac{\lambda}{1 + \lambda} - \log \Big( 1 - \frac{\lambda}{1 + \lambda} \Big) = -\lambda + \log(1 + \lambda) = -\omega(\lambda) . $$

Part 2. Since $\lVert n \rVert_x = \lambda < 1$, we have $y \in Q$. Let $H = \phi''(x)$ and
$$ G = \int_0^1 \big( \phi''(x + tn) - H \big) \, dt . $$
Then $\phi'(y) = \phi'(x) + \int_0^1 \phi''(x + tn) n \, dt = \phi'(x) + H n + G n = G n$. Part 2 of @thm:scbr-dikin at the point $x + tn$, with $r = t\lambda$, gives
$$ \big( (1 - t\lambda)^2 - 1 \big) H \preceq \phi''(x + tn) - H \preceq \big( (1 - t\lambda)^{-2} - 1 \big) H . $$
We integrate over $t \in [0, 1]$. The right side gives $\frac{1}{1 - \lambda} - 1 = \frac{\lambda}{1 - \lambda} = \alpha$, and the left side gives $-(\lambda - \lambda^2/3) \ge -\alpha$. So $-\alpha H \preceq G \preceq \alpha H$. The symmetric matrix $H^{-1/2} G H^{-1/2}$ then has its eigenvalues in $[-\alpha, \alpha]$, so
$$ \langle G n, H^{-1} G n \rangle = \lvert H^{-1/2} G H^{-1/2} (H^{1/2} n) \rvert^2 \le \alpha^2 \lvert H^{1/2} n \rvert^2 = \alpha^2 \lambda^2 . $$
By @thm:scbr-dikin also $\phi''(y) \succeq (1 - \lambda)^2 H$, so $\phi''(y)^{-1} \preceq (1 - \lambda)^{-2} H^{-1}$. Hence
$$ \lambda(y)^2 = \langle G n, \phi''(y)^{-1} G n \rangle \le \frac{\alpha^2 \lambda^2}{(1 - \lambda)^2} = \frac{\lambda^4}{(1 - \lambda)^4} . $$
:::

::: proposition prop:scbr-minimum (When a minimizer exists) {lean="none: Mathlib has no self-concordant functions"}
The function $\phi$ has a minimizer if and only if $\lambda(x) < 1$ for some $x \in Q$. The minimizer $x^*$ is then unique, and $\phi(x) - \phi(x^*) \le \omega_*(\lambda(x))$ at each $x$ with $\lambda(x) < 1$.
:::

::: proof
At a minimizer $\phi' = 0$, so $\lambda = 0$. Conversely, let $\lambda = \lambda(x) < 1$. For $y \in Q$ let $r = \lVert y - x \rVert_x$. Part 3 of @thm:scbr-dikin and $\langle \phi'(x), y - x \rangle \ge -\lambda r$ give
$$ \phi(y) \ge \phi(x) - \lambda r + \omega(r) . $$ {#eq:scbr-min-lower}
The function $\chi(r) = \omega(r) - \lambda r$ has $\chi'(r) = r/(1 + r) - \lambda$, which tends to $1 - \lambda > 0$. So $\chi(r) \to \infty$, and there is $R$ with $\chi(r) > 0$ for $r > R$. The set $S = \{ y \in Q : \phi(y) \le \phi(x) \}$ then lies in $\{ \lVert y - x \rVert_x \le R \}$, which is bounded since $\phi''(x)$ is positive definite. The set $S$ is closed in $\mathbb{R}^n$, since $(y, \phi(x))$ lies in the closed epigraph exactly for $y \in S$. So $S$ is compact and nonempty, and $\phi$ has a minimum on it, which is a minimum on $Q$. It is unique, since $\phi'' \succ 0$ makes $\phi$ strictly convex.

By @eq:scbr-min-lower, $\phi(x) - \phi(x^*) \le \max_{r \ge 0} (\lambda r - \omega(r))$. The derivative $\lambda - r/(1 + r)$ vanishes at $r = \lambda/(1 - \lambda)$, and there the value is $\frac{\lambda^2 - \lambda}{1 - \lambda} + \log \frac{1}{1 - \lambda} = \omega_*(\lambda)$.
:::

## Counting the steps

Run the method that takes the damped step while $\lambda > \frac14$ and the full step after that.

- Each damped step lowers $\phi$ by at least $\omega(\frac14) = \frac14 - \log \frac54 > 0.0268$. So there are at most $(\phi(x_0) - \phi(x^*))/0.0268$ damped steps.
- Once $\lambda_k \le \frac14$, part 2 gives $\lambda_{k+1} \le \frac{16}{9} \lambda_k^2 \le \frac19$. With $\mu_k = \frac{16}{9} \lambda_k \le \frac49$ this reads $\mu_{k+1} \le \mu_k^2$, so $\lambda_{k+j} \le \frac{9}{16} (\frac49)^{2^j}$.

The minimizer exists by @prop:scbr-minimum as soon as some $\lambda_k < 1$. If none exists, $\lambda$ stays $\ge 1$ and each step lowers $\phi$ by at least $\omega(1) > 0.3$, so $\phi$ is unbounded below. All constants are absolute. In C4 the same count contained the constants $\mu$, $M$ and $L$ of the function.

The program of this chapter runs the method. The loop computes $n(x)$ and $\lambda(x)$ from the gradient and the Hessian, and then takes this step.

```go file=examples/C17/barriers/centre.go region=damped
t := 1.0
if lam > 0.25 {
    t = 1 / (1 + lam) // the damped step: φ falls by at least λ − log(1 + λ)
}
x = [2]float64{x[0] + t*n[0], x[1] + t*n[1]}
```

::: example ex:scbr-volume-centre (The analytic centre of the polygon of the volume)
Take the polygon $x_1 + x_2 \le 4$, $x_1 + 3x_2 \le 6$, $x_1 \le 3$, $x_1 \ge 0$, $x_2 \ge 0$, with the barrier $\phi(x) = -\sum_{i=1}^5 \log (b_i - \langle a_i, x \rangle)$. Start at $x_0 = (1, 1)$, where the slacks are $2, 2, 2, 1, 1$ and $\phi(x_0) = -3 \log 2 \approx -2.0794$. The program gives these values, rounded. The last $\lambda$ is computed with more digits, since in float64 it is only rounding noise near $10^{-15}$.

| $k$ | $x_k$ | $\phi(x_k)$ | $\lambda(x_k)$ | step |
| --- | --- | --- | --- | --- |
| 0 | $(1, 1)$ | $-2.0794$ | $0.563$ | damped |
| 1 | $(0.9064, 0.8440)$ | $-2.2224$ | $0.265$ | damped |
| 2 | $(0.8516, 0.7415)$ | $-2.2563$ | $5.86 \cdot 10^{-2}$ | full |
| 3 | $(0.8334, 0.7141)$ | $-2.2580$ | $3.47 \cdot 10^{-4}$ | full |
| 4 | $(0.8333, 0.7143)$ | $-2.2580$ | $4.58 \cdot 10^{-8}$ | full |
| 5 | $(0.8333, 0.7143)$ | $-2.2580$ | $8.0 \cdot 10^{-16}$ | stop |

The first step lowers $\phi$ by $0.143$, more than $\omega(0.563) \approx 0.116$. From $k = 2$ on, $\lambda_{k+1} \le (\lambda_k/(1 - \lambda_k))^2$: for $k = 2$ the bound is $3.9 \cdot 10^{-3}$, and the true value is ten times smaller. The number of correct digits doubles in each full step (@fig:scbr-newton). At $k = 2$ the bound of @prop:scbr-minimum says $\phi(x_2) - \phi(x^*) \le \omega_*(0.0586) \approx 0.0018$, and the true gap is $0.0017$.
:::

::: figure fig:scbr-newton {fig=c17-scbr-newton width=0.65}
The decrement $\lambda(x_k)$ of @ex:scbr-volume-centre in a log scale, with the bound $(\lambda/(1 - \lambda))^2$ of each full step. The steepening curve shows quadratic convergence.
:::

::: example ex:scbr-no-minimum (No minimizer)
For $\phi(x) = -\log x$ on $(0, \infty)$ we have $n(x) = x$ and $\lambda(x) = 1$ at every $x$. There is no minimizer, and @prop:scbr-minimum shows that $\lambda < 1$ is the right test. The damped step moves $x$ to $\frac32 x$ and lowers $\phi$ by $\log \frac32 \approx 0.405 \ge \omega(1) \approx 0.307$. A full step goes to $2x$.

Without self-concordance part 2 of @thm:scbr-newton fails. The function $\phi(x) = x^4$ on $\mathbb{R}$ is convex, but $\lvert \phi''' \rvert / \phi''^{3/2} = 24 \lvert x \rvert/(12 x^2)^{3/2}$ is unbounded near $0$. Here $n(x) = -x/3$ and $\lambda(x) = 2x^2/\sqrt3$. The full step gives $\lambda(\frac23 x) = \frac49 \lambda(x)$ for every $x \ne 0$. This is linear and not quadratic convergence.
:::

::: check chk:scbr-newton
1. Compute $n(x)$ and $\lambda(x)$ for $\phi(x) = x - \log x$ on $(0, \infty)$. Where is $\lambda < 1$?
2. In part 2 of @thm:scbr-newton, what bound do you get for $\lambda(y)$ when $\lambda = \frac12$?
3. Which constant in the bound of C4 (@thm:qnwt-damped) changes under $x \mapsto 2x$, and why does $\lambda$ not change?
:::
