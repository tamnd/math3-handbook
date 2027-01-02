---
title: Exercises
---

::: exercise exr:mmon-rank-one {level=1}
Compute the Loewner matrices $L_f(\lambda_1, \dots, \lambda_n)$ of the following two functions, and show that each has rank one.

1. $f(t) = -1/t$ on $(0, \infty)$.
2. $f(t) = t/(1 + t)$ on $(-1, \infty)$.

Use @thm:mmon-loewner-matrix to prove a second time that both functions are operator monotone. Then compute $L_f(1, 2)$ for $f(t) = 1/t$, and explain from its entries why $1/t$ is not monotone of order $1$.
:::

::: exercise exr:mmon-log-integral {level=1}
Use the first formula of @eq:mmon-log-integral and @lem:mmon-integral to prove that $\log t$ is operator monotone and operator concave on $(0, \infty)$. Deduce that $\log(1 + t)$ is operator monotone on $(-1, \infty)$, and that $-\log t$ is operator convex on $(0, \infty)$.
:::

::: exercise exr:mmon-loewner-form {level=1}
Let
$$ f(t) = \frac{9t(1 + t)}{2(1 + 2t)(2 + t)} \qquad (t > 0) . $$

1. Prove that $f = \tfrac12 g_{1/3} + \tfrac12 g_{2/3}$, where $g_\lambda(t) = t/(\lambda + (1 - \lambda)t)$ as in @sec:mmon-compact.
2. Deduce that $f \in \mathcal{K}$, and give an integrator $\alpha$ for $f$ in @eq:mmon-loewner.
3. Compute $f(3)$ and the limit of $f(t)$ as $t \to \infty$, and check that $f(3)$ lies in the band @eq:mmon-band.
:::

::: exercise exr:mmon-root-derivative {level=1}
Let $f(t) = \sqrt t$ on $(0, \infty)$.

1. Let $A = \operatorname{diag}(1, 4)$ and $H = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Compute $Df(A)[H]$ with @thm:mmon-daleckii-krein.
2. Let $A \in M_n$ be positive definite, let $H \in H_n$, and put $X = Df(A)[H]$. Prove that $A^{1/2}X + XA^{1/2} = H$.
3. Check part 2 for the matrices of part 1.
:::

::: exercise exr:mmon-exp {level=2}
Prove that $e^t$ is not monotone of order $2$ on any interval $J$ with more than one point. Use @cor:mmon-order-two, write $x - y = d$, and use the inequality $\sinh u > u$ for $u > 0$.
:::

::: exercise exr:mmon-affine {level=2}
Let $f : \mathbb{R} \to \mathbb{R}$ be operator monotone on $\mathbb{R}$. Prove that $f(t) = a + bt$ with real numbers $a$ and $b \ge 0$. Use part 1 of @thm:mmon-concave on each interval $(c, \infty)$, and apply the same argument to $-f(-t)$.
:::

::: exercise exr:mmon-power-large {level=2}
Let $r > 1$.

1. Use @thm:mmon-concave to prove that $t^r$ is not operator monotone on $(0, \infty)$.
2. Prove the stronger fact that $t^r$ is not monotone of order $2$ on $(0, \infty)$. Use @cor:mmon-order-two with the points $1$ and $y$, and let $y \to 0$.
3. For $r = 2$, compute $\det L_f(1, y)$ in closed form.
:::

::: exercise exr:mmon-block-convex {level=2}
Let $A, B \in H_n$, let $0 \le s \le 1$, and put $C = (1 - s)A + sB$.

1. Prove that $\begin{pmatrix} I & A \\ A & A^2 \end{pmatrix} \succeq 0$. If $A$ is positive definite, prove also that $\begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix} \succeq 0$. Use part 1 of @thm:psdm-block.
2. Take the combination of these block matrices for $A$ and $B$ with the weights $1 - s$ and $s$. Deduce that $C^2 \preceq (1 - s)A^2 + sB^2$, and that $C^{-1} \preceq (1 - s)A^{-1} + sB^{-1}$ when $A$ and $B$ are positive definite.
3. Explain how part 2 gives parts 4 and 5 of @prop:mmon-examples. Which of the two block matrices needs an invertible matrix in a corner?
:::

