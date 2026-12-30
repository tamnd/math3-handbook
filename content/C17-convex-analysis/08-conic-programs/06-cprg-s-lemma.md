---
title: The S-lemma and robust programs
---

On $[-1, 1]$ the function $f(x) = x + 2$ is positive. A certificate is a $\lambda \ge 0$ with $f(x) - \lambda (1 - x^2) \ge 0$ for all real $x$, since this gives $f \ge \lambda (1 - x^2) \ge 0$ on $[-1, 1]$. For $\lambda = 1$ the function is $x^2 + x + 1 = (x + \frac12)^2 + \frac34 > 0$. This section shows that such certificates exist for every pair of [[quadratic-form|quadratic]] functions with a strict point, convex or not.

A *quadratic function* on $\mathbb{R}^n$ is $f(x) = x^{\mathsf T} A x + 2 a^{\mathsf T} x + \alpha$ with $A \in \mathbb{S}^n$. It is $\ge 0$ on $\mathbb{R}^n$ if and only if
$$ M_f = \begin{pmatrix} A & a \\ a^{\mathsf T} & \alpha \end{pmatrix} \succeq 0 . $$ {#eq:cprg-homogenize}
Indeed $(x, 1)^{\mathsf T} M_f (x, 1) = f(x)$. Conversely, if $f \ge 0$, then $(x, s)^{\mathsf T} M_f (x, s) = s^2 f(x/s) \ge 0$ for $s \ne 0$, and the case $s = 0$ follows by continuity.

## The theorem of Dines

::: theorem thm:cprg-dines (Dines) {lean="none: Mathlib has no joint image of quadratic forms"}
For $A, B \in \mathbb{S}^n$ the set $W = \{ (x^{\mathsf T} A x, x^{\mathsf T} B x) : x \in \mathbb{R}^n \}$ is a convex cone.
:::

::: proof
Write $q(x) = (x^{\mathsf T} A x, x^{\mathsf T} B x)$. Since $q(t x) = t^2 q(x)$ and $q(0) = 0$, $W$ is a cone. For $n = 1$, $W$ is the ray of $(A, B)$, which is convex.

Let $n = 2$. For $x = (\cos \theta, \sin \theta)$ we have $\cos^2 \theta = \frac12 (1 + \cos 2 \theta)$, $\sin^2 \theta = \frac12 (1 - \cos 2 \theta)$ and $2 \cos \theta \sin \theta = \sin 2 \theta$. So $q(\cos \theta, \sin \theta) = T(\cos 2 \theta, \sin 2 \theta)$ for an affine map $T \colon \mathbb{R}^2 \to \mathbb{R}^2$. The image $E$ of the unit circle is therefore $T$ of a circle. Let $C = T(\mathbb{B})$, the image of the closed unit disc, a compact convex set. If $T$ is invertible, then $E$ is the boundary of $C$. If not, then $C$ is a segment or a point, and $E = C$, because $T$ maps the circle onto the image of the disc. Every $x \ne 0$ is $r (\cos \theta, \sin \theta)$, so $W = \{ t e : t \ge 0 , \ e \in E \}$.

We show $W = \{ t c : t \ge 0 , \ c \in C \}$, a convex set. Let $c \in C$, $c \ne 0$, and let $s \ge 1$ be the largest number with $s c \in C$. Then $s c$ is a boundary point of $C$, so $s c \in E$, and $c = s^{-1} (s c) \in W$.

For general $n$, let $w = q(x)$ and $w' = q(y)$. Let $Y$ be an $n \times 2$ matrix whose columns span a plane that contains $x$ and $y$. The forms $z \mapsto q(Y z)$ on $\mathbb{R}^2$ have the matrices $Y^{\mathsf T} A Y$ and $Y^{\mathsf T} B Y$. By the case $n = 2$ their image is convex, it contains $w$ and $w'$, and it lies in $W$.
:::

The cone $W$ need not be closed. For $q(x) = (x_1^2, 2 x_1 x_2)$ on $\mathbb{R}^2$, a point $(u, v)$ with $u > 0$ is $q(\sqrt u, v/(2 \sqrt u))$, and $x_1 = 0$ gives only $(0, 0)$. So $W = \{ (u, v) : u > 0 \} \cup \{ (0, 0) \}$ (@fig:cprg-dines).

::: figure fig:cprg-dines (The image of two quadratic forms) {fig=c17-cprg-dines}
(a) For $q(x) = (2 x_1^2 + x_2^2, \ 2 x_1 x_2 + \frac12 x_2^2)$ the unit circle goes to an ellipse $E$, and $W$ is the cone over it. (b) For $q(x) = (x_1^2, 2 x_1 x_2)$ the ellipse passes through $0$, and $W$ is the open half-plane $u > 0$ together with $0$.
:::

For three forms the image need not be convex (@exr:cprg-three-forms).

## The S-lemma

The **S-lemma** turns an implication between two quadratic inequalities into a certificate of the kind above.

::: theorem thm:cprg-s-lemma (S-lemma) {lean="none: Mathlib has no joint image of quadratic forms"}
Let $f$ and $g$ be quadratic functions on $\mathbb{R}^n$, and let $g(\bar x) > 0$ for some $\bar x$. Then $f(x) \ge 0$ for every $x$ with $g(x) \ge 0$ if and only if there is $\lambda \ge 0$ with $f(x) - \lambda g(x) \ge 0$ for all $x \in \mathbb{R}^n$.
:::

::: proof
If $f - \lambda g \ge 0$ and $g(x) \ge 0$, then $f(x) \ge \lambda g(x) \ge 0$. Conversely, assume the implication. Let $F(z) = z^{\mathsf T} M_f z$ and $G(z) = z^{\mathsf T} M_g z$ for $z = (x, s) \in \mathbb{R}^{n+1}$, with the matrices of @eq:cprg-homogenize.

First, $G(z) \ge 0$ implies $F(z) \ge 0$. For $s \ne 0$ this is the implication at $x/s$, since $G(z) = s^2 g(x/s)$ and $F(z) = s^2 f(x/s)$. Let $s = 0$, so $z = (x, 0)$ and $G(z) \ge 0$. Put $z_t = z + t (\bar x, 1)$. Then $G(z_t) = G(z) + 2 t b + t^2 g(\bar x)$ for a number $b$. Choose $t \to 0$ with $t \ne 0$ and $t b \ge 0$. Then $G(z_t) > 0$, the last entry of $z_t$ is $t \ne 0$, so $F(z_t) \ge 0$, and $F(z) = \lim F(z_t) \ge 0$.

So the convex cone $W = \{ (F(z), G(z)) \}$ of @thm:cprg-dines does not meet the convex set $U = \{ (u, v) : u < 0 , \ v \ge 0 \}$. By @prop:cvxs-disjoint-separation there is $(\mu, \nu) \ne 0$ with $\mu u + \nu v \le \mu F(z) + \nu G(z)$ for all $(u, v) \in U$ and all $z$. At $z = 0$ the right side is $0$. Since $U$ is a cone, the left side is $\le 0$ on $U$: $u = -1$, $v = 0$ gives $\mu \ge 0$, and $u \to 0$, $v = 1$ gives $\nu \le 0$. Letting $(u, v) \to 0$ in $U$ gives $\mu F + \nu G \ge 0$ on $\mathbb{R}^{n+1}$. If $\mu = 0$, then $\nu < 0$ and $G \le 0$ everywhere, against $G(\bar x, 1) = g(\bar x) > 0$. So $\mu > 0$. Put $\lambda = -\nu/\mu \ge 0$ and $s = 1$: then $f - \lambda g \ge 0$.
:::

For convex $f$ and concave $g$ the S-lemma follows from @thm:frdl-lagrange with the single constraint $-g(x) \le 0$. The point here is that neither function needs to be convex.

Here is a pair that is not convex. Let $f(x) = -x_1^2 + x_2^2 - 2 x_1 + 3$ and $g(x) = 1 - \lVert x \rVert^2$ on $\mathbb{R}^2$, with $g(0) = 1 > 0$. Then
$$ f(x) - 2 g(x) = x_1^2 + 3 x_2^2 - 2 x_1 + 1 = (x_1 - 1)^2 + 3 x_2^2 \ge 0 . $$
So $f \ge 0$ on the unit disc, with $\lambda = 2$, and $f(1, 0) = 0$.

With two constraints the S-lemma fails, even with a strict point. Let $g_1(x) = x_1^2 - x_2^2$, $g_2(x) = 2 x_1 x_2$ and $f(x) = 2 x_1 x_2 - 2 x_2^2 = 2 x_2 (x_1 - x_2)$. At $(2, 1)$ we have $g_1 = 3$ and $g_2 = 4$. If $g_1, g_2 \ge 0$, then $\lvert x_2 \rvert \le \lvert x_1 \rvert$ and $x_1 x_2 \ge 0$. So either $x_1 \ge x_2 \ge 0$ or $x_1 \le x_2 \le 0$, and in both cases $f(x) \ge 0$. But $f - \lambda_1 g_1 - \lambda_2 g_2$ has the matrix $\begin{pmatrix} -\lambda_1 & 1 - \lambda_2 \\ 1 - \lambda_2 & \lambda_1 - 2 \end{pmatrix}$. Its diagonal entries cannot both be $\ge 0$, so it is not $\succeq 0$ for any $\lambda_1, \lambda_2 \ge 0$.

## The trust region problem

Let $f(x) = x^{\mathsf T} A x + 2 a^{\mathsf T} x + \alpha$ with any $A \in \mathbb{S}^n$, and consider
$$ p = \min_{\lVert x \rVert \le 1} f(x) , \quad d = \max \Big\{ \gamma : \lambda \ge 0 , \begin{pmatrix} A + \lambda I & a \\ a^{\mathsf T} & \alpha - \lambda - \gamma \end{pmatrix} \succeq 0 \Big\} . $$ {#eq:cprg-trust-region}
This is the subproblem of a [[trust-region-method|trust region method]]. By @eq:cprg-homogenize, the matrix condition says $f - \gamma - \lambda (1 - \lVert x \rVert^2) \ge 0$ on $\mathbb{R}^n$. Then $f(x) \ge \gamma$ on the ball, so $d \le p$. The minimum $p$ is attained, as $f$ is continuous on a compact set. Apply @thm:cprg-s-lemma to $f - p$ and $g = 1 - \lVert x \rVert^2$, with $g(0) > 0$: there is $\lambda \ge 0$ that makes $(\lambda, p)$ feasible for $d$. So $d = p$, and both values are attained, although $f$ need not be convex. For the pair above, $p = f(1, 0) = 0$ and $(\lambda, \gamma) = (2, 0)$ is optimal for $d$, so $p = d = 0$.

## Robust linear programs

In a linear program the data may only be known up to an error. A **robust linear program** asks that each constraint hold for all data in a set:
$$ \min \{ c^{\mathsf T} x : a_i^{\mathsf T} x \le \beta_i \text{ for all } a_i \in U_i , \ i = 1, \dots, m \} . $$
An error in $\beta_i$ can be moved into $a_i$ with the extra variable $x_{n+1} = -1$.

::: proposition prop:cprg-robust-lp (Robust constraints with ellipsoids) {lean="none: Mathlib has no robust programs"}
Let $\bar a \in \mathbb{R}^n$, let $P$ be a real $n \times k$ matrix of any rank, and let $U = \{ \bar a + P u : \lVert u \rVert \le 1 \}$. Then $a^{\mathsf T} x \le \beta$ for all $a \in U$ if and only if
$$ \bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le \beta , \quad \text{that is} \quad (P^{\mathsf T} x, \beta - \bar a^{\mathsf T} x) \in \mathbb{L}^{k+1} . $$
So a robust linear program with such sets $U_i$ is a second-order program.
:::

::: proof
$\max_{\lVert u \rVert \le 1} (\bar a + P u)^{\mathsf T} x = \bar a^{\mathsf T} x + \max_{\lVert u \rVert \le 1} u^{\mathsf T} P^{\mathsf T} x = \bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert$, by the inequality of Cauchy and Schwarz, with equality at $u = P^{\mathsf T} x / \lVert P^{\mathsf T} x \rVert$ if $P^{\mathsf T} x \ne 0$.
:::

The set $U$ is an ellipsoid with interior points when $P$ has rank $n$, and a flat one otherwise (@fig:cprg-robust). If $U$ is unbounded, say $U = \{ \bar a + P u : u \in \mathbb{R}^k \}$, the supremum is $+\infty$ unless $P^{\mathsf T} x = 0$, and the robust constraint becomes $P^{\mathsf T} x = 0$ and $\bar a^{\mathsf T} x \le \beta$.

::: figure fig:cprg-robust (A robust constraint) {fig=c17-cprg-robust}
(a) The normals $a$ fill the ellipse $U$ around $\bar a = (1, 1)$ with $P = \operatorname{diag}(0.4, 0.2)$. (b) The lines $a^{\mathsf T} x = 1$ for some $a$ on the boundary of $U$, the nominal line $\bar a^{\mathsf T} x = 1$ dashed, and the shaded robust set $\bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le 1$ with its curved boundary.
:::

::: check chk:cprg-s-lemma
(a) For the pair $f = -x_1^2 + x_2^2 - 2 x_1 + 3$, $g = 1 - \lVert x \rVert^2$, show that $\lambda = 1$ is no certificate. (b) Find the robust form of $a^{\mathsf T} x \le 2$ for all $a$ with $\lVert a - (1, 0) \rVert \le 1$. (c) Compute $W$ of @thm:cprg-dines for $A = I$ and $B = 0$ in $\mathbb{R}^2$.
:::
