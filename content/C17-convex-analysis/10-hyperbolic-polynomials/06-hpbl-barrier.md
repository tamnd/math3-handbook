---
title: A barrier for the cone
---

Interior point methods for linear and semidefinite programs use the barriers $-\sum_i \log x_i$ (@def:ipm-log-barrier) and $-\log \det X$ (@prop:ipm-socp-barrier). Both have the form $-\log p$ for a hyperbolic polynomial $p$. This section shows that $-\log p$ is a good barrier for every hyperbolicity cone.

::: theorem thm:hpbl-barrier (The barrier of a hyperbolicity cone) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, and let $\varphi(x) = -\log p(x)$ on the open convex set $\Lambda_{++} = \Lambda_{++}(p, e)$.

1. $\varphi$ is convex and self-concordant (@def:ipm-self-concordant): for $x \in \Lambda_{++}$ and $h \in \mathbb{R}^n$,
$$ \big\lvert D^3 \varphi(x)[h, h, h] \big\rvert \le 2 \big( D^2 \varphi(x)[h, h] \big)^{3/2} . $$
2. $\varphi(t x) = \varphi(x) - m \log t$ for $t > 0$. Hence $\langle \nabla \varphi(x), x \rangle = -m$ and $\langle \nabla \varphi(x), h \rangle^2 \le m \, D^2 \varphi(x)[h, h]$.
3. If $x_k \in \Lambda_{++}$ and $x_k \to \bar x$ with $\bar x$ on the boundary of $\Lambda_+$, then $\varphi(x_k) \to +\infty$.
4. The Hessian $\nabla^2 \varphi(x)$ is positive definite for every $x \in \Lambda_{++}$ if and only if $\Lambda_+$ contains no line.
:::

::: proof
Fix $x \in \Lambda_{++}$ and $h \in \mathbb{R}^n$. By @thm:hpbl-garding, part 2, $p$ is hyperbolic in the direction $x$, with the same cones. Let $\mu_1, \dots, \mu_m$ be the eigenvalues of $h$ in the direction $x$, so $p(h - t x) = p(x) \prod_i (\mu_i - t)$. For $s \ne 0$, homogeneity gives
$$ p(x + s h) = s^m p\Big( h + \frac{x}{s} \Big) = p(x) \prod_{i=1}^m (1 + s \mu_i) , $$ {#eq:hpbl-line}
and both sides are polynomials in $s$, so this holds for $s = 0$ too. For small $\lvert s \rvert$ all factors are positive, and $\psi(s) = \varphi(x + s h) = \varphi(x) - \sum_i \log (1 + s \mu_i)$. Hence
$$ \psi'(0) = -\sum_i \mu_i , \qquad \psi''(0) = \sum_i \mu_i^2 , \qquad \psi'''(0) = -2 \sum_i \mu_i^3 . $$
These are $D \varphi(x)[h]$, $D^2 \varphi(x)[h, h]$ and $D^3 \varphi(x)[h, h, h]$.

(1) The function $\varphi$ is $C^\infty$, since $p > 0$ on $\Lambda_{++}$, and $\Lambda_{++}$ is open and convex by @thm:hpbl-garding. Since $\psi''(0) \ge 0$ for all $x$ and $h$, the Hessian is positive semidefinite, and $\varphi$ is convex (@prop:cvxf-hessian-test). Next,
$$ \Big\lvert \sum_i \mu_i^3 \Big\rvert \le \max_i \lvert \mu_i \rvert \sum_i \mu_i^2 \le \Big( \sum_i \mu_i^2 \Big)^{1/2} \sum_i \mu_i^2 = \Big( \sum_i \mu_i^2 \Big)^{3/2} . $$
This is the inequality at $s = 0$. At another $s$, apply it at the point $x + s h$.

(2) $p(t x) = t^m p(x)$ gives the formula for $\varphi(t x)$. Its derivative in $t$ at $t = 1$ is $\langle \nabla \varphi(x), x \rangle = -m$. By the Cauchy and Schwarz inequality, $(\sum_i \mu_i)^2 \le m \sum_i \mu_i^2$.

(3) On the boundary, $\lambda_m(\bar x) = 0$, so $p(\bar x) = 0$ by @eq:hpbl-factor. As $p$ is continuous and positive on $\Lambda_{++}$, $p(x_k) \to 0$ from above.

(4) $D^2 \varphi(x)[h, h] = 0$ exactly when all $\mu_i = 0$. By @rem:hpbl-lines, for the direction $x$, this happens exactly when $h \in \Lambda_+ \cap (-\Lambda_+)$, and $\Lambda_+ \cap (-\Lambda_+) \ne \{ 0 \}$ exactly when $\Lambda_+$ contains a line.
:::

By part 2, $\varphi$ is a logarithmically homogeneous barrier with parameter $m$, the degree of $p$; Chapter 11 studies such barriers. Güler proved these facts and showed that every homogeneous cone has a barrier of this form [@guler1997]. For $\mathbb{R}^n_+$ the parameter is $n$, for the Lorentz cone it is $2$ for every dimension, and for $\mathbb{S}^d_+$ it is $d$.

For $e_2$ on $\mathbb{R}^3$ at $x = \mathbf{1}$, we have $p(x) = 3$, $\nabla p(x) = (2, 2, 2)$ and $\nabla^2 p = J - I$, with $J$ the matrix of ones. So
$$ \nabla^2 \varphi(x) = \frac{\nabla p \, \nabla p^{\mathsf T}}{p^2} - \frac{\nabla^2 p}{p} = \frac{4 J}{9} - \frac{J - I}{3} = \frac{J}{9} + \frac{I}{3} , $$
with the eigenvalue $\frac23$ along $\mathbf{1}$ and $\frac13$ on the plane $\mathbf{1}^\perp$. For $h = (1, -1, 0)$, $e_2(h - t \mathbf{1}) = 3 t^2 - 1$, so $\mu = \pm 1/\sqrt3$ and $D^2 \varphi(x)[h, h] = \frac13 + \frac13 = \frac23$, which agrees with $h^{\mathsf T} \nabla^2 \varphi(x) h$.

## Hyperbolic programs

::: definition def:hpbl-program (Hyperbolic program) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$ on $\mathbb{R}^n$, of degree $m \ge 1$. Let $A : \mathbb{R}^n \to \mathbb{R}^k$ be linear, $b \in \mathbb{R}^k$ and $c \in \mathbb{R}^n$. The **hyperbolic program** of these data is
$$ \text{minimize } \langle c, x \rangle \quad \text{subject to } A x = b , \ x \in \Lambda_+(p, e) . $$
:::

By @thm:hpbl-garding the cone $\Lambda_+(p, e)$ is closed and convex, so a hyperbolic program is a conic program (@def:cprg-conic-program). With $p = x_1 \cdots x_n$ it is a linear program, and with $p = \det$ on $\mathbb{S}^d$ it is a semidefinite program (@def:ipm-sdp). A product $p(x) q(y)$ of hyperbolic polynomials in separate variables is hyperbolic in the direction $(e, f)$, and its cone is $\Lambda_+(p, e) \times \Lambda_+(q, f)$ (@exr:hpbl-product). So products of Lorentz forms give the second-order cone programs. Chapter 12 solves conic programs with such barriers, so its methods apply to every hyperbolic program.

::: check chk:hpbl-barrier
(a) For $p = x_1 \cdots x_n$, write @eq:hpbl-line and the numbers $\mu_i$. (b) Find $\langle \nabla \varphi(\mathbf{1}), \mathbf{1} \rangle$ for $e_2$ on $\mathbb{R}^3$ from the example, and compare with part 2.
:::
