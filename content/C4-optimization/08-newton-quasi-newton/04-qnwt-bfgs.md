---
title: Quasi-Newton methods and BFGS
---

A Newton step needs the Hessian and a solve of order $n^3$. The methods of this section keep an approximation $B_k$ of the Hessian and correct it with the gradients that they compute anyway.

## The secant equation

Write $s_k = x_{k+1} - x_k$ and $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$. Then $y_k = \int_0^1 \nabla^2 f(x_k + \theta s_k) s_k \, d\theta$, which is close to $\nabla^2 f(x_{k+1}) s_k$ when $s_k$ is short.

::: definition def:qnwt-secant-equation (Secant equation)
The **secant equation** for $B_{k+1}$ is
$$ B_{k+1} s_k = y_k . $$ {#eq:qnwt-secant}
A **quasi-Newton method** takes the steps $x_{k+1} = x_k + t_k p_k$ with $B_k p_k = -\nabla f(x_k)$, where each $B_{k+1}$ is symmetric positive definite and satisfies @eq:qnwt-secant.
:::

::: lean def:qnwt-secant-equation
:::

In one variable it makes $b_{k+1}$ the slope of a secant of $f'$ (@exr:qnwt-secant-one-dim). Since $s_k^{\mathsf T} y_k = s_k^{\mathsf T} B_{k+1} s_k$, a quasi-Newton method needs $s_k^{\mathsf T} y_k > 0$ at every step.

## The BFGS update

For $n > 1$ the secant equation does not fix $B_{k+1}$. We choose a correction of rank two.

::: definition def:qnwt-bfgs (BFGS update)
Let $B_k$ be symmetric positive definite and $s_k^{\mathsf T} y_k > 0$. The BFGS update is
$$ B_{k+1} = B_k - \frac{B_k s_k s_k^{\mathsf T} B_k}{s_k^{\mathsf T} B_k s_k} + \frac{y_k y_k^{\mathsf T}}{y_k^{\mathsf T} s_k} . $$ {#eq:qnwt-bfgs-b}
The **BFGS method** is the quasi-Newton method with this update. It is named after Broyden, Fletcher, Goldfarb and Shanno, who found it in 1970 [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970].
:::

::: lean def:qnwt-bfgs
:::

It satisfies the secant equation, since $B_{k+1} s_k = B_k s_k - B_k s_k + y_k$. Among the symmetric matrices that satisfy it, $B_{k+1}^{-1}$ is the closest to $B_k^{-1}$ in a weighted Frobenius norm [@nocedal2006, Section 6.1]. Below we write $s = s_k$, $y = y_k$ and $\sigma_k = 1/(y^{\mathsf T} s)$.

::: proposition prop:qnwt-bfgs-inverse (The inverse update) {lean="none: the matrix identity for the inverse is long to check in Lean, and Mathlib has no BFGS results"}
Let $B_k$ be symmetric positive definite, $H_k = B_k^{-1}$ and $s^{\mathsf T} y > 0$. Then $B_{k+1}$ of @eq:qnwt-bfgs-b is invertible, and its inverse is
$$ H_{k+1} = (I - \sigma_k s y^{\mathsf T}) \, H_k \, (I - \sigma_k y s^{\mathsf T}) + \sigma_k s s^{\mathsf T} . $$ {#eq:qnwt-bfgs-h}
:::

::: proof
Write $\sigma = \sigma_k$ and $V = I - \sigma y s^{\mathsf T}$, so that $H_{k+1} = V^{\mathsf T} H_k V + \sigma s s^{\mathsf T}$. Since $V y = 0$, we get $H_{k+1} y = s$, and so $H_{k+1} B_{k+1} s = H_{k+1} y = s$. Now let $s^{\mathsf T} B_k z = 0$. Then $V B_k z = B_k z$ and $B_{k+1} z = B_k z + \sigma (y^{\mathsf T} z) y$, so
$$ H_{k+1} B_{k+1} z = V^{\mathsf T} z + \sigma (y^{\mathsf T} z) s = z . $$
The vector $s$ and these $z$ span $\mathbb{R}^n$, since $s^{\mathsf T} B_k s > 0$. So $H_{k+1} B_{k+1} = I$.
:::

With @eq:qnwt-bfgs-h the step $p_k = -H_k \nabla f(x_k)$ needs no linear solve, and each update costs $O(n^2)$ operations.

::: proposition prop:qnwt-bfgs-positive (BFGS keeps positive definiteness)
If $H_k$ is symmetric positive definite and $s^{\mathsf T} y > 0$, then $H_{k+1}$ of @eq:qnwt-bfgs-h is symmetric positive definite.
:::

::: proof
$H_{k+1}$ is symmetric by its form. Let $z \in \mathbb{R}^n$ and $w = (I - \sigma_k y s^{\mathsf T}) z = z - \sigma_k (s^{\mathsf T} z) y$. Then
$$ z^{\mathsf T} H_{k+1} z = w^{\mathsf T} H_k w + \sigma_k (s^{\mathsf T} z)^2 . $$
Both terms are at least $0$. If the sum is $0$, then $s^{\mathsf T} z = 0$ and $w = 0$. But then $w = z$, so $z = 0$.
:::

::: lean prop:qnwt-bfgs-positive
:::

## The Wolfe conditions

Backtracking (@alg:gdes-backtracking) does not give $s^{\mathsf T} y > 0$. A second condition does. Let $p$ be a [[descent-direction|descent direction]] at $x$, so that $\varphi(t) = f(x + tp)$ has $\varphi'(0) = \nabla f(x)^{\mathsf T} p < 0$.

::: definition def:qnwt-wolfe (Wolfe conditions)
Let $0 < c_1 < c_2 < 1$. A step $t > 0$ satisfies the **Wolfe conditions** if
$$ f(x + tp) \le f(x) + c_1 t \nabla f(x)^{\mathsf T} p , $$ {#eq:qnwt-armijo-w}
$$ \nabla f(x + tp)^{\mathsf T} p \ge c_2 \nabla f(x)^{\mathsf T} p . $$ {#eq:qnwt-curvature}
The first is the [[armijo-condition|Armijo condition]] @eq:gdes-armijo, and the second is the **curvature condition**. The strong Wolfe conditions replace @eq:qnwt-curvature by $\lvert \nabla f(x + tp)^{\mathsf T} p \rvert \le c_2 \lvert \nabla f(x)^{\mathsf T} p \rvert$ [@wolfe1969].
:::

::: lean def:qnwt-wolfe
:::

The curvature condition rules out steps that are too short, after which $\varphi$ still falls steeply. With $s = tp$ it gives $s^{\mathsf T} y = t (\varphi'(t) - \varphi'(0)) \ge (c_2 - 1) t \varphi'(0) > 0$. So by @prop:qnwt-bfgs-positive, BFGS with Wolfe steps keeps every $H_k$ positive definite. The usual constants are $c_1 = 10^{-4}$ and $c_2 = 0.9$ [@nocedal2006, Section 3.1]. @fig:qnwt-wolfe shows the steps that satisfy both conditions.

::: figure fig:qnwt-wolfe {fig=c4-qnwt-wolfe width=0.8}
The Wolfe steps for $\varphi(t) = 1 - 1.35 t + 1.8 t^2 - 0.85 t^3 + 0.125 t^4$ with $c_1 = 0.1$ (large, to make the line visible) and $c_2 = 0.5$. The curvature condition fails for $t < 0.220$. The dashed line of @eq:qnwt-armijo-w lies below $\varphi$ on $(1.578, 1.8)$ and for $t > 3.422$. The shaded steps $[0.220, 1.578] \cup [1.8, 3.422]$ remain.
:::

::: theorem thm:qnwt-wolfe-exists (Wolfe steps exist) {lean="none: the proof needs a long argument with the intermediate value and mean value theorems"}
Let $f$ be continuously differentiable, $\nabla f(x)^{\mathsf T} p < 0$, and $\varphi(t) = f(x + tp)$ bounded below on $(0, \infty)$. If $0 < c_1 < c_2 < 1$, then an open interval of steps $t > 0$ satisfies the strong Wolfe conditions, and so the Wolfe conditions.
:::

The proof has three steps [@nocedal2006, Lemma 3.1]; @exr:qnwt-wolfe-exists-proof asks for the details.

1. The line $\ell(t) = \varphi(0) + c_1 t \varphi'(0)$ is unbounded below, and $\varphi < \ell$ near $0^+$. So there is a smallest $t' > 0$ with $\varphi(t') = \ell(t')$.
2. By the mean value theorem there is $t'' \in (0, t')$ with $\varphi'(t'') = (\varphi(t') - \varphi(0))/t' = c_1 \varphi'(0)$. Then $c_2 \varphi'(0) < \varphi'(t'') < 0$.
3. So $t''$ satisfies both strong Wolfe conditions strictly, and by continuity so does each $t$ near $t''$.

## A line search for the Wolfe conditions

::: algorithm alg:qnwt-wolfe-search (Line search for the strong Wolfe conditions) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $\varphi(t) = f(x + tp)$ and $\varphi'$ with $\varphi'(0) < 0$, and $0 < c_1 < c_2 < 1$.
1. set $t_- = 0$ and $t = 1$
2. repeat:
3. | if @eq:qnwt-armijo-w fails, or $t_- > 0$ and $\varphi(t) \ge \varphi(t_-)$: return zoom$(t_-, t)$
4. | if $\lvert \varphi'(t) \rvert \le c_2 \lvert \varphi'(0) \rvert$: return $t$
5. | if $\varphi'(t) \ge 0$: return zoom$(t, t_-)$
6. | set $t_- = t$ and $t = 2t$
7. zoom$(lo, hi)$: repeat:
8. | set $t = (lo + hi)/2$
9. | if @eq:qnwt-armijo-w fails or $\varphi(t) \ge \varphi(lo)$: set $hi = t$
10. | else: if $\lvert \varphi'(t) \rvert \le c_2 \lvert \varphi'(0) \rvert$, return $t$; if $\varphi'(t)(hi - lo) \ge 0$, set $hi = lo$; set $lo = t$
:::

The search doubles $t$ until it brackets an acceptable step, and then halves the bracket. In zoom, $lo$ is the best step so far that satisfies @eq:qnwt-armijo-w. The function `Wolfe` in `examples/C4/newton/` follows the algorithm and stops after $60$ halvings.

Nocedal and Wright choose the trial steps by interpolation instead [@nocedal2006, Algorithms 3.5 and 3.6]. On Rosenbrock's function from $(-1.2, 1)$ along $-\nabla f$, with $c_1 = 10^{-4}$ and $c_2 = 0.9$, the function `Wolfe` returns $t = 2^{-10}$ after $12$ values (`TestWolfe` logs them).

## The BFGS method

::: algorithm alg:qnwt-bfgs (BFGS method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a start $x_0$ and a tolerance $\varepsilon$.
1. set $x = x_0$, $H = I$ and $g = \nabla f(x)$
2. for $k = 0, 1, 2, \dots$ while $\lVert g \rVert \ge \varepsilon$:
3. | set $p = -H g$, and find $t$ by @alg:qnwt-wolfe-search with $c_1 = 10^{-4}$ and $c_2 = 0.9$
4. | set $s = tp$, $x = x + s$, $y = \nabla f(x) - g$ and $g = \nabla f(x)$
5. | if $k = 0$, set $H = (s^{\mathsf T} y / y^{\mathsf T} y) \, I$
6. | update $H$ by @eq:qnwt-bfgs-h
7. return $x$
:::

Step 5 scales $H_0$ to the inverse Hessian along the first step [@nocedal2006, eq. (6.20)]. The function `BFGS` expands @eq:qnwt-bfgs-h:

```go file=examples/C4/newton/newton.go region=bfgs
sy := convex.Dot(s, y) // positive under the Wolfe conditions
if k == 0 {
    for i := range H { // scale H_0 = I to the size of the Hessian along s
        H[i][i] = sy / convex.Dot(y, y)
    }
}
sigma, Hy := 1/sy, matVec(H, y)
c := sigma*sigma*convex.Dot(y, Hy) + sigma
for i := range H { // H = (I − σ s yᵀ) H (I − σ y sᵀ) + σ s sᵀ
    for j := range H {
        H[i][j] += -sigma*(Hy[i]*s[j]+s[i]*Hy[j]) + c*s[i]*s[j]
    }
}
```

On Rosenbrock's function from $(-1.2, 1)$, BFGS brings $\lVert \nabla f \rVert$ below $10^{-8}$ in $33$ steps, and below $10^{-10}$ in $34$ steps with $99$ values of $f$. Damped Newton needs $21$ steps and gradient descent $19435$ (`TestRosenbrock`).

On a strictly convex quadratic with exact line searches, BFGS reaches the minimizer in at most $n$ steps. If it takes $n$ steps, then $B_n$ is the Hessian [@nocedal2006, Chapter 6] (@fig:qnwt-bfgs).

::: figure fig:qnwt-bfgs {fig=c4-qnwt-bfgs width=0.7}
The ellipses $z^{\mathsf T} B_k z = 1$ of BFGS on $\frac12 x^{\mathsf T} A x$, $A$ with rows $(6, 2)$ and $(2, 3)$, from $x_0 = (1, 1.5)$, $B_0 = I$, with exact line searches. $B_1$ has eigenvalues $0.985$ and $6.978$, and $B_2 = A$. Since $B_1 s_0 = A s_0$, the ellipses of $B_1$ and $A$ meet on the line of $s_0$ (dashed).
:::

The older DFP update [@davidon1959] is @eq:qnwt-bfgs-h with $B$ for $H$ and $y$ and $s$ exchanged. It corrects a poor matrix more slowly [@nocedal2006, Section 6.1]. The symmetric rank one update $B_{k+1} = B_k + v v^{\mathsf T} / (v^{\mathsf T} s)$, $v = y - B_k s$, satisfies the secant equation, but it can lose positive definiteness (@exr:qnwt-sr1).

## Superlinear convergence

A sequence $x_k \to x^*$ has **superlinear convergence** if $\lVert x_{k+1} - x^* \rVert / \lVert x_k - x^* \rVert \to 0$, which is faster than every linear rate.

::: proposition prop:qnwt-dennis-more (Dennis and Moré) {lean="none: Mathlib has no results on superlinear convergence"}
Let $f$ be twice continuously differentiable, and let $x_{k+1} = x_k + p_k$ with $B_k p_k = -\nabla f(x_k)$ and $p_k \ne 0$. Let $x_k \to x^*$, where $\nabla f(x^*) = 0$ and $\nabla^2 f(x^*)$ is positive definite. Then the convergence is superlinear if and only if
$$ \lim_{k \to \infty} \frac{\lVert (B_k - \nabla^2 f(x^*)) \, p_k \rVert}{\lVert p_k \rVert} = 0 . $$ {#eq:qnwt-dennis-more}
:::

We do not prove it [@dennis1974]. The matrices $B_k$ need not converge to the Hessian; they must become right along the steps.

::: theorem thm:qnwt-bfgs-superlinear (Convergence of BFGS) {lean="none: Mathlib has no convergence results for the BFGS method"}
Run BFGS on a twice continuously differentiable $f$ with Wolfe steps, $c_1 < \frac12$, and the step $t = 1$ tried first.

1. If the level set $\{ x : f(x) \le f(x_0) \}$ is convex and $m I \preceq \nabla^2 f(x) \preceq M I$ on it with $m > 0$, then $x_k$ converges to the minimizer $x^*$ from every symmetric positive definite $H_0$.
2. If $x_k \to x^*$, where $\nabla^2 f(x^*)$ is positive definite and $\nabla^2 f$ is Lipschitz near $x^*$, and $\sum_k \lVert x_k - x^* \rVert < \infty$, then $t_k = 1$ for all large $k$, and the convergence is superlinear.
:::

We state the theorem without proof [@nocedal2006, Theorems 6.5 and 6.6]. Under part 1 the iterates converge linearly, so the sum in part 2 is finite, and the proof of part 2 checks @eq:qnwt-dennis-more. On Rosenbrock's function the norm of the gradient falls from $1.1$ after step $26$ to below $10^{-8}$ after step $33$ (@fig:qnwt-rates). For nonconvex $f$ no general global result is known for BFGS.

::: check chk:qnwt-bfgs
In one variable let $b_k = 2$, $s_k = 1$ and $y_k = 3$. Compute $b_{k+1}$ by @eq:qnwt-bfgs-b and $h_{k+1}$ by @eq:qnwt-bfgs-h. What goes wrong if $y_k = -1$, and which condition of a Wolfe line search prevents it?
:::
