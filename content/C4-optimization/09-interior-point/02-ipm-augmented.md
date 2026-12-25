---
title: The augmented Lagrangian
---

The penalty method moves the constraint error $h(x_\rho) \approx \nu^* / \rho$ to zero by making $\rho$ large. If we knew $\nu^*$, we could shift the penalty instead, and a fixed $\rho$ would do.

::: definition def:ipm-augmented-lagrangian (Augmented Lagrangian)
For the problem of minimizing $f(x)$ subject to $h(x) = 0$, the **augmented Lagrangian** with the penalty $\rho > 0$ is
$$ L_\rho(x, \nu) = f(x) + \langle \nu, h(x) \rangle + \frac{\rho}{2} \lVert h(x) \rVert^2 . $$ {#eq:ipm-augmented}
:::

::: lean def:ipm-augmented-lagrangian
:::

It is the Lagrange function @eq:kkt-lagrange-function plus the quadratic penalty. Its gradient in $x$ is $\nabla f(x) + J(x)^{\mathsf T} (\nu + \rho h(x))$. So if $x_+$ minimizes $L_\rho(\cdot, \nu)$, then $x_+$ satisfies the Lagrange condition with the multiplier $\nu + \rho h(x_+)$, and only the constraint $h(x_+) = 0$ can fail. This suggests the update of the multipliers.

::: algorithm alg:ipm-multipliers (Method of multipliers) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and $h$ with their derivatives, a start $x_0$, a first multiplier $\nu_0$, a penalty $\rho > 0$ and a count $N$ of rounds.
1. set $x = x_0$ and $\nu = \nu_0$
2. for $k = 0, 1, \dots, N - 1$:
3. | minimize $L_\rho(\cdot, \nu)$ by damped Newton from $x$, and set $x$ to the minimizer
4. | set $\nu = \nu + \rho \, h(x)$
5. return $x$ and $\nu$
:::

The function `Multipliers` in `examples/C4/interior/` has the loop body

```go file=examples/C4/interior/penalty.go region=multipliers
tr := minimize(Augmented(f, h, nu, rho), x) // minimize L_ρ(·, ν)
x = tr.X
next := make([]float64, len(h))
for i := range h {
    next[i] = nu[i] + rho*h[i].F(x) // the multiplier update
}
nu = next
```

In the example of @sec:ipm-penalty, the minimizer of $L_\rho(\cdot, \nu)$ is $x = y = (\rho - \nu)/(2 + 2\rho)$, so $h = -(\nu + 1)/(1 + \rho)$ and the update gives
$$ \nu_{k+1} + 1 = \frac{\nu_k + 1}{1 + \rho} . $$
The error of the multiplier falls by the fixed factor $1 + \rho$ at each round. With $\rho = 1$ and $\nu_0 = 0$ we get $\nu_k = -1 + 2^{-k}$, and with $\rho = 10$ the error is $11^{-k}$ (`TestMultipliers`). @fig:ipm-multipliers shows both. The penalty method with $\rho = 10$ stops at the constraint error $h = -1/11$, while the method of multipliers with the same $\rho$ reaches $10^{-8}$ in eight rounds.

::: figure fig:ipm-multipliers {fig=c4-ipm-multipliers width=0.8}
The error $\nu_k + 1$ of the method of multipliers for $x^2 + y^2$ with the constraint $x + y = 1$, from $\nu_0 = 0$, on a logarithmic scale. For $\rho = 1$ the error halves at each round, and for $\rho = 10$ it falls by the factor $11$.
:::

## Dual ascent

The update has a meaning in terms of Chapter 4. Let
$$ d_\rho(\nu) = \inf_x L_\rho(x, \nu) $$
be the dual function of the problem "minimize $f(x) + \frac\rho2 \lVert h(x) \rVert^2$ subject to $h(x) = 0$", which has the same solutions as the original one. By weak duality (@thm:ldual-weak), $d_\rho(\nu) \le p^*$ for every $\nu$.

::: proposition prop:ipm-multipliers-dual-ascent (The update is a step of dual ascent)
If $x_\nu$ minimizes $L_\rho(\cdot, \nu)$, then for every $\nu'$
$$ d_\rho(\nu') \le d_\rho(\nu) + \langle h(x_\nu), \nu' - \nu \rangle . $$
So $h(x_\nu)$ is a supergradient of the concave function $d_\rho$ at $\nu$, and the update $\nu_+ = \nu + \rho \, h(x_\nu)$ is a step of length $\rho$ along it.
:::

::: proof
Since $L_\rho$ is affine in $\nu$, we get $d_\rho(\nu') \le L_\rho(x_\nu, \nu') = L_\rho(x_\nu, \nu) + \langle h(x_\nu), \nu' - \nu \rangle = d_\rho(\nu) + \langle h(x_\nu), \nu' - \nu \rangle$.
:::

::: lean prop:ipm-multipliers-dual-ascent
:::

In the example $d_\rho$ is a concave quadratic with the derivative $h(x_\nu) = -(\nu + 1)/(1 + \rho)$, so its second derivative is $-1/(1 + \rho)$. The step $\rho$ along the gradient leaves the factor $1 - \rho/(1 + \rho) = 1/(1 + \rho)$ of the error. A larger $\rho$ makes $d_\rho$ flatter and the ascent faster, while the subproblems get worse conditioned by @prop:ipm-penalty-conditioning. A moderate $\rho$ gives fast convergence with well-conditioned subproblems. This is the reason for the success of the method in practice.

For inequalities $g_i(x) \le 0$ the multipliers $\lambda_i$ must stay nonnegative, and the update becomes $\lambda_i \leftarrow \max(0, \lambda_i + \rho \, g_i(x))$ [@nocedal2006, Section 17.4]. The method of multipliers also leads to the alternating direction method of multipliers (ADMM) of @sec:prox-admm, which minimizes $L_\rho$ in blocks of variables.

::: check chk:ipm-augmented
For the problem "minimize $x^2$ subject to $x = 1$", find the minimizer of $L_\rho(\cdot, \nu)$, and show that the method of multipliers gives $\nu_{k+1} + 2 = (\nu_k + 2)/(1 + \rho/2)$. How many rounds does $\rho = 2$ need from $\nu_0 = 0$ to bring the error below $10^{-6}$?
:::
