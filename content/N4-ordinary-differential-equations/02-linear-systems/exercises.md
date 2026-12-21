---
title: Exercises
---

::: exercise exr:lsys-third-order {level=1}
Write $y''' + y = 0$ as a system $\mathbf{x}' = C\mathbf{x}$. Find the eigenvalues of $C$, and give a basis of the real solutions of the equation.
:::

::: exercise exr:lsys-exp-simple {level=1}
Compute $e^{tA}$ for
$$ A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{bmatrix} \quad \text{and} \quad A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix} , $$
and write down the solution of $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = (1, 1, 1)$ in each case.
:::

::: exercise exr:lsys-classify-five {level=1}
Classify the equilibrium $\mathbf{0}$ of $\mathbf{x}' = A\mathbf{x}$ by @thm:lsys-classification, and say whether it is stable:
$$ \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \quad \begin{bmatrix} 0 & -3 \\ 3 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & -5 \\ 1 & -3 \end{bmatrix}, \quad \begin{bmatrix} 2 & 3 \\ 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix} . $$
For each focus or center, give the direction of rotation.
:::

::: exercise exr:lsys-order-n-solve {level=1}
Solve $y'' - 3y' + 2y = 0$ with $y(0) = 1$, $y'(0) = 0$, and $y'' + 4y = 0$ with $y(0) = 0$, $y'(0) = 2$.
:::

::: exercise exr:lsys-putzer-compute {level=2}
Compute $e^{tA}$ by Putzer's method for
$$ A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix} , $$
with the eigenvalues in the order $1, 1, 2$. Check the result against the block structure of $A$.
:::

::: exercise exr:lsys-real-form {level=2}
Let $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$. Show that the eigenvalues are $1 \pm 2i$, find the real basis $(\mathbf{u}, \mathbf{w})$ of @prop:lsys-real-pair, and write $e^{tA}$ in closed form. Check your answer with @alg:lsys-expm2.
:::

::: exercise exr:lsys-steady {level=2}
Find the steady state of $x'' + x' + x = \cos \omega t$ as a function of $\omega$, in the form $a(\omega)\cos(\omega t - \varphi(\omega))$. At which $\omega$ is the amplitude largest, and what is the phase lag $\varphi$ at $\omega = 1$?
:::

::: exercise exr:lsys-laplace-tsin {level=2}
Show that $\mathcal{L}\{tf(t)\}(s) = -F'(s)$ for $f$ of exponential order, by differentiating under the integral sign, and use it to find $\mathcal{L}\{t\sin t\}$ and $\mathcal{L}\{t\cos t\}$.
:::

::: exercise exr:lsys-undetermined-solve {level=2}
Find the general solution of $y'' + 2y' + y = e^{-t}$ and of $y'' + y = t^2$.
:::

::: exercise exr:lsys-laplace-resonance {level=2}
Solve $y'' + y = \sin t$ with $y(0) = y'(0) = 0$ by the Laplace transform. Use @exr:lsys-laplace-tsin for the inverse transform of $1/(s^2 + 1)^2$.
:::

::: exercise exr:lsys-picard-series {level=3}
Prove the existence part of @thm:lsys-exp-solution in another way. Show that the Picard iterates $\mathbf{x}_0(t) = \mathbf{x}_0$, $\mathbf{x}_{k+1}(t) = \mathbf{x}_0 + \int_0^t A\mathbf{x}_k(s) \, ds$ are the partial sums $\sum_{j=0}^{k} \frac{t^j A^j}{j!}\mathbf{x}_0$, and conclude that they converge to $e^{tA}\mathbf{x}_0$, uniformly on each bounded interval.
:::

::: exercise exr:lsys-node-proof {level=3}
Complete the proof of the node case of @thm:lsys-classification. Let $\lambda_1 < \lambda_2 < 0$. Show that every orbit except the two halves of the line of $\mathbf{v}_1$ and the point $\mathbf{0}$ approaches $\mathbf{0}$ tangent to the line of $\mathbf{v}_2$. Show also that as $t \to -\infty$ an orbit off the line of $\mathbf{v}_2$ becomes parallel to $\mathbf{v}_1$.
:::

::: exercise exr:lsys-companion {level=3}
Prove that the characteristic polynomial $\det(xI - C)$ of the companion matrix @eq:lsys-companion is $p(x) = x^n + a_{n-1}x^{n-1} + \dots + a_0$. Show also that each eigenvalue of $C$ has only one independent eigenvector, and deduce that $C$ is diagonalizable exactly when $p$ has $n$ distinct roots.
:::

::: exercise exr:lsys-bounded {level=3}
Prove that all solutions of $\mathbf{x}' = A\mathbf{x}$ are bounded on $[0, \infty)$ if and only if two conditions hold. Each eigenvalue of $A$ has a real part $\le 0$, and each eigenvalue with real part $0$ has only Jordan blocks of size $1$.
:::

::: exercise exr:lsys-putzer-general {level=4 source=putzer1966}
Putzer's paper [@putzer1966] gives the method of @prop:lsys-putzer. Show that the function $r_k$ in it is the divided difference of $\lambda \mapsto e^{\lambda t}$ at the points $\lambda_1, \dots, \lambda_k$: for distinct points,
$$ r_k(t) = \sum_{j=1}^{k} \frac{e^{\lambda_j t}}{\prod_{i \le k, \, i \ne j}(\lambda_j - \lambda_i)} . $$
What happens when two points coincide?
:::

::: exercise exr:lsys-dubious {level=4 source=molervanloan2003}
The survey [@molervanloan2003] explains why the partial sums of the series are a poor way to compute $e^A$ in floating point. Take $A = \begin{bmatrix} -49 & 24 \\ -64 & 31 \end{bmatrix}$. Find its eigenvalues and $e^A$ exactly, estimate the size of the largest term $A^k/k!$ of the series, and explain how many correct digits a sum of the series in double precision can have. Then explain why scaling and squaring (@alg:expm) avoids the problem.
:::

::: exercise exr:lsys-atlas {level=2 compute=true}
Write a program that draws $25$ random $2 \times 2$ matrices with entries uniform in $[-2, 2]$, classifies each by @alg:lsys-classify, and marks it as a point in the trace-determinant plane with its type. Which types never appear in practice, and why?
:::

::: exercise exr:lsys-lean {level=2 lean=true}
In Lean with Mathlib, the exponential of a matrix is `NormedSpace.exp`. Prove that the exponential of the zero $2 \times 2$ matrix is the identity, and that the exponential of a diagonal matrix is the diagonal matrix of the exponentials, with `Matrix.exp_diagonal`. Then state the case $\operatorname{diag}(a, b)$ with `Real.exp`.
:::

::: lean exr:lsys-lean
:::
