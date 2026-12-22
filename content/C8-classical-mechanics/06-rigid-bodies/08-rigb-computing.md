---
title: Computing a rotation
---

A short program solves the equations of this chapter. The rotation $R$ needs care, since it must stay in the group.

## Euler's equations

::: algorithm alg:rigb-euler (Euler's equations with two tests)
1. input: the moments $I_1, I_2, I_3 > 0$, the start $\boldsymbol{\Omega}_0$, the step $h > 0$ and the number of steps $n$
2. compute $E$ and $\lvert\mathbf{M}\rvert^2$ of $\boldsymbol{\Omega}_0$ by @eq:rigb-integrals
3. for $k = 0, 1, \dots, n - 1$:
4. $\quad$ find $\boldsymbol{\Omega}_{k+1}$ by one step of @alg:foe-rk4 for $\boldsymbol{\Omega}' = \mathbb{I}^{-1}(\mathbb{I}\boldsymbol{\Omega} \times \boldsymbol{\Omega})$
5. $\quad$ compute $E$ and $\lvert\mathbf{M}\rvert^2$ of $\boldsymbol{\Omega}_{k+1}$, and record the largest changes
6. return $\boldsymbol{\Omega}_0, \dots, \boldsymbol{\Omega}_n$ and the two largest changes
:::

The Go package `rigidbody` has this step in `EulerStep`. For $I = (1, 2, 3)$, $\boldsymbol{\Omega}_0 = (1, 1, 1)$ and $h = 10^{-3}$, both constants change by less than $10^{-11}$ over the time $100$. With $h = 0.1$ the energy changes by $3.3 \cdot 10^{-5}$, and with $h = 0.05$ by $1.0 \cdot 10^{-6}$. These tests do not see an error along the polhode, which is an error in time.

## A step inside the group

A Runge-Kutta step for the nine entries of $R' = R\hat{\boldsymbol{\Omega}}$ adds matrices. A sum of rotations is in general not a rotation, so the result leaves $SO(3)$. With $h = 0.1$ over the time $100$, an entry of $R^{\mathsf T}R - I$ grows to $4.4 \cdot 10^{-4}$. The better way is to multiply.

::: algorithm alg:rigb-lie-step (A step in the group)
1. input: the moments, $\boldsymbol{\Omega}_k$, $R_k \in SO(3)$ and the step $h > 0$
2. find $\bar{\boldsymbol{\Omega}}$ by a step of size $h/2$ of @alg:rigb-euler from $\boldsymbol{\Omega}_k$, and $\boldsymbol{\Omega}_{k+1}$ by a second one from $\bar{\boldsymbol{\Omega}}$
3. set $\mathbf{w} = h\bar{\boldsymbol{\Omega}}$ and $r = \lvert\mathbf{w}\rvert$
4. set $\alpha = \frac{\sin r}{r}$ and $\beta = \frac{1 - \cos r}{r^2}$ if $r > 0$, and $\alpha = 1$, $\beta = \frac12$ if $r = 0$
5. set $R_{k+1} = R_k\bigl(I + \alpha\hat{\mathbf{w}} + \beta\hat{\mathbf{w}}^2\bigr)$
6. return $\boldsymbol{\Omega}_{k+1}$ and $R_{k+1}$
:::

By @prop:lgp-rodrigues the factor in step 5 is the rotation $e^{\hat{\mathbf{w}}}$, which @alg:lgp-exp computes for a general group. So $R_{k+1}$ is a product of rotations, and only rounding can take it out of $SO(3)$. The function `Exp` computes this factor, with $1 - \cos r = 2\sin^2(r/2)$, which loses no digits for small $r$.

```go file=examples/C8/rigidbody/rigidbody.go region=lie
// LieStep moves w and R by the time h: R is multiplied by the rotation with
// the angular velocity w(t + h/2) of the middle of the step.
func LieStep(I, w Vec, r Mat, h float64) (Vec, Mat) {
    mid := EulerStep(I, w, h/2)
    r = r.Mul(Exp(Vec{h * mid[0], h * mid[1], h * mid[2]}))
    return EulerStep(I, mid, h/2), r
}
```

The step is exact when $\boldsymbol{\Omega}$ is constant. In general its error is $O(h^3)$. To see this, let $S(\tau) = R(t_0)^{\mathsf T}R(t_0 + \tau)$ with the middle $t_0$ of the step. Then $S(\tau) = I + \tau\hat{\boldsymbol{\Omega}} + \frac12\tau^2(\hat{\boldsymbol{\Omega}}^2 + \hat{\boldsymbol{\Omega}}') + O(\tau^3)$ with the values at $t_0$. A short computation gives $S(h/2) = S(-h/2)e^{h\hat{\boldsymbol{\Omega}}} + O(h^3)$. A rotation does not change the size of the errors of the earlier steps, so $n$ steps over a fixed time have the error $O(nh^3) = O(h^2)$.

The vector $R_k\mathbb{I}\boldsymbol{\Omega}_k$ should be constant, so it tests $R$. For the start $(1, 1, 1)$ and the time $100$ its largest error is $8.6 \cdot 10^{-3}$ with $h = 0.1$ and $2.1 \cdot 10^{-3}$ with $h = 0.05$. After $10^5$ steps with $h = 0.01$ every entry of $R^{\mathsf T}R - I$ is below $10^{-12}$.

## Unit quaternions

The second way uses the double cover $\rho$ of @thm:lgp-su2-so3. Let $R(t) = \rho(q(t))$ with a unit quaternion $q$, and read $\boldsymbol{\Omega}$ as a pure quaternion. Since $d\rho_1(\mathbf{w}) = 2\hat{\mathbf{w}}$, the equation $R' = R\hat{\boldsymbol{\Omega}}$ becomes $q' = \frac12q\,\boldsymbol{\Omega}$. Step 5 becomes $q_{k+1} = q_k\bigl(\cos\frac r2 + \sin\frac r2\,\frac{\mathbf{w}}{r}\bigr)$, and for $r = 0$ the factor is $1$. A division of $q_{k+1}$ by its length removes the rounding error of the length. The quaternions $q$ and $-q$ give the same rotation, so do not compare two quaternions entry by entry. The function `QuatStep` does this step.

## The top

::: algorithm alg:rigb-top (The Lagrange top in Euler angles)
1. input: $I_1$, $I_3$, $mgl$, the start $\varphi, \theta, \psi$ with $0 < \theta < \pi$, the rates $\theta'$, $\varphi'$, $\psi'$, the step $h > 0$ and the number of steps $n$
2. compute the constants $M_3$ and $M_z$ by @eq:rigb-top-integrals, and stop if $\lvert M_z\rvert = \lvert M_3\rvert$
3. repeat $n$ times: one step of @alg:foe-rk4 for $(\varphi, \theta, \psi, \theta')$ with @eq:rigb-top-rates and $I_1\theta'' = -U_{\mathrm{eff}}'(\theta)$
4. return the states and the largest change of $E_*$
:::

By @prop:rigb-top-reduction the angle $\theta$ stays between two circles, so $\sin\theta$ does not come near $0$ in the exact motion. If $\lvert M_z\rvert$ is near $\lvert M_3\rvert$, the axis can pass close to the vertical, and the steps must be small there. For a top that sleeps, use @eq:rigb-heavy in the body and @alg:rigb-lie-step.

::: check chk:rigb-computing
1. Why must the new factor in step 5 of @alg:rigb-lie-step stand on the right of $R_k$?
2. Compute the quaternion $q_{k+1}$ for $\mathbf{w} = \pi\mathbf{e}_3$ and $q_k = 1$. Which rotation is it?
3. A program keeps $E$ and $\lvert\mathbf{M}\rvert^2$ to $10^{-12}$. Does this show that $\boldsymbol{\Omega}(100)$ is right to $10^{-12}$?
:::
