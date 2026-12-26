---
title: Periodic coefficients
---

Many systems are driven by a periodic force: a swing that is pumped, a pendulum on a shaking support, the moon under the periodic pull of the sun. In the linear approximation they lead to $\mathbf{x}' = A(t)\mathbf{x}$ with a periodic matrix. Floquet's theorem says that such a system is a system with constant coefficients seen through a periodic change of coordinates.

In this section $A \colon \mathbb{R} \to \mathbb{R}^{n \times n}$ is continuous and has the period $T > 0$: $A(t + T) = A(t)$ for all $t$. We write $\Phi(t) = \Phi(t, 0)$ for the principal matrix solution with $\Phi(0) = I$.

## The monodromy matrix

If $X(t)$ is a fundamental matrix, so is $Y(t) = X(t + T)$, since $Y'(t) = A(t + T) X(t + T) = A(t) Y(t)$. For $X = \Phi$ this gives a rule for the shift by one period. The fundamental matrices $\Phi(t + T)$ and $\Phi(t)\Phi(T)$ solve the same matrix equation and agree at $t = 0$, so
$$ \Phi(t + T) = \Phi(t) M , \qquad M = \Phi(T) . $$ {#eq:lvar-shift}

::: definition def:lvar-monodromy (Monodromy matrix)
The matrix $M = \Phi(T, 0)$ is the **monodromy matrix** of the $T$-periodic system @eq:lvar-homogeneous.
:::

::: lean def:lvar-monodromy
:::

The solution with $\mathbf{x}(0) = \boldsymbol{\xi}$ has $\mathbf{x}(T) = M\boldsymbol{\xi}$, and by @eq:lvar-shift $\mathbf{x}(kT) = M^k \boldsymbol{\xi}$ for each integer $k$. So the map that records the state once in each period, at the times $0, T, 2T, \dots$, is the linear map $M$. For $t = kT + \tau$ with $0 \le \tau < T$ we have $\mathbf{x}(t) = \Phi(\tau) M^k \boldsymbol{\xi}$, and the matrices $\Phi(\tau)$ and $\Phi(\tau)^{-1}$ are bounded on $[0, T]$. So the behaviour of all solutions for large $t$ is the behaviour of the powers $M^k$.

The matrix $M$ depends on the start time. With $\Phi(t + s, s)$ in place of $\Phi(t, 0)$ we get $M_s = \Phi(s, 0) M \Phi(s, 0)^{-1}$, a matrix similar to $M$. So its eigenvalues, its trace and its determinant do not depend on $s$. By Abel's formula
$$ \det M = \exp \int_0^T \operatorname{tr} A(t) \, dt . $$ {#eq:lvar-det-m}

@fig:lvar-monodromy shows $M$ for a Mathieu equation, which @sec:lvar-hill studies. It maps the circle of initial values to an ellipse of the same area, since $\operatorname{tr} A = 0$ and so $\det M = 1$.

::: figure fig:lvar-monodromy {fig=n4-lvar-monodromy width=0.6}
The monodromy matrix of $y'' + (1 - 0.6 \cos 2t) y = 0$, of period $\pi$, acting in the $(y, y')$ plane. The unit circle of initial values (dashed) is mapped to the ellipse (solid). The two lines are the eigenvectors of $M$, close to the diagonals. Their multipliers are $-1.594$ and $-0.627$: one direction is stretched and reversed, the other is shrunk and reversed. The product of the multipliers is $1$.
:::

## The logarithm of a matrix

For a constant matrix, $M = e^{TA}$. To write a general $M$ in this form we need a logarithm. A2 has no logarithm of a matrix, but the Jordan form gives one.

::: lemma lem:lvar-log (The logarithm of an invertible matrix)
For each invertible complex $n \times n$ matrix $M$ there is a complex matrix $C$ with $e^C = M$.
:::

::: proof
By @cor:jor-complex, $M = S J S^{-1}$ with a Jordan matrix $J$. If $e^{L} = J$, then $e^{S L S^{-1}} = S e^{L} S^{-1} = M$. The exponential of a block diagonal matrix is block diagonal with the exponentials of the blocks, so it suffices to find a logarithm of one Jordan block $J_k(\lambda) = \lambda I + N$, with $N^k = 0$. Since $M$ is invertible, $\lambda \ne 0$.

Write $J_k(\lambda) = \lambda (I + K)$ with $K = N/\lambda$, so $K^k = 0$. Let $\ln \lambda$ be any complex number with $e^{\ln \lambda} = \lambda$, and let
$$ L = (\ln \lambda) I + \sum_{j=1}^{k-1} \frac{(-1)^{j+1}}{j} K^j , $$
the series of $\ln(1 + x)$ with $K$ in place of $x$, which stops since $K^k = 0$. The two parts of $L$ commute, so $e^L = \lambda \, e^{P(K)}$, where $P(x) = \sum_{j=1}^{k-1} (-1)^{j+1} x^j / j$. The power series $\exp(\ln(1 + x)) = 1 + x$ holds for $|x| < 1$, so the power series of $e^{P(x)}$ agrees with $1 + x$ up to the term $x^{k-1}$. Since $P(K)$ has no constant term, $e^{P(K)} = \sum_{m < k} P(K)^m / m!$ is a finite sum, and it is the polynomial of $e^{P(x)}$ up to degree $k - 1$ with $K$ in place of $x$. All higher powers of $K$ are zero. So $e^{P(K)} = I + K$ and $e^L = \lambda(I + K) = J_k(\lambda)$.
:::

A real matrix need not have a real logarithm. For $M = \operatorname{diag}(-1, 2)$ the equation $e^C = M$ has no real solution $C$, since $\det e^C = e^{\operatorname{tr} C} > 0$. So we allow complex matrices. One can show that $M^2$ always has a real logarithm when $M$ is real and invertible [@teschl2012, Section 3.6], so with the period $2T$ in place of $T$ everything below can be done over $\mathbb{R}$.

## Floquet's theorem

::: theorem thm:lvar-floquet (Floquet's theorem)
There are a matrix $B \in \mathbb{C}^{n \times n}$ with $e^{TB} = M$ and a function $P \colon \mathbb{R} \to \mathbb{C}^{n \times n}$ of class $C^1$, invertible at each $t$ and with the period $T$, such that
$$ \Phi(t) = P(t) \, e^{tB} \qquad \text{for all } t \in \mathbb{R} . $$ {#eq:lvar-floquet}
:::

::: proof
By @lem:lvar-log there is a matrix $C$ with $e^C = M$. Let $B = C/T$ and $P(t) = \Phi(t) e^{-tB}$. Then $P$ is of class $C^1$ and invertible, and @eq:lvar-floquet holds. Since $e^{-(t + T)B} = e^{-TB} e^{-tB} = M^{-1} e^{-tB}$, @eq:lvar-shift gives
$$ P(t + T) = \Phi(t) M M^{-1} e^{-tB} = P(t) . $$
:::

The factor $P(t)$ is bounded, with a bounded inverse, so the growth of the solutions is the growth of $e^{tB}$. In the new coordinates $\mathbf{y} = P(t)^{-1}\mathbf{x}$ the system becomes $\mathbf{y}' = B\mathbf{y}$ (@exr:lvar-lyapunov-change). The proof does not give $B$ or $P$ in closed form: we need $M$, and $M$ is found by solving the system over one period.

## Multipliers and exponents

::: definition def:lvar-floquet-multiplier (Floquet multipliers and exponents)
The eigenvalues $\rho$ of the monodromy matrix are the **Floquet multipliers** of the periodic system. A complex number $\mu$ with $e^{\mu T} = \rho$ is a **Floquet exponent** that belongs to $\rho$.
:::

::: lean def:lvar-floquet-multiplier
:::

The exponents are fixed only up to multiples of $2\pi i/T$, but their real parts $\frac1T \ln |\rho|$ are fixed. The eigenvalues of the matrix $B$ of @thm:lvar-floquet are exponents, since $e^{TB} = M$. By @eq:lvar-det-m the product of the multipliers is $\exp \int_0^T \operatorname{tr} A$, and the sum of the exponents is $\frac1T \int_0^T \operatorname{tr} A$ up to a multiple of $2\pi i/T$.

::: proposition prop:lvar-floquet-solution (Floquet solutions)
Let $\rho = e^{\mu T}$ be a multiplier with the eigenvector $\mathbf{v}$. The solution $\mathbf{x}(t) = \Phi(t)\mathbf{v}$ satisfies $\mathbf{x}(t + T) = \rho \, \mathbf{x}(t)$, and
$$ \mathbf{x}(t) = e^{\mu t} \mathbf{p}(t) $$
with a function $\mathbf{p}$ of period $T$. In particular, a multiplier $1$ gives a solution of period $T$, and a multiplier $-1$ gives a solution of period $2T$.
:::

::: proof
By @eq:lvar-shift, $\mathbf{x}(t + T) = \Phi(t) M \mathbf{v} = \rho \Phi(t)\mathbf{v} = \rho \, \mathbf{x}(t)$. Let $\mathbf{p}(t) = e^{-\mu t}\mathbf{x}(t)$. Then $\mathbf{p}(t + T) = e^{-\mu t} e^{-\mu T} \rho \, \mathbf{x}(t) = \mathbf{p}(t)$. For $\rho = -1$, $\mathbf{x}(t + 2T) = \mathbf{x}(t)$.
:::

::: lean prop:lvar-floquet-solution
:::

@fig:lvar-floquet shows a Floquet solution with a real multiplier $\rho > 1$: a periodic function times a growing exponential.

::: figure fig:lvar-floquet {fig=n4-lvar-floquet width=0.75}
The Floquet solution of $y'' + (-0.2 - \cos 2t) y = 0$ with $y(0) = 1$ and $y'(0) = 0.447$, an eigenvector of the monodromy matrix with the multiplier $\rho = 2.531$. The solid curve is $y(t)$ on $[0, 3\pi]$. The dashed curve is $p(t) = e^{-\mu t} y(t)$ with $\mu = \frac1\pi \ln 2.531 = 0.296$, which has the period $\pi$. The dotted lines mark the periods.
:::

## Stability from the multipliers

::: proposition prop:lvar-multiplier-stability (Stability from the multipliers) {lean="none: the proof needs the Jordan normal form of the monodromy matrix, which this library has not stated yet"}
For the $T$-periodic system @eq:lvar-homogeneous:

1. All solutions tend to $\mathbf{0}$ as $t \to \infty$ exactly when all multipliers have $|\rho| < 1$.
2. All solutions are bounded on $[0, \infty)$ exactly when all multipliers have $|\rho| \le 1$, and each multiplier with $|\rho| = 1$ has only Jordan blocks of size $1$.
3. If a multiplier has $|\rho| > 1$, then there is a solution with $\lVert \mathbf{x}(kT) \rVert = |\rho|^k \lVert \mathbf{x}(0) \rVert \to \infty$.
:::

::: proof
By the remark after @def:lvar-monodromy, a solution is bounded on $[0, \infty)$ or tends to $\mathbf{0}$ exactly when the sequence $M^k \boldsymbol{\xi}$ does. So all solutions are bounded, or all tend to $\mathbf{0}$, exactly when the powers $M^k$ are bounded, or tend to $0$. Write $M = S J S^{-1}$ (@cor:jor-complex). By @prop:jor-power the entries of $J_m(\rho)^k$ are $\binom{k}{j} \rho^{k-j}$ for $0 \le j < m$. These tend to $0$ for all $j$ when $|\rho| < 1$, which gives part 1 with part 2 of @cor:jor-stability. When $|\rho| = 1$ they stay bounded for $m = 1$, and the entry $k \rho^{k-1}$ is unbounded for $m \ge 2$. When $|\rho| > 1$ the diagonal entries $\rho^k$ are unbounded. This gives part 2. For part 3 take the solution of @prop:lvar-floquet-solution, which has $\mathbf{x}(kT) = \rho^k \mathbf{x}(0)$.
:::

For a constant matrix $A$ the multipliers are $e^{T\lambda}$ for the eigenvalues $\lambda$ of $A$, and $|e^{T\lambda}| < 1$ exactly when $\operatorname{Re} \lambda < 0$. It is tempting to conclude that a periodic system is stable when each frozen matrix $A(t)$ has eigenvalues with negative real parts. The next example shows that this is false.

::: example ex:lvar-frozen (Stable frozen matrices, unstable system)
Let $c = \cos t$, $s = \sin t$ and
$$ A(t) = \begin{bmatrix} -1 + \frac32 c^2 & 1 - \frac32 cs \\ -1 - \frac32 cs & -1 + \frac32 s^2 \end{bmatrix} , $$
which has the period $\pi$. For each $t$, $\operatorname{tr} A(t) = -\frac12$ and $\det A(t) = \frac12$, so the eigenvalues of $A(t)$ are $\frac14(-1 \pm i\sqrt7)$, with the real part $-\frac14$. But a direct computation shows that
$$ \mathbf{x}_1(t) = e^{t/2} \begin{bmatrix} -\cos t \\ \sin t \end{bmatrix} , \qquad \mathbf{x}_2(t) = e^{-t} \begin{bmatrix} \sin t \\ \cos t \end{bmatrix} $$
are solutions. The first one grows. Since $\mathbf{x}_1(\pi) = -e^{\pi/2}\mathbf{x}_1(0)$ and $\mathbf{x}_2(\pi) = -e^{-\pi}\mathbf{x}_2(0)$, the multipliers are $-e^{\pi/2} = -4.810$ and $-e^{-\pi} = -0.043$. Their product is $e^{-\pi/2} = \exp \int_0^\pi \operatorname{tr} A$, as @eq:lvar-det-m says.
:::

So the multipliers must be computed from the whole period. In general this needs a numerical solution.

::: algorithm alg:lvar-monodromy (The monodromy matrix)
1. input: the matrix function $A$ of period $T$, the dimension $n$, the number of steps $N$
2. set $X = I$ and $h = T/N$
3. for $k = 0, 1, \dots, N - 1$: do one step of the classical Runge-Kutta method for $X' = A(t)X$ from $t = kh$
4. return $X$, an approximation of $M = \Phi(T, 0)$
:::

The function `Monodromy` of the package `floquet`, in `examples/N4/floquet/floquet.go`, applies the step of @alg:foe-rk4 to the matrix $X$:

```go file=examples/N4/floquet/floquet.go region=monodromy
x := make([][]float64, n)
for i := range x {
    x[i] = make([]float64, n)
    x[i][i] = 1
}
h := period / float64(steps)
for k := 0; k < steps; k++ {
    t := float64(k) * h
    k1 := mul(a(t), x)
    k2 := mul(a(t+h/2), add(x, h/2, k1))
    k3 := mul(a(t+h/2), add(x, h/2, k2))
    k4 := mul(a(t+h), add(x, h, k3))
    for i := range x {
        for j := range x[i] {
            x[i][j] += h / 6 * (k1[i][j] + 2*k2[i][j] + 2*k3[i][j] + k4[i][j])
        }
    }
}
return x
```

The error of the result is of order $h^4$ by @thm:dep-global-error. The tests of the package check the example above: with $2000$ steps the trace of the computed $M$ agrees with $-e^{\pi/2} - e^{-\pi}$ to $10^{-8}$, and its determinant with $e^{-\pi/2}$ to $10^{-10}$.

::: check chk:lvar-floquet
1. What are the monodromy matrix and the multipliers of $x' = (1 + \cos t) x$, of period $2\pi$?
2. A system of period $T$ in $\mathbb{R}^2$ has the multipliers $\frac12$ and $3$. Is the zero solution stable? Is there a solution that tends to $\mathbf{0}$?
3. Why is the trace of the monodromy matrix independent of the start time?
:::
