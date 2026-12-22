---
title: Elasticity
---

## The energy sees only the strain

By @ex:esy-elastic-coefficients the elastic energy density is $A \nabla u : \nabla u = 2\mu |e(u)|^2 + \lambda (\operatorname{div} u)^2$. It is $0$ for every antisymmetric matrix $\nabla u$. So the Legendre condition fails for every $\lambda$ and $\mu$, and it must fail: a small rotation of the body costs nothing (@fig:esy-shear). What about the matrices of rank $1$?

::: figure fig:esy-shear {fig=n11-esy-shear width=0.95}
A square under three linear displacements. (a) The shear $u(x) = (s x_2, 0)$ with $s = 0.5$. (b) The symmetric part of its gradient gives $u(x) = \frac s2 (x_2, x_1)$, which changes the lengths of the diagonals. (c) The antisymmetric part gives $u(x) = \frac s2 (x_2, -x_1)$, a rotation to the first order. The sum of (b) and (c) is (a).
:::

We have $|\operatorname{sym}(p \otimes q)|^2 = \frac12 |p|^2 |q|^2 + \frac12 (p \cdot q)^2$ and $\operatorname{tr}(p \otimes q) = p \cdot q$, and so
$$ A (p \otimes q) : (p \otimes q) = \mu \, |p|^2 |q|^2 + (\lambda + \mu) (p \cdot q)^2 . $$ {#eq:esy-lame-hadamard}
With $s = (p \cdot q)^2 / (|p|^2 |q|^2) \in [0, 1]$ the least value for $|p| = |q| = 1$ is at $s = 0$ or at $s = 1$. So the Legendre-Hadamard condition holds if and only if $\mu > 0$ and $\lambda + 2\mu > 0$, with the constant $a_0 = \min(\mu, \lambda + 2\mu)$. These two numbers have a meaning. Divided by the density of the material, they are the squares of the speeds of the two kinds of waves in the body, with a displacement across the direction of the wave and along it.

For constant $\lambda$ and $\mu$ the existence of solutions now follows from @cor:esy-existence. But a machine part consists of several materials, and then $\lambda$ and $\mu$ jump. Neither @cor:esy-existence nor Gårding's inequality applies. The energy bounds the strain, and we need a bound of the gradient by the strain.

## Korn's inequality

::: theorem thm:esy-korn (Korn's inequality)
Let $U \subset \mathbb{R}^n$ be open. Then for all $u \in H_0^1(U; \mathbb{R}^n)$
$$ \int_U |\nabla u|^2 \, dx \le 2 \int_U |e(u)|^2 \, dx . $$ {#eq:esy-korn}
Equality holds if and only if $\operatorname{div} u = 0$.
:::

::: proof
Let first $u \in C_c^\infty(U; \mathbb{R}^n)$. By @eq:esy-strain
$$ |e(u)|^2 = \tfrac14 \sum_{i,j} ( \partial_i u^j + \partial_j u^i )^2 = \tfrac12 |\nabla u|^2 + \tfrac12 \sum_{i,j} \partial_i u^j \, \partial_j u^i . $$
In the last sum we integrate by parts two times, and the derivatives change places:
$$ \int_U \partial_i u^j \, \partial_j u^i \, dx = - \int_U u^j \, \partial_i \partial_j u^i \, dx = \int_U \partial_j u^j \, \partial_i u^i \, dx . $$
The sum over $i$ and $j$ of the right side is $\int (\operatorname{div} u)^2 \, dx$. So
$$ \int_U |e(u)|^2 \, dx = \tfrac12 \int_U |\nabla u|^2 \, dx + \tfrac12 \int_U (\operatorname{div} u)^2 \, dx . $$ {#eq:esy-korn-identity}
Both sides are continuous in the norm of $H^1$. So the identity holds for all $u \in H_0^1(U; \mathbb{R}^n)$, and it contains both claims.
:::

This is **Korn's inequality** for zero boundary values. At one point $\nabla u$ can be large while $e(u) = 0$. The integral over the body excludes this, because the body cannot rotate if its boundary is held. The constant $2$ is the best one (@exr:esy-korn-sharp).

::: corollary cor:esy-elasticity (The clamped body)
Let $U \subset \mathbb{R}^n$ be bounded with the diameter $d$. Let $\lambda$ and $\mu$ be bounded measurable functions on $U$ with $2\mu \ge m_0$ and $2\mu + n\lambda \ge m_0$ for a constant $m_0 > 0$. Then for each $f \in L^2(U; \mathbb{R}^n)$ there is exactly one displacement $u \in H_0^1(U; \mathbb{R}^n)$ with
$$ \int_U \big( 2\mu \, e(u) : e(\varphi) + \lambda \operatorname{div} u \, \operatorname{div} \varphi \big) \, dx = \int_U f \cdot \varphi \, dx \qquad \text{for all } \varphi \in H_0^1(U; \mathbb{R}^n) , $$ {#eq:esy-elastic-weak}
and $\lVert \nabla u \rVert \le \frac{2d}{\pi m_0} \lVert f \rVert$. It is the only minimizer of $\int_U \big( \mu |e(v)|^2 + \frac\lambda2 (\operatorname{div} v)^2 - f \cdot v \big) \, dx$ over $v \in H_0^1(U; \mathbb{R}^n)$.
:::

::: proof
For a symmetric matrix $e$ the inequality of Cauchy and Schwarz gives $(\operatorname{tr} e)^2 \le n |e|^2$. So $2\mu |e|^2 + \lambda (\operatorname{tr} e)^2$ is at least $2\mu |e|^2$ if $\lambda \ge 0$, and at least $(2\mu + n\lambda) |e|^2$ if $\lambda < 0$. In both cases it is at least $m_0 |e|^2$. Let $a(u, \varphi)$ be the left side of @eq:esy-elastic-weak. By @thm:esy-korn
$$ a(u, u) \ge m_0 \int_U |e(u)|^2 \, dx \ge \frac{m_0}{2} \, \lVert \nabla u \rVert^2 . $$
With $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$ (@prop:psv-poincare) the form is coercive, and @thm:hilb-lax-milgram gives $u$. Test with $u$ for the bound. The form is symmetric. For $v = u + w$ the energy is the energy of $u$ plus $\frac12 a(w, w)$, and this is positive for $w \ne 0$.
:::

Which conditions on $\lambda$ and $\mu$ are natural? The Legendre-Hadamard condition allows $\lambda > -2\mu$, and the corollary needs $\lambda > -\frac2n \mu$. Between the two, a clamped body with constant $\lambda$ and $\mu$ is stable, but a free piece of it is not. The energy density is negative for $u(x) = x$.

## A bar under tension

::: example ex:esy-bar (A body pulled at one end)
A bar $0 < x_1 < \ell$ has any cross section in the variables $x_2$, $x_3$. It is held at $x_1 = 0$, so that its points can slide in this plane, and it is pulled at $x_1 = \ell$ with the force $T$ per unit area. No force acts on the other sides. We try $u = (\varepsilon x_1, -\nu \varepsilon x_2, -\nu \varepsilon x_3)$: the bar gets longer by the factor $1 + \varepsilon$ and thinner by the factor $1 - \nu\varepsilon$.

The strain is $\varepsilon \operatorname{diag}(1, -\nu, -\nu)$, and the stress is constant and diagonal, so $\operatorname{div} \sigma = 0$. The sides are free if $\sigma_{22} = \sigma_{33} = 0$, that is $\lambda (1 - 2\nu) = 2\mu\nu$. So
$$ \nu = \frac{\lambda}{2 (\lambda + \mu)} , \qquad T = \sigma_{11} = E \varepsilon , \quad E = \lambda (1 - 2\nu) + 2\mu = \frac{\mu (3\lambda + 2\mu)}{\lambda + \mu} . $$ {#eq:esy-young}
The number $E$ is *Young's modulus*, and $\nu$ is *Poisson's ratio*. They can be measured with this experiment, and then $\lambda$ and $\mu$ are known.

For a steel with $\lambda = 121$ GPa and $\mu = 81$ GPa we get $\nu = 0.2995$ and $E = 210.5$ GPa. A pull of $0.1$ GPa, which is the weight of about one ton on each square centimeter, makes a bar of $1$ m longer by $0.1 / 210.5$ m, which is $0.475$ mm. A bar $1$ cm thick becomes thinner by $1.4$ millionths of a meter.
:::

The conditions of the corollary for $n = 3$ are $\mu > 0$ and $3\lambda + 2\mu > 0$. They hold if and only if $E > 0$ and $-1 < \nu < \frac12$. For $\nu \to \frac12$ we have $\lambda \to \infty$, and in the limit the body keeps its volume, as rubber almost does.

The bar in the example is not clamped on its whole boundary. For such problems Korn's inequality must hold without zero boundary values, and then it needs another form.

::: remark rem:esy-korn-second (Korn's inequality without boundary values)
Let $U$ be a bounded and connected Lipschitz domain. There is a constant $C$ that depends only on $U$ such that for all $u \in H^1(U; \mathbb{R}^n)$
$$ \int_U |\nabla u - W|^2 \, dx \le C \int_U |e(u)|^2 \, dx , $$ {#eq:esy-korn-second}
where $W$ is the antisymmetric part of the mean value of $\nabla u$ over $U$. So a body with a small strain moves almost like a rigid body: a shift and the rotation $W$. The proof is harder than the one above, and we do not give it. Nitsche has a short one [@nitsche1981], and the survey of Horgan [@horgan1995] has applications and values of $C$. If $u = 0$ on a part of $\partial U$ with positive area, then @eq:esy-korn-second and the compactness of $H^1(U) \to L^2(U)$ give a bound without $W$. So a body that is held at one end only, as in @fig:esy-opening, has exactly one displacement.
:::

::: check chk:esy-elasticity
1. Compute both sides of @eq:esy-korn-identity for $u = \nabla \psi$ with $\psi \in C_c^\infty(U)$. How large is $\int |\nabla u|^2 / \int |e(u)|^2$?
2. Let $u(x) = Wx$ with an antisymmetric matrix $W \ne 0$. Which hypothesis of @thm:esy-korn fails?
3. Compute $\nu$ and $E$ for $\lambda = \mu$ and for $\lambda = 0$.
4. Which bound on $\lambda$ does @cor:esy-elasticity need for $n = 2$?
:::
