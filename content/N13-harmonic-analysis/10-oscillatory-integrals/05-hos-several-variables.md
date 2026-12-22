---
title: Several variables
---

## The phase with squares

In $\mathbb{R}^n$ the model phase is a sum of squares with signs. For $0 \le p \le n$ let
$$ Q(y) = y_1^2 + \dots + y_p^2 - y_{p+1}^2 - \dots - y_n^2 . $$ {#eq:hos-model}
The number $s = p - (n - p)$ is the *signature* of $Q$: the number of the plus signs minus the number of the minus signs.

::: lemma lem:hos-quadratic (The phase $Q$) {lean="none: new; Mathlib has the Gaussian integrals but not this expansion"}
Let $b$ be a Schwartz function on $\mathbb{R}^n$. Then there is a constant $C$ with
$$ \Big| \int e^{i\lambda Q(y)} \, b(y) \, dy - \Big( \frac\pi\lambda \Big)^{n/2} e^{i\pi s/4} \, b(0) \Big| \le C \lambda^{-n/2 - 1} \qquad (\lambda \ge 1) . $$ {#eq:hos-quadratic}
If $b$ runs through a set of functions in $C_c^\infty(\mathbb{R}^n)$ whose supports lie in one ball and whose derivatives of each order have a common bound, then one constant $C$ holds for all of them.
:::

::: proof
The proof has the steps of @lem:hos-quadratic-line. The integral of $e^{i\lambda Q(y) - |y|^2}$ is a product of $n$ integrals @eq:hos-gauss and their conjugates. So it is $(\frac\pi\lambda)^{n/2} \, e^{i\pi s/4} \, (1 + O(\frac1\lambda))$.

*A decomposition.* Let $f$ be a Schwartz function with $f(0) = 0$. We claim that $f = \sum_j y_j g_j$ with Schwartz functions $g_j$. We have
$$ f(y) = \int_0^1 \frac{d}{dt} f(ty) \, dt = \sum_{j=1}^n y_j \int_0^1 \partial_j f(ty) \, dt , \qquad f(y) = \sum_{j=1}^n y_j \, \frac{y_j \, f(y)}{|y|^2} \quad (y \ne 0) . $$
The first formula has smooth factors, but they decay slowly. The second is good away from $0$. So we take $\eta \in C_c^\infty(\mathbb{R}^n)$ with $\eta = 1$ near $0$, multiply the first formula by $\eta$ and the second by $1 - \eta$, and add.

*One step.* We apply this to $f(y) = b(y) - b(0) e^{-|y|^2}$. As $\partial_j Q = \pm 2 y_j$, integration by parts in the variable $y_j$ gives
$$ \int e^{i\lambda Q} \, y_j \, g_j \, dy = \mp \frac{1}{2i\lambda} \int e^{i\lambda Q} \, \partial_j g_j \, dy . $$ {#eq:hos-step}
So the integral of $e^{i\lambda Q} b$ is the main term with an error $O(\lambda^{-n/2-1})$, plus $\frac1\lambda$ times integrals of the same kind with the Schwartz functions $\partial_j g_j$. It remains to show that each integral of this kind is $O(\lambda^{-n/2})$. We repeat the step with $\partial_j g_j$ in place of $b$, in all $N$ times with $N \ge \frac n2$. The Gaussian terms have the orders $\lambda^{-n/2}, \lambda^{-n/2 - 1}, \dots$, and the last integrals have the factor $\lambda^{-N}$ and are bounded by the $L^1$ norms of their amplitudes. This proves @eq:hos-quadratic.

*Uniform constants.* The functions $g_j$ depend linearly on $b$. Their derivatives, multiplied by powers of $1 + |y|$, are bounded by finitely many derivatives of $b$ and the radius of the ball. The same holds after each step. So the constant depends only on common bounds for finitely many derivatives and on the ball.
:::

## The lemma of Morse

A critical point $x_0$ of $\varphi$ is *nondegenerate* if the Hessian $D^2 \varphi(x_0)$ is invertible. The signature $\operatorname{sgn} H$ of an invertible symmetric matrix $H$ is the number of its positive eigenvalues minus the number of its negative ones. Near a nondegenerate critical point a change of variables turns $\varphi$ into the model. In the next section the phase depends on a direction, so we need this with parameters.

::: lemma lem:hos-morse (Lemma of Morse with parameters) {lean="none: new; Mathlib has no lemma of Morse"}
Let $\varphi(x, z)$ be real and smooth near $(x_0, z_0) \in \mathbb{R}^n \times \mathbb{R}^m$, with $\nabla_x \varphi(x_0, z_0) = 0$ and an invertible Hessian $H = D_x^2 \varphi(x_0, z_0)$. Then there are open balls $V \ni x_0$ and $Z \ni z_0$ and smooth maps $x_c \colon Z \to V$ and $y \colon V \times Z \to \mathbb{R}^n$ with the following properties for each $z \in Z$.

1. The point $x_c(z)$ is the only critical point of $\varphi(\cdot, z)$ in $V$, and $x_c(z_0) = x_0$.
2. The map $y(\cdot, z)$ is one-to-one on $V$, and its inverse is smooth in both variables on the open set $\{(y(x, z), z) : x \in V, z \in Z\}$.
3. With the signs of $H$ in @eq:hos-model, $\varphi(x, z) = \varphi(x_c(z), z) + Q(y(x, z))$ for $x \in V$. In particular $y(x_c(z), z) = 0$.
4. At $x = x_c(z)$ we have $|{\det D_x y}| = 2^{-n/2} \, |{\det D_x^2 \varphi}|^{1/2}$.
:::

@exr:hos-morse is the proof, and its solution is complete. The main step is this. Taylor's formula gives $\varphi = \varphi(x_c) + (x - x_c) \cdot B (x - x_c)$ with a symmetric matrix $B(x, z)$ that is smooth. Let $B_0 = B(x_0, z_0) = \frac12 H$. For $B$ near $B_0$ the power series of the root gives a smooth matrix
$$ R = (B_0^{-1} B)^{1/2} = \sum_{k \ge 0} \binom{1/2}{k} (B_0^{-1} B - 1)^k , \qquad R^{\mathsf T} B_0 R = B . $$ {#eq:hos-root}
So $R (x - x_c)$ are coordinates in which $\varphi - \varphi(x_c)$ is the fixed quadratic form of $B_0$. One linear map turns this form into $Q$.

## The main term

::: theorem thm:hos-stationary-phase (Stationary phase in several variables) {lean="none: new; Mathlib has no method of stationary phase"}
1. Let $\varphi$ be real and smooth on an open set $U \subseteq \mathbb{R}^n$, and let $a \in C_c^\infty(U)$. Let $x_0$ be the only critical point of $\varphi$ in $\operatorname{supp} a$, with an invertible Hessian $H = D^2 \varphi(x_0)$. Then there is a constant $C$ with
$$ \Big| I(\lambda) - e^{i\lambda\varphi(x_0)} \, e^{i\pi \operatorname{sgn}(H)/4} \Big( \frac{2\pi}{\lambda} \Big)^{n/2} \frac{a(x_0)}{|{\det H}|^{1/2}} \Big| \le C \lambda^{-n/2 - 1} \qquad (\lambda \ge 1) . $$ {#eq:hos-stationary-phase}
2. Let $\varphi(x, z)$ be as in @lem:hos-morse. Then there are open balls $V \ni x_0$ and $Z \ni z_0$ such that for each $a \in C_c^\infty(V)$ one constant $C$ in @eq:hos-stationary-phase holds for all phases $\varphi(\cdot, z)$ with $z \in Z$ and their critical points $x_c(z)$. In particular, for all $z \in Z$ and $\lambda \ge 1$
$$ \Big| \int e^{i\lambda\varphi(x, z)} \, a(x) \, dx \Big| \le C \lambda^{-n/2} . $$ {#eq:hos-uniform}
:::

The sign in the phase factor goes with $e^{+i\lambda\varphi}$. For $e^{-i\lambda\varphi}$ the factor is $e^{-i\pi \operatorname{sgn}(H)/4}$. For $n = 1$ the signature is the number $s$ of @thm:hos-one-variable.

::: proof
*Part 2.* Let $V'$ and $Z'$ be the balls of @lem:hos-morse, and let $V$ and $Z$ be the balls with the same centers and half the radius. For $a \in C_c^\infty(V)$ and $z \in Z$ we put $y = y(x, z)$. With the inverse map $x(y, z)$
$$ \int e^{i\lambda\varphi(x, z)} \, a(x) \, dx = e^{i\lambda\varphi(x_c(z), z)} \int e^{i\lambda Q(y)} \, b_z(y) \, dy , \qquad b_z(y) = a(x(y, z)) \, |{\det D_y x(y, z)}| . $$
The function $b_z$ is in $C_c^\infty(\mathbb{R}^n)$, extended by $0$. The set of the points $(y(x, z), z)$ with $x \in \operatorname{supp} a$ and $z \in \bar Z$ is compact. So the supports of the $b_z$ lie in one ball, and the derivatives of each order in $y$ have a common bound for $z \in Z$. By @lem:hos-quadratic one constant holds for all $z$. The main term contains
$$ \Big( \frac\pi\lambda \Big)^{n/2} b_z(0) = \Big( \frac\pi\lambda \Big)^{n/2} \frac{a(x_c(z))}{|{\det D_x y(x_c(z), z)}|} = \Big( \frac{2\pi}{\lambda} \Big)^{n/2} \frac{a(x_c(z))}{|{\det D_x^2 \varphi(x_c(z), z)}|^{1/2}} $$
by part 4 of @lem:hos-morse. This proves part 2, because the main term is bounded by $C\lambda^{-n/2}$.

*Part 1.* We use part 2 with no parameter. Let $\eta \in C_c^\infty(V)$ be $1$ near $x_0$. The amplitude $\eta a$ gives the main term by part 2. The support of $(1 - \eta) a$ has no critical point, and @thm:hos-nonstationary with $N \ge \frac n2 + 1$ bounds its integral by $C\lambda^{-n/2-1}$.
:::

::: example ex:hos-product (Four critical points)
Let $\varphi(x, y) = \cos x + \cos y$ on $[0, 2\pi]^2$ with periodic boundary. The integral of $e^{i\lambda\varphi}$ is $(2\pi J_0(\lambda))^2$. The critical points are the maximum $(0, 0)$, the minimum $(\pi, \pi)$ and the two saddles $(0, \pi)$ and $(\pi, 0)$. The signatures are $-2$, $2$, $0$ and $0$, and $|{\det H}| = 1$. So the main term is
$$ \frac{2\pi}{\lambda} \big( e^{2i\lambda - i\pi/2} + e^{-2i\lambda + i\pi/2} + 2 \big) = \frac{8\pi}{\lambda} \cos^2\big( \lambda - \tfrac\pi4 \big) . $$
This is the square of the main term of $2\pi J_0(\lambda)$ in @eq:hos-bessel.
:::

::: remark rem:hos-series (The full series)
The proof of @lem:hos-quadratic gives more if we do not stop. In part 1 of the theorem there are numbers $c_0, c_1, \dots$ such that for each $N$
$$ I(\lambda) = e^{i\lambda\varphi(x_0)} \, \lambda^{-n/2} \Big( \sum_{j=0}^{N-1} c_j \lambda^{-j} + O(\lambda^{-N}) \Big) \qquad (\lambda \ge 1) . $$ {#eq:hos-series}
The number $c_j$ depends linearly on the derivatives of $a$ at $x_0$ up to order $2j$, with factors that come from the derivatives of $\varphi$ [@hormander1983, Theorem 7.7.5]. For the phase $Q$ it is the coefficient of $\lambda^{-n/2-j}$ in
$$ \Big( \frac\pi\lambda \Big)^{n/2} e^{i\pi s/4} \sum_{j \ge 0} \frac{1}{j!} \Big( \frac{i}{4\lambda} \Big)^j (\mathcal{L}^j b)(0) , \qquad \mathcal{L} = \sum_{k \le p} \partial_k^2 - \sum_{k > p} \partial_k^2 . $$
We do not use this series.
:::

If the Hessian is not invertible, the order can be larger. For $\varphi(x) = x_1^2 + x_2^4$ the integral is a product, and it has the order $\lambda^{-1/2 - 1/4}$ in place of $\lambda^{-1}$.

::: check chk:hos-several-variables
1. Compute the main term for $\varphi(x) = |x|^2$ on $\mathbb{R}^n$ and for $\varphi(x) = -|x|^2$.
2. In @eq:hos-root check that $R^{\mathsf T} B_0 = B_0 R$. How does $R^{\mathsf T} B_0 R = B$ follow?
3. In part 2 of the theorem, why does the constant not depend on $z$, although $x_c(z)$ moves?
:::