::: exercise exr:mmon-dual {level=2}
For $f \in \mathcal{K}$ put $f^*(t) = 1/f(1/t)$ for $t > 0$.

1. Prove that $f^* \in \mathcal{K}$ and $f^{**} = f$.
2. Compute $g_\lambda^*$ for $0 \le \lambda \le 1$ and $(\sqrt t)^*$.
3. Let $h(t) = t/f(t)$. Prove that $h^*(t) = t/f^*(t)$.
4. Let $A, B \in M_n$ be positive definite. Prove that $A \mathbin{\sigma_{f^*}} B = (A^{-1} \mathbin{\sigma_f} B^{-1})^{-1}$.
:::

::: exercise exr:mmon-means-order {level=2}
Let $A, B \in M_n$ be positive definite.

1. Prove that $A \mathbin{\sigma_{g_{1/2}}} B = 2(A : B)$, with the parallel sum of @def:psdm-parallel-sum.
2. Deduce @eq:psdm-means from part 5 of @prop:mmon-means.
3. Let $f \in \mathcal{K}$ and $c = f'(1)$. Use @lem:mmon-quotient to prove that $0 \le c \le 1$ and $f(t) \le (1 - c) + ct$ for all $t > 0$. Deduce that $A \mathbin{\sigma_f} B \preceq (1 - c)A + cB$.
4. Compute $c$ for $f = \sqrt t$ and for $f = g_\lambda$.
:::

::: exercise exr:mmon-lean-log {level=2 lean=true}
Prove in Lean, with Mathlib, that the matrix logarithm keeps the Loewner order: if $A \in M_n$ is positive definite and $A \preceq B$, then $\log A \preceq \log B$. In Mathlib the logarithm of a matrix is `CFC.log`, from the continuous functional calculus, and the Loewner order is the order `≤` on matrices in the scope `MatrixOrder`.
:::

::: exercise exr:mmon-power-convex {level=3}
Prove that $t^r$ is operator convex on $(0, \infty)$ for $1 \le r \le 2$ and for $-1 \le r \le 0$.

1. For $1 < r < 2$, put $q = r - 1$, multiply @eq:mmon-powers for $t^q$ by $t$, and use $t^2/(t + s) = t - s + s^2/(t + s)$.
2. For $-1 < r < 0$, put $q = 1 + r$ and divide @eq:mmon-powers for $t^q$ by $t$.
3. Treat the cases $r = -1, 0, 1, 2$.
:::

::: exercise exr:mmon-cube-not-convex {level=3}
Let
$$ A = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} , \qquad B = \begin{pmatrix} 1 & -1 \\ -1 & 3 \end{pmatrix} . $$

1. Prove that $A$ and $B$ are positive definite, and compute $M = \tfrac12(A^3 + B^3) - \bigl(\tfrac12(A + B)\bigr)^3$.
2. Deduce that $t^3$ is not convex of order $2$ on $(0, \infty)$.
3. Compute $\tfrac12(A^2 + B^2) - \bigl(\tfrac12(A + B)\bigr)^2$, and compare it with the proof of part 4 of @prop:mmon-examples.
4. Prove that no such pair exists with $AB = BA$. Use @thm:spec-commuting.
:::

::: exercise exr:mmon-norm-bound {level=3}
For $X \in M_n$ let $\lVert X \rVert$ be the operator norm, the largest value of $\lVert Xx \rVert$ over the unit vectors $x$. Let $f : [0, \infty) \to \mathbb{R}$ be operator monotone on $[0, \infty)$, and let $A, B \in M_n$ be positive semidefinite.

