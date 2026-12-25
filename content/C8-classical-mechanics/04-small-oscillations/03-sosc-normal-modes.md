---
title: Normal modes
---

The equations $T_0q'' + U_0q = 0$ tie all coordinates together. This section finds coordinates in which they fall apart into $n$ separate equations.

## Motions of one shape

We look for a motion in which all coordinates swing in step: $q(t) = \cos(\nu t)\,s$ with a fixed column $s \ne 0$. We put this into @eq:sosc-linear and get
$$ U_0s = \nu^2\,T_0s . $$ {#eq:sosc-generalized}
So $\lambda = \nu^2$ must be a root of
$$ \det(U_0 - \lambda T_0) = 0 , $$ {#eq:sosc-secular}
a polynomial equation of degree $n$ in $\lambda$. The matrix $T_0^{-1}U_0$ is in general not symmetric, but the roots are real, and there are enough columns $s$.

::: theorem thm:sosc-normal-modes (Normal modes)
Let $T_0$ and $U_0$ be real symmetric $n \times n$ matrices, and let $T_0$ be positive definite. There are real numbers $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$ and a basis $s_1, \dots, s_n$ of $\mathbb{R}^n$ with
$$ s_j \cdot T_0s_k = \begin{cases} 1 & \text{if } j = k , \\ 0 & \text{if } j \ne k , \end{cases} \qquad U_0s_k = \lambda_k\,T_0s_k . $$ {#eq:sosc-orthogonal}
The numbers $\lambda_k$ are the roots of @eq:sosc-secular with their multiplicities. With $q = \sum_k y_ks_k$ the quadratic parts are
$$ T_2 = \tfrac12\sum_k (y_k')^2 , \qquad U_2 = \tfrac12\sum_k \lambda_ky_k^2 , $$ {#eq:sosc-diagonal}
and the equations $T_0q'' + U_0q = 0$ become $y_k'' = -\lambda_ky_k$ for $k = 1, \dots, n$. If $U_0$ is positive definite, all $\lambda_k$ are positive.
:::

::: lean thm:sosc-normal-modes
:::

You prove this in @exr:sosc-normal-modes. The idea is to use $x \cdot T_0y$ as the inner product. Write $T_0 = CC^{\mathsf T}$ with the Cholesky factor $C$. In the coordinates $x = C^{\mathsf T}q$ the kinetic energy is $\frac12\lVert x'\rVert^2$, and the potential energy has the symmetric matrix
$$ A = C^{-1}U_0C^{-\mathsf T} . $$ {#eq:sosc-reduced}
The spectral theorem (@thm:spectral-real) gives an orthonormal basis of eigenvectors of $A$, and $C^{-\mathsf T}$ takes it back to the basis $s_1, \dots, s_n$.

Compare this with @thm:inv-simultaneous-diagonal: two diagonalizable operators have a common basis of eigenvectors only if they commute. Two quadratic forms do not have to commute. But without a positive definite form the theorem can fail: $\frac12(x^2 - y^2)$ and $xy$ have no common diagonal basis (@exr:sosc-two-forms).

@fig:sosc-ellipses shows the theorem for the double pendulum. Along $s_1$ and $s_2$ the two ellipses have parallel tangents, since $U_0s$ and $T_0s$ are normal vectors there.

::: figure fig:sosc-ellipses {fig=c8-sosc-ellipses width=0.95}
The ellipses $q \cdot T_0q = 1$ (kinetic energy) and $q \cdot U_0q = 1$ (potential energy) of the double pendulum. (a) In the angles $q = (\theta_1, \theta_2)$. Each dashed line along $s_1$ or $s_2$ meets both ellipses at points with parallel tangents. (b) In the coordinates $y_1, y_2$ the first ellipse is the unit circle, and the second has its axes along the coordinate axes, with the half axes $1/\nu_1$ and $1/\nu_2$.
:::

## The three kinds of modes

The equation $y'' = -\lambda y$ has three kinds of solutions:
$$ y = \begin{cases} A\cos(\nu t - \delta) & \text{if } \lambda = \nu^2 > 0 , \\ a + bt & \text{if } \lambda = 0 , \\ ae^{\kappa t} + be^{-\kappa t} & \text{if } \lambda = -\kappa^2 < 0 . \end{cases} $$ {#eq:sosc-three-kinds}

::: definition def:sosc-normal-mode (Normal mode)
A **normal mode** of the linearized system is a motion $q(t) = A\cos(\nu t - \delta)\,s$ with $\nu > 0$ and $U_0s = \nu^2T_0s$, $s \ne 0$. The column $s$ is the shape of the mode.
:::

::: lean def:sosc-normal-mode
:::

::: definition def:sosc-normal-frequency (Normal frequency)
The numbers $\nu_k = \sqrt{\lambda_k}$ for the positive roots $\lambda_k$ of @eq:sosc-secular are the **normal frequencies** of the system at the equilibrium. Another name is characteristic frequencies.
:::

::: lean def:sosc-normal-frequency
:::

::: definition def:sosc-zero-mode (Zero mode)
A **zero mode** is a column $s \ne 0$ with $U_0s = 0$. Then $\lambda = 0$ is a root of @eq:sosc-secular, and $q(t) = (a + bt)s$ is a motion of the linearized system for all numbers $a$ and $b$.
:::

::: lean def:sosc-zero-mode
:::

By @eq:sosc-congruence the frequencies do not depend on the chart: if $\tilde{q} = Jq$, then $\det(U_0 - \lambda T_0) = (\det J)^2\det(\tilde{U}_0 - \lambda\tilde{T}_0)$. The period of the mode is $2\pi/\nu$.

If $U_0$ is positive definite, every motion of the linearized system is a sum of $n$ normal modes. By @eq:sosc-diagonal each mode keeps its own energy $\frac12(y_k'^2 + \nu_k^2y_k^2)$, and no energy moves from one mode to another. The start fixes the amplitudes: by @eq:sosc-orthogonal, $y_k(0) = s_k \cdot T_0q(0)$ and $y_k'(0) = s_k \cdot T_0q'(0)$.

If two roots are equal, $\lambda_k = \lambda_{k+1}$, then each combination of $s_k$ and $s_{k+1}$ is again the shape of a mode. An example is the spherical pendulum, which can swing in each vertical plane.

If one $\lambda_k$ is negative, a small start along $s_k$ grows like $e^{\kappa t}$ in the linear system. This happens at the two equilibria of the double pendulum with one rod up. The two results of Section 4.1 do not cover them. But the linearization has the eigenvalue $\kappa > 0$, so both are unstable in the nonlinear system too (@exr:lzn-unstable-not-stable).

::: pitfall pit:sosc-zero-mode (A zero mode is not an oscillation)
With $\lambda = 0$ the solution is $a + bt$, which is not periodic when $b \ne 0$, and not bounded. The full system can be stable or not, as @pit:sosc-flat shows.
:::

## The computation

For $n = 2$ the equation @eq:sosc-secular is a quadratic equation. For larger $n$ we follow the proof: reduce to one symmetric matrix, and use the Jacobi method of A1 (@alg:jacobi-eigen).

::: algorithm alg:sosc-normal-modes (Normal modes)
1. input: symmetric $n \times n$ matrices $T_0$ and $U_0$, with $T_0$ positive definite, and a tolerance $\varepsilon > 0$
2. compute the Cholesky factor $C$ with $T_0 = CC^{\mathsf T}$; if it fails, stop: $T_0$ is not positive definite
3. solve $CB = U_0$ for $B$, and solve $CA = B^{\mathsf T}$ for $A$
4. compute the eigenvalues $\lambda_1 \le \dots \le \lambda_n$ of $A$ and orthonormal eigenvectors $x_1, \dots, x_n$ by @alg:jacobi-eigen
5. for $k = 1, \dots, n$: solve $C^{\mathsf T}s_k = x_k$ for $s_k$
6. for $k = 1, \dots, n$: if $\lambda_k > \varepsilon$, set $\nu_k = \sqrt{\lambda_k}$; if $\lvert\lambda_k\rvert \le \varepsilon$, report a zero mode; otherwise report a growing solution
7. return $\lambda_k$, $s_k$ and the reports of step 6
:::

Step 3 gives the matrix @eq:sosc-reduced: $B = C^{-1}U_0$, and $B^{\mathsf T} = U_0C^{-\mathsf T}$ since $U_0$ is symmetric. All systems are triangular. The package `examples/C8/modes` has this code for the steps 2 to 5, with matrices stored by rows.

```go file=examples/C8/modes/modes.go region=modes
c, err := Cholesky(t)
if err != nil {
    return nil, nil, err
}
a := zero(len(u))
for i, row := range u { // the rows of B^T, for C B = U
    a[i] = lower(c, row)
}
a = transpose(a)
for i, row := range a { // C A = B^T, and A is symmetric
    a[i] = lower(c, row)
}
lambda, s = Jacobi(a)
for k, x := range s {
    s[k] = upper(c, x)
}
```

A computed zero root is rarely exactly $0$. It can come out as $-10^{-17}$, with no real square root. So step 6 needs the tolerance $\varepsilon$, a small multiple of the size of $A$.

::: check chk:sosc-normal-modes
1. Find the numbers $\lambda_1, \lambda_2$ and shapes for $T_0 = I$ and $U_0 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
2. A system with $n = 2$ has $\lambda_1 = 0$ and $\lambda_2 = 4$. Write all motions of the linearized system. Which are periodic?
3. Show that $s_j \cdot T_0s_k = 0$ follows from $U_0s_j = \lambda_jT_0s_j$ and $U_0s_k = \lambda_kT_0s_k$ when $\lambda_j \ne \lambda_k$.
:::
