---
title: Linear systems, exact and approximate
---

The cart of Section 1.2 obeys $x_1' = x_2$, $x_2' = u$. In matrix form this is $x' = A x + B u$ with
$$ A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
Most of this book works with such linear systems. They arise in two ways: as the exact law of a simple machine, and as the first-order part of a nonlinear system near a point of rest. A computer adds a third form, since it changes the control only at the steps of its clock.

## Linear systems

A linear system is the control system
$$ x' = A x + B u , \qquad y = C x + D u , $$ {#eq:fbck-linear-system}
with $X = \mathbb{R}^n$, $U \subseteq \mathbb{R}^m$ and real matrices $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, $C \in \mathbb{R}^{p \times n}$ and $D \in \mathbb{R}^{p \times m}$. The vector $y \in \mathbb{R}^p$ is the output, the part of the state and the control that we measure. The right side $A x + B u$ satisfies the hypothesis of @cor:fbck-linear-growth, so each solution lives as long as its control.

For a constant $A$ the principal matrix of @prop:fbck-linear is $\Phi(t, s) = e^{A (t - s)}$, the [[matrix-exponential|matrix exponential]]. Indeed, $t \mapsto e^{A (t - s)}$ has the derivative $A e^{A (t - s)}$ by @prop:lsys-exp-derivative and the value $I$ at $t = s$, and part 1 of @prop:fbck-linear gives uniqueness. With $b = B u$, @eq:fbck-variation becomes
$$ x(t) = e^{A (t - t_0)} x^0 + \int_{t_0}^t e^{A (t - s)} B u(s) \, ds . $$ {#eq:fbck-linear-solution}

## Linearization

::: definition def:fbck-linearization (Linearization) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system with $f$ of class $C^1$ on $X \times \mathbb{R}^m$. Let $\bar x \in X$ and $\bar u \in U$ with $f(\bar x, \bar u) = 0$, so that $x = \bar x$ is a solution for the constant control $\bar u$. With $A = D_x f(\bar x, \bar u)$ and $B = D_u f(\bar x, \bar u)$, the **linearized control system** at $(\bar x, \bar u)$ is $\xi' = A \xi + B v$. Here $\xi$ stands for $x - \bar x$, and $v$ for $u - \bar u$.
:::

For the fixed control $\bar u$, this is the [[linearization|linearization]] of $x' = f(x, \bar u)$ at its equilibrium $\bar x$, with the control as a second variable. @thm:fbck-variational makes the link exact. At the pair $(\bar x, \bar u)$, the derivative of the endpoint map is
$$ D E_T(\bar x, \bar u)(\eta, v) = e^{A T} \eta + \int_0^T e^{A (T - s)} B v(s) \, ds , $$
since here $A(s) = A$ and $B(s) = B$ are constant. This is the end of the linearized system from $\xi(0) = \eta$ under the control $v$. So the linearized system describes the first-order change of the end, for small changes of the start and the control.

## Controls that are constant on steps

A computer reads the state at the times $k h$, for a step $h > 0$ and $k = 0, 1, 2, \dots$, and holds its control constant until the next reading.

::: proposition prop:fbck-sampling (Sampling a linear system) {lean="none: no Lean tie is planned"}
Let $x$ solve $x' = A x + B u$, where $u(t) = u_k$ for $t \in [k h, (k + 1) h)$ and $k \ge 0$. Then $x_k = x(k h)$ satisfies
$$ x_{k + 1} = A_d x_k + B_d u_k , \qquad A_d = e^{A h} , \quad B_d = \int_0^h e^{A s} \, ds \, B . $$ {#eq:fbck-sampled}
If $A$ is invertible, then $B_d = A^{-1} (e^{A h} - I) B$.
:::

::: proof
Apply @eq:fbck-linear-solution from $t_0 = k h$ to $t = (k + 1) h$. The control is $u_k$ on this interval, up to one point, so
$$ x_{k + 1} = e^{A h} x_k + \int_{k h}^{(k + 1) h} e^{A ((k + 1) h - s)} \, ds \, B u_k . $$
The substitution $\sigma = (k + 1) h - s$ turns the integral into $\int_0^h e^{A \sigma} \, d\sigma$. If $A$ is invertible, then $s \mapsto A^{-1} e^{A s}$ has the derivative $e^{A s}$ by @prop:lsys-exp-derivative, and its values at $h$ and $0$ give the last claim.
:::

The pair of equations @eq:fbck-sampled is the **sampled-data system** of the step $h$. It is a system in discrete time, and from here on such systems stand beside those in continuous time. Between the readings the state still moves by @eq:fbck-linear-solution, but the sampled system sees it only at the times $k h$.

## Examples

For the cart, $A^2 = 0$, so the series of $e^{A s}$ stops after two terms and $e^{A s} = I + A s$. Then
$$ A_d = \begin{bmatrix} 1 & h \\ 0 & 1 \end{bmatrix} , \qquad B_d = \int_0^h \begin{bmatrix} s \\ 1 \end{bmatrix} ds = \begin{bmatrix} h^2 / 2 \\ h \end{bmatrix} . $$
This is the rule of a body under a constant force: the position gains $h$ times the velocity plus $h^2 / 2$ times the acceleration. Here $A$ is not invertible, and the formula $A^{-1} (e^{A h} - I) B$ has no meaning. The integral in @eq:fbck-sampled still gives $B_d$.

A program gets both matrices from one exponential. Let $M$ be the square matrix with the blocks $A$ and $B$ in its first block row and zeros below. Then $M^k$ has the blocks $A^k$ and $A^{k - 1} B$ in its first block row for $k \ge 1$, and zeros below. Since $\sum_{k \ge 1} h^k A^{k - 1} / k! = \int_0^h e^{A s} \, ds$, the first block row of $e^{M h}$ is $(A_d, B_d)$. The function `Sample` uses this, and its tests check the cart for three steps $h$.

```go file=examples/C24/simulate/sample.go region=sample
func Sample(A, B Matrix, h float64) (Ad, Bd Matrix) {
    n, m := len(A), len(B[0])
    M := Zeros(n+m, n+m)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            M[i][j] = A[i][j] * h
        }
        for j := 0; j < m; j++ {
            M[i][n+j] = B[i][j] * h
        }
    }
    E := Expm(M)
    Ad, Bd = Zeros(n, n), Zeros(n, m)
    for i := 0; i < n; i++ {
        copy(Ad[i], E[i][:n])
        copy(Bd[i], E[i][n:])
    }
    return Ad, Bd
}
```

Now put the broom of Section 1.1 on a cart whose position is $p$ and whose acceleration $u$ we choose. Newton's law in the frame of the cart gives
$$ p'' = u , \qquad \theta'' = \frac{g}{\ell} \sin \theta - \frac{u}{\ell} \cos \theta . $$
With the state $x = (p, p', \theta, \theta')$, the upright broom at rest is the pair $\bar x = 0$, $\bar u = 0$. The derivatives of $\frac{g}{\ell} \sin \theta - \frac{u}{\ell} \cos \theta$ at $\theta = 0$, $u = 0$ are $g / \ell$ in $\theta$ and $-1 / \ell$ in $u$. So the linearized system has
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & g / \ell & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 / \ell \end{bmatrix} . $$
If we measure the position and the angle, then $C$ has the rows $(1, 0, 0, 0)$ and $(0, 0, 1, 0)$, and $D = 0$.

The linearization can lose what matters. The system $x' = u^3$ with $U = \mathbb{R}$ has $f(0, 0) = 0$, and $A = 0$ and $B = 0$ at $(0, 0)$. The linearized system $\xi' = 0$ cannot move, but the system itself reaches each point $x^1$ at the time $1$ with the constant control $u = (x^1 - x^0)^{1/3}$.

::: check chk:fbck-linear
1. Give $A_d$ and $B_d$ of the cart for the step $h = 0.5$.
2. Linearize $x' = x - x^3 + u$ at the pairs $(0, 0)$ and $(1, 0)$.
3. Sample $x' = -x + u$ with the step $h$.
:::
