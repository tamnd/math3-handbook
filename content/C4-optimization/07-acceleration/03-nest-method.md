---
title: Nesterov's method
---

The heavy ball of @sec:nest-heavy-ball can fail on strongly convex functions that are not quadratic (@prop:nest-heavy-ball-fails). In 1983 Nesterov changed two things [@nesterov1983]. He takes the gradient at the point that the momentum reaches, and he lets the momentum grow along a fixed sequence. The result converges for every convex L-smooth function, with the rate $1/k^2$ of the lower bound @thm:nest-lower-convex. In this section $f$ is convex and L-smooth with a minimizer $x^*$, and $f^* = f(x^*)$.

## The method

::: definition def:nest-accelerated (Accelerated gradient method)
Let $f$ be convex and L-smooth, and let $x_0 \in \mathbb{R}^n$. The **accelerated gradient method** starts from $y_0 = x_0$ and $t_0 = 1$, and for $k = 0, 1, 2, \dots$ sets
$$ x_{k+1} = y_k - \frac1L \nabla f(y_k), \qquad t_{k+1} = \frac{1 + \sqrt{1 + 4 t_k^2}}{2}, \qquad y_{k+1} = x_{k+1} + \frac{t_k - 1}{t_{k+1}} \big( x_{k+1} - x_k \big) . $$ {#eq:nest-agd}
:::

::: lean def:nest-accelerated
:::

It is also called Nesterov's method. We use the form of Beck and Teboulle [@beck2009], who use it with a prox step in FISTA (Chapter 10). The point $y_k$ is the extrapolated point. The number $m_k = (t_k - 1)/t_{k+1}$ is the [[momentum-coefficient|momentum]] of step $k$.

The heavy ball @eq:nest-heavy-ball takes the gradient at $x_k$. Nesterov's method first moves with the momentum to $y_k = x_k + m_{k-1}(x_k - x_{k-1})$ and then corrects the move with the gradient there. If the momentum carries the iterate too far up a wall of the valley, the gradient at $y_k$ sees the wall and pushes back.

By induction, $y_k$ and $x_k$ lie in $x_0 + \operatorname{span}\{\nabla f(y_0), \dots, \nabla f(y_{k-1})\}$. So the method is a [[first-order-method|first-order method]] (@def:nest-first-order-model), and the lower bounds of @sec:nest-lower-bounds apply to it.

## The sequence $t_k$

Since $t_0 = 1$, the first momentum is $m_0 = 0$, so the first two steps are steps of gradient descent.

::: proposition prop:nest-t-sequence (The sequence of Nesterov's method)
The numbers $t_k$ of @eq:nest-agd satisfy, for each $k \ge 0$,
$$ t_{k+1}^2 - t_{k+1} = t_k^2 $$ {#eq:nest-t-identity}
and
$$ \frac{k + 2}{2} \le t_k \le k + 1 . $$ {#eq:nest-t-bounds}
:::

::: proof
The number $t_{k+1}$ is the larger root of $s^2 - s - t_k^2 = 0$, since the roots are $(1 \pm \sqrt{1 + 4t_k^2})/2$. This is @eq:nest-t-identity.

For the bounds, use induction. They hold for $t_0 = 1$. Since $\sqrt{1 + 4t^2} \ge 2t$ for $t \ge 0$, we have $t_{k+1} \ge (1 + 2t_k)/2 = t_k + \frac12$. Since $\sqrt{1 + 4t^2} \le 1 + 2t$, we have $t_{k+1} \le t_k + 1$. Add these steps to $t_0 = 1$.
:::

::: lean prop:nest-t-sequence
:::

The test `TestTSequence` checks @eq:nest-t-identity for $k \le 1000$, and @exr:nest-lean-t-sequence proves it in Lean. With $t_k \approx (k + 2)/2$, the momentum is
$$ m_k = \frac{t_k - 1}{t_{k+1}} \approx \frac{k}{k + 3} = 1 - \frac{3}{k + 3} . $$
The number $3$ returns in the differential equation of @sec:nest-restart.

## The algorithm

::: algorithm alg:nest-agd (Nesterov's method with the sequence $t_k$) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the constant $L$, a start $x_0$ and a count of steps $n$.
1. set $x = y = x_0$ and $t = 1$; record $f(x)$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $g = \nabla f(y)$, $x^+ = y - g/L$ and $t^+ = (1 + \sqrt{1 + 4t^2})/2$
4. | set $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$, then $x = x^+$ and $t = t^+$
5. | record $f(x)$
6. return $x$ and the record
:::

The function `AGD` in `examples/C4/accel/` follows the algorithm. Its loop body is

```go file=examples/C4/accel/accel.go region=agd
tn := NextT(t)
m := (t - 1) / tn // the momentum coefficient
for i := range x {
    next := y[i] - g[i]/L // a gradient step from the extrapolated point
    y[i] = next + m*(next-x[i])
    x[i] = next
}
t = tn
```

## The rate

::: theorem thm:nest-convex-rate (Rate of Nesterov's method) {lean="none: Mathlib has no convergence rates for accelerated methods"}
Let $f$ be convex and L-smooth with a minimizer $x^*$. The iterates of @eq:nest-agd satisfy, for each $k \ge 1$,
$$ f(x_k) - f^* \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$ {#eq:nest-convex-rate}
:::

The lower bound @thm:nest-lower-convex is $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$, smaller by the constant factor $64/3$. So in the worst case no first-order method beats Nesterov's method by more than this factor. Gradient descent, with the bound of @thm:gdes-convex-rate, needs about the square of the steps.

## A Lyapunov function

The proof of @thm:gdes-convex-rate used that the values $f(x_k)$ fall, and here they do not always fall (@prop:nest-not-monotone). A **Lyapunov function of a method** is a number $E_k$ computed from the iterates that does not increase from step to step and that bounds the error. It acts like the energy of a system with friction.

::: proposition prop:nest-lyapunov (An energy that does not increase) {lean="none: Mathlib has no energy bounds for accelerated methods, and the proof is a long chain of bounds"}
Let $f$ be convex and L-smooth with a minimizer $x^*$, run @eq:nest-agd, and write $v_k = f(x_k) - f^*$. For $k \ge 1$ put
$$ u_k = t_{k-1} x_k - (t_{k-1} - 1) x_{k-1} - x^* , \qquad E_k = \frac2L t_{k-1}^2 v_k + \lVert u_k \rVert^2 . $$ {#eq:nest-energy}
Then $E_{k+1} \le E_k$ for each $k \ge 1$, and $E_1 \le \lVert x_0 - x^* \rVert^2$.
:::

The proof has three steps: a basic inequality for one gradient step, its use against $x_k$ and against $x^*$ with the weights $t_k - 1$ and $1$, and a multiplication by $t_k$. In the last step the identity @eq:nest-t-identity turns $t_k^2 - t_k$ into $t_{k-1}^2$, and the algebra closes. @exr:nest-convex-rate-proof writes out the routine parts.

::: proof
Step 1. Let $y^+ = y - \nabla f(y)/L$. The sufficient decrease @eq:cvxf-sufficient-decrease and the first-order condition @eq:cvxf-first-order at $y$, with $\nabla f(y) = -L(y^+ - y)$, give for each $x$
$$ f(x) - f(y^+) \ge \frac L2 \lVert y^+ - y \rVert^2 + L \langle y^+ - y, y - x \rangle . $$ {#eq:nest-basic}

Step 2. Fix $k \ge 1$, and write $s = t_k \ge 1$ and $d = x_{k+1} - y_k$. Apply @eq:nest-basic with $y = y_k$, against $x = x_k$ with the weight $s - 1$ and against $x = x^*$ with the weight $1$. The sum is
$$ (s - 1) v_k - s v_{k+1} \ge \frac{sL}{2} \lVert d \rVert^2 + L \langle d, s y_k - (s - 1) x_k - x^* \rangle . $$

Step 3. Multiply by $s$. On the left $s(s - 1) = t_{k-1}^2$ by @eq:nest-t-identity. On the right put $a = s d$ and $b = s y_k - (s - 1) x_k - x^*$, so that the right side is $\frac L2 (\lVert a + b \rVert^2 - \lVert b \rVert^2)$. The update of $y_k$ in @eq:nest-agd gives $b = u_k$ and $a + b = u_{k+1}$. Multiply by $2/L$:
$$ \frac2L t_{k-1}^2 v_k - \frac2L t_k^2 v_{k+1} \ge \lVert u_{k+1} \rVert^2 - \lVert u_k \rVert^2 , $$
which says $E_{k+1} \le E_k$. For $E_1$, apply @eq:nest-basic with $y = x_0$ and $x = x^*$, and complete the square in the same way.
:::

Beck and Teboulle start at $t_1 = 1$ [@beck2009, Lemma 4.1], so their $t_k$ is our $t_{k-1}$.

::: proof (Proof of @thm:nest-convex-rate)
By @prop:nest-lyapunov, $\frac2L t_{k-1}^2 v_k \le E_k \le E_1 \le \lVert x_0 - x^* \rVert^2$. By @eq:nest-t-bounds, $t_{k-1} \ge (k + 1)/2$, so $t_{k-1}^2 \ge (k + 1)^2/4$. Hence
$$ f(x_k) - f^* = v_k \le \frac{L \lVert x_0 - x^* \rVert^2}{2 t_{k-1}^2} \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$
:::

## The method is not monotone

::: proposition prop:nest-not-monotone (The values can rise) {lean="none: the example needs bounds on nested square roots in the iterates that are long to check in Lean"}
Nesterov's method is not a descent method: there are convex L-smooth functions and starts with $f(x_{k+1}) > f(x_k)$ for some $k$. For example, let $f(x) = \frac12 x^2$ on $\mathbb{R}$, take $L = 2$ and $x_0 = 1$. Then $f(x_5) > f(x_4)$.
:::

::: proof
The function is L-smooth with $L = 2$, since $f'' = 1 \le 2$. The step is $x_{k+1} = y_k - y_k/2 = y_k/2$. From $t_1 = (1 + \sqrt5)/2$, $t_2 \approx 2.1935$, $t_3 \approx 2.7498$ and $t_4 \approx 3.2949$ the momenta are $m_0 = 0$, $m_1 \approx 0.2818$, $m_2 \approx 0.4340$ and $m_3 \approx 0.5311$. The iterates are:

- $x_1 = 0.5$ and $y_1 = x_1$, since $m_0 = 0$;
- $x_2 = 0.25$ and $y_2 = 0.25 - 0.2818 \cdot 0.25 \approx 0.1796$;
- $x_3 \approx 0.0898$ and $y_3 \approx 0.0898 - 0.4340 \cdot 0.1602 \approx 0.0202$;
- $x_4 \approx 0.0101$ and $y_4 \approx 0.0101 - 0.5311 \cdot 0.0797 \approx -0.0322$;
- $x_5 \approx -0.0161$.

So $\lvert x_5 \rvert > \lvert x_4 \rvert$ and $f(x_5) \approx 1.3 \cdot 10^{-4} > f(x_4) \approx 5.1 \cdot 10^{-5}$. The momentum carried $y_4$ past the minimizer.
:::

In $E_k$ a rise of the gap is paid for by a fall of $\lVert u_k \rVert^2$. On the valley $\frac12 (x^2 + 100 y^2)$ the rises are large (@fig:nest-ripples). The test `TestRateAndRestart` checks there that $f$ rises at some steps and that @eq:nest-convex-rate holds for $k \le 300$. @sec:nest-restart uses the rises to restart the method.

## The two rates on one problem

To show the slopes of the two bounds, a problem needs curvatures at all scales, as @eq:gdes-octaves had in Chapter 6. @fig:nest-rates uses
$$ f(x) = \frac12 \sum_{i=1}^{N} \frac{1}{i^2} \Big( x_i - \frac{1}{\sqrt{i}} \Big)^2 \qquad \text{on } \mathbb{R}^N, \ N = 20000 , $$ {#eq:nest-scales}
with $L = 1$, $f^* = 0$ and $\lVert x_0 - x^* \rVert^2 = \sum_{i \le N} 1/i \approx 10.48$ from $x_0 = 0$. Between $k = 100$ and $k = 1000$ the slope of $\log f(x_k)$ against $\log k$ is about $-1.00$ for gradient descent and $-1.95$ for Nesterov's method. At $k = 1000$ the gaps are $1.25 \cdot 10^{-4}$ and $9.6 \cdot 10^{-7}$.

::: figure fig:nest-rates {fig=c4-nest-rates width=0.85}
Gradient descent with the step $1/L$ and Nesterov's method @eq:nest-agd on @eq:nest-scales from $0$, on logarithmic axes. The dashed lines are the upper bounds $L \lVert x_0 - x^* \rVert^2/(2k)$ and $2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, of slopes $-1$ and $-2$. The dotted line is the lower bound of @thm:nest-lower-convex. It holds for the worst function, not for this one, so Nesterov's method may cross it.
:::

::: check chk:nest-method
Let $f(x, y) = \frac12 (x^2 + 4y^2)$ with $L = 4$, and start @eq:nest-agd at $x_0 = (1, 1)$. Compute $x_1$, $x_2$, $y_2$ and $x_3$, and compare $f(x_3)$ with the bound @eq:nest-convex-rate and with $f$ at the third iterate of gradient descent with the step $1/4$.
:::