1. Let $X \in H_n$. Prove that $\lVert X \rVert = \max_i \lvert \lambda_i(X) \rvert$, and that $-cI \preceq X \preceq cI$ gives $\lVert X \rVert \le c$.
2. Let $\varphi$ be concave on an interval, and let $x < y$ and $h > 0$ with $x, y + h$ in the interval. Prove that $\varphi(y + h) - \varphi(y) \le \varphi(x + h) - \varphi(x)$.
3. Prove that $f(b + \varepsilon) - f(b) \le f(\varepsilon) - f(0)$ for all $b, \varepsilon \ge 0$.
4. Prove that $\lVert f(A) - f(B) \rVert \le f(\lVert A - B \rVert) - f(0)$.
5. Deduce that $\lVert A^{1/2} - B^{1/2} \rVert \le \lVert A - B \rVert^{1/2}$ and $\lVert \log(I + A) - \log(I + B) \rVert \le \log(1 + \lVert A - B \rVert)$.
:::

::: exercise exr:mmon-gap {level=3}
Let $f(t) = t + t^3$.

1. Prove that $\det L_f(x, y) = (x - y)^2(1 - x^2 - 4xy - y^2)$ for all real $x$ and $y$.
2. Let $a > 0$. Prove that $f$ is monotone of order $2$ on $(-a, a)$ if and only if $a \le 1/\sqrt6$.
3. Let $h > 0$ and $v = (1, -2, 1)$. Compute $L = L_f(-h, 0, h)$ and $Lv$, and show that $v^{\mathsf T}Lv = 0$ but $Lv \ne 0$. Deduce that $L$ is not positive semidefinite.
4. Deduce that $f$ is monotone of order $2$ but not of order $3$ on $(-a, a)$ for $0 < a \le 1/\sqrt6$. Then use part 4 of @lem:mmon-rules to find such a function on every bounded open interval.
:::

::: exercise exr:mmon-unique {level=3}
Let $\alpha$ and $\beta$ be nondecreasing on $[0, 1]$ with $\alpha(0) = \beta(0) = 0$ and $\alpha(1) = \beta(1) = 1$. Suppose that $\int_0^1 g_\lambda(t) \, d\alpha(\lambda) = \int_0^1 g_\lambda(t) \, d\beta(\lambda)$ for all $t > 0$.

1. For $\lvert u \rvert < 1$ put $t = 1/(1 + u)$. Prove that $g_\lambda(t) = 1/(1 + \lambda u)$ for $0 \le \lambda \le 1$.
2. Prove that $\int_0^1 \lambda^m \, d\alpha = \int_0^1 \lambda^m \, d\beta$ for all $m \ge 0$. Expand $1/(1 + \lambda u)$ in powers of $u$, integrate term by term, and use @cor:ps-uniqueness.
3. Deduce that $\int_0^1 h \, d\alpha = \int_0^1 h \, d\beta$ for every continuous $h$ on $[0, 1]$.
4. Let $0 \le \mu \le 1$. Prove that $g_\mu$ is an extreme point of $\mathcal{K}$. Suppose that $g_\mu = (1 - s)f_1 + sf_2$ with $f_1, f_2 \in \mathcal{K}$ and $0 < s < 1$, take integrators of $f_1$ and $f_2$ from @thm:mmon-loewner, and use $h(\lambda) = (\lambda - \mu)^2$.
:::

## Talk about it

- The square $t^2$ is operator convex but not monotone of order $2$, and the tangent is operator monotone on $(-\pi/2, \pi/2)$ but not concave. Explain to a friend why neither fact contradicts @thm:mmon-concave.
- The proof of Loewner's theorem in this chapter uses compactness, extreme points and the Krein-Milman theorem, and no complex analysis. The complex form @eq:mmon-pick gives a second route. Which parts of each proof do you find easier to remember, and why?
- @exr:mmon-unique shows that the integrator of a function in $\mathcal{K}$ is unique, in the sense of integrals of continuous functions. Discuss why uniqueness of $\alpha$ itself at every point fails, and what freedom remains.
- Small project: with `examples/A17/monotone`, compute the Loewner matrices of $t + t^3$ at many sets of three points in $(-a, a)$, and record the smallest eigenvalue. Compare the results with @exr:mmon-gap. Then search for pairs $0 \prec A \preceq B$ of size $2$ with $A^{3/2} \not\preceq B^{3/2}$.
