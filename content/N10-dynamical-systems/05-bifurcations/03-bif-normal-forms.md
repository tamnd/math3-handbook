---
title: Normal forms
---

The test of @thm:bif-saddle-node used only $f_{xx}$ and $f_\mu$ at one point. The other Taylor coefficients do not change the picture: two fixed points meet and disappear. This section makes that precise. Two families with the same picture are called equivalent, and a simple family that represents all families with a given bifurcation is its normal form. The main tool is Poincaré's method: a polynomial change of variables removes every term of the Taylor expansion that is not resonant.

## Equivalent families

::: definition def:bif-normal-form (Equivalent families, normal form)
Let $f(x, \mu)$ and $g(y, \nu)$ be two families of maps on $\mathbb{R}^n$, near $(0, 0)$. They are **locally topologically equivalent** if there are a homeomorphism $\nu = \varphi(\mu)$ of neighbourhoods of $0$ in $\mathbb{R}$ with $\varphi(0) = 0$, and homeomorphisms $h_\mu$ of neighbourhoods of $0$ in $\mathbb{R}^n$, continuous in $\mu$, with
$$ h_\mu \circ f_\mu = g_{\varphi(\mu)} \circ h_\mu $$
wherever both sides are defined. For families of flows, $h_\mu$ is asked to map the orbits of $f_\mu$ onto the orbits of $g_{\varphi(\mu)}$ and to keep the direction of time. A **normal form of a bifurcation** is a polynomial family to which every family that satisfies the conditions of the bifurcation is locally topologically equivalent.
:::

For flows the definition allows a change of speed, as in topological equivalence of flows (@sec:sst-peixoto). This is needed: near a fold the time to pass the bottleneck depends on the family, but the orbits do not.

::: example ex:bif-straighten-fold (Straightening a fold)
The family $x' = \mu - x^2 + x^3$ has its equilibria on the curve $\mu = x^2 - x^3$. For $x < 1$ put $y = x\sqrt{1 - x}$, so that $y^2 = x^2 - x^3$. Then $x' = \mu - y^2$, and
$$ y' = \frac{dy}{dx} \, x' = k(y) \, (\mu - y^2) , \qquad \frac{dy}{dx} = \frac{2 - 3x}{2\sqrt{1 - x}} , $$
where $k(y) > 0$ for $x < \frac23$. The factor $k$ changes the speed but not the orbits or their direction. So for $x < \frac23$ the family is locally topologically equivalent to $y' = \mu - y^2$, with $\varphi(\mu) = \mu$ and $h_\mu(x) = x\sqrt{1 - x}$ for every $\mu$. The curve of equilibria becomes the parabola $\mu = y^2$ (@fig:bif-normal-form).
:::

::: figure fig:bif-normal-form {fig=n10-bif-normal-form panels=2 width=1.0}
(a) The equilibria of $x' = \mu - x^2 + x^3$ on the curve $\mu = x^2 - x^3$, attracting (accent) and repelling (dashed), with horizontal lines at the values of $x$ where $y = x\sqrt{1 - x}$ takes the values $-0.6, -0.4, \ldots, 0.2$. (b) The same picture in the variable $y$: the curve becomes the parabola $\mu = y^2$ of the normal form, and the lines are evenly spaced.
:::

The table lists the normal forms of the bifurcations of this chapter. For each, every family that passes the test of the bifurcation is locally topologically equivalent to one of the two signs [@kuznetsov2004, Chapters 3 and 4]. This chapter proves the parts that concern the fixed points and periodic orbits; the existence of the homeomorphisms $h_\mu$ we take from Kuznetsov.

| bifurcation | normal form | test |
|:--|:--|:--|
| fold of a flow | $x' = \nu \pm x^2$ | @prop:foe-saddle-node |
| fold of a map | $x \mapsto x + \nu \pm x^2$ | @thm:bif-saddle-node |
| transcritical | $x' = \nu x \pm x^2$ | @prop:bif-transcritical |
| pitchfork | $x' = \nu x \pm x^3$ | @exr:bif-pitchfork-theorem |
| Hopf | $r' = \nu r \pm r^3$, $\theta' = 1$ | @thm:bif-hopf |
| flip | $x \mapsto -(1 + \nu)x \pm x^3$ | @thm:bif-flip |
| Neimark-Sacker | $r \mapsto (1 + \nu) r \pm r^3$, $\theta \mapsto \theta + \theta_0$ (to this order) | @thm:bif-neimark-sacker |

## Removing terms

Let $f$ be a $C^{k+1}$ map near its fixed point $0$ in $\mathbb{R}^n$ with $A = Df(0)$, and expand
$$ f(x) = Ax + f_2(x) + f_3(x) + \cdots + f_k(x) + O(\lVert x \rVert^{k+1}) , $$
where $f_m$ is a homogeneous polynomial map of degree $m$. Try the change of variables $x = h(y) = y + h_m(y)$, with $h_m$ homogeneous of degree $m \ge 2$. It is invertible near $0$, with $h^{-1}(z) = z - h_m(z) + O(\lVert z \rVert^{2m - 1})$. In the new variable the map is $g = h^{-1} \circ f \circ h$. Compute it up to degree $m$. First, $f(h(y)) = Ay + A h_m(y) + f_2(y) + \cdots + f_m(y) + O(\lVert y \rVert^{m+1})$. A term $f_j(y + h_m(y))$ with $j \ge 2$ differs from $f_j(y)$ only in degrees $j - 1 + m \ge m + 1$. Then applying $h^{-1}$ subtracts $h_m(Ay) + O(\lVert y \rVert^{m+1})$. So
$$ g(y) = Ay + f_2(y) + \cdots + f_{m-1}(y) + \big( f_m(y) + A h_m(y) - h_m(Ay) \big) + O(\lVert y \rVert^{m+1}) . $$ {#eq:bif-homological}
The terms of degree less than $m$ are unchanged, and the term of degree $m$ changes by $L_A h_m = A h_m - h_m \circ A$. The equation $L_A h_m = -f_m$ is the **homological equation**. If it has a solution, the term of degree $m$ disappears.

When $A$ is diagonal, $L_A$ is easy to compute on monomials. Let $\lambda_1, \ldots, \lambda_n$ be the eigenvalues, $e_i$ the basis vectors, and $y^\alpha = y_1^{\alpha_1} \cdots y_n^{\alpha_n}$ with $|\alpha| = \alpha_1 + \cdots + \alpha_n$. For $h_m(y) = y^\alpha e_i$,
$$ L_A (y^\alpha e_i) = \lambda_i y^\alpha e_i - (\lambda_1 y_1)^{\alpha_1} \cdots (\lambda_n y_n)^{\alpha_n} e_i = (\lambda_i - \lambda^\alpha) \, y^\alpha e_i , $$
with $\lambda^\alpha = \lambda_1^{\alpha_1} \cdots \lambda_n^{\alpha_n}$. So $L_A$ is diagonal in the basis of monomials, and it can remove the monomial $y^\alpha e_i$ unless $\lambda_i = \lambda^\alpha$. That is exactly a resonance in the sense of @def:hgr-resonance.

::: theorem thm:bif-normal-form (Poincaré's normal form)
Let $f$ be a $C^{k+1}$ map near its fixed point $0$ in $\mathbb{R}^n$, and let $A = Df(0)$ be diagonal, possibly over $\mathbb{C}$. There is a polynomial change of variables $x = y + h_2(y) + \cdots + h_k(y)$ after which
$$ g(y) = Ay + g_2(y) + \cdots + g_k(y) + O(\lVert y \rVert^{k+1}) , $$
where each $g_m$ is a sum of resonant monomials: monomials $y^\alpha e_i$ with $|\alpha| = m$ and $\lambda_i = \lambda^\alpha$. For a vector field $x' = f(x)$ the same holds with the resonance condition $\lambda_i = \alpha_1 \lambda_1 + \cdots + \alpha_n \lambda_n$.
:::

::: proof
Take $m = 2, 3, \ldots, k$ in turn. At step $m$ write the current term of degree $m$ as a sum of monomials $c_{\alpha, i} y^\alpha e_i$. For each non-resonant monomial put $-c_{\alpha, i}/(\lambda_i - \lambda^\alpha)$ times $y^\alpha e_i$ into $h_m$, and apply the change $y + h_m(y)$. By @eq:bif-homological the non-resonant monomials of degree $m$ disappear, the resonant ones stay, and the terms of lower degree do not change. The terms of higher degree change, but they are dealt with at later steps. For a vector field, the change $x = y + h_m(y)$ turns $x' = Ax + \cdots$ into
$$ y' = \big( I + Dh_m(y) \big)^{-1} f(y + h_m(y)) = Ay + \cdots + \big( f_m(y) + A h_m(y) - Dh_m(y) \, Ay \big) + O(\lVert y \rVert^{m+1}) , $$
and $Dh_m(y) Ay = \langle \alpha, \lambda \rangle y^\alpha e_i$ for $h_m = y^\alpha e_i$. The rest is the same.
:::

When $A$ has a pair of complex eigenvalues, one diagonalizes over $\mathbb{C}$ and works with $z$ and $\bar z$ as the two variables. The change can then be chosen to map conjugate points to conjugate points, so it comes from a real change of variables. For a family $f(x, \mu)$ the same steps work with coefficients depending on $\mu$, as long as the removed monomials stay away from resonance: $\lambda_i(\mu) - \lambda(\mu)^\alpha$ is then bounded away from $0$ for small $\mu$.

## Three examples

*A multiplier $1$ in one dimension.* Here $\lambda = 1$ and $\lambda^m = 1$ for every $m$, so every monomial is resonant and nothing can be removed. Indeed, the change $x = y + cy^2$ leaves $x \mapsto x + ax^2 + bx^3$ unchanged up to degree $3$ (@exr:bif-normal-form-cubic). What remains possible is to scale $x$ and to change the parameter, which brings a fold to $x \mapsto x + \nu \pm x^2$.

*A multiplier $-1$.* Here $\lambda^m = (-1)^m$, which equals $\lambda = -1$ for odd $m$ only. So the quadratic term can be removed and the cubic term cannot. For $f(x) = -x + ax^2 + bx^3 + O(x^4)$ the homological equation of degree $2$ is $(\lambda - \lambda^2)c = -2c = -a$, so $c = a/2$. The change $x = y + \frac a2 y^2$ gives
$$ g(y) = -y + (a^2 + b) \, y^3 + O(y^4) . $$ {#eq:bif-flip-normal}
The coefficient $a^2 + b$ returns in the flip theorem.

*A pair $\pm i\omega$ of a planar vector field.* In the complex variable $z = x + iy$ the linear part is $z' = i\omega z$, and the second variable $\bar z$ has the eigenvalue $-i\omega$. The monomial $z^p \bar z^q$ in the equation for $z$ is resonant when $i\omega = p \, i\omega - q \, i\omega$, that is $p = q + 1$. So the resonant monomials are $z|z|^2, z|z|^4, \ldots$, and all monomials of even degree can be removed. For a family whose eigenvalues are $\lambda(\mu) = \alpha(\mu) \pm i\omega(\mu)$ with $\alpha(0) = 0$, this gives
$$ z' = \lambda(\mu) z + c_1(\mu) \, z|z|^2 + O(|z|^5) . $$ {#eq:bif-hopf-normal}
Write $z = re^{i\theta}$. Then $r' + ir\theta' = e^{-i\theta} z'$, and the real and imaginary parts give
$$ r' = \alpha(\mu) r + a(\mu) r^3 + O(r^5) , \qquad \theta' = \omega(\mu) + b(\mu) r^2 + O(r^4) , $$ {#eq:bif-hopf-polar}
with $a = \operatorname{Re} c_1$ and $b = \operatorname{Im} c_1$. This is the polar form of @thm:lzn-hopf, and $a(0)$ decides the Hopf bifurcation.

::: check chk:bif-normal-forms
1. A map of the plane has the diagonal linear part with the eigenvalues $\frac12$ and $\frac14$. Which monomials of degree $2$ and $3$ are resonant?
2. Find the change $x = y + cy^2$ that removes the quadratic term of $x \mapsto -x + x^2$, and the cubic coefficient of the new map.
3. For a planar vector field with the eigenvalues $\pm i\omega$, is $z^2 \bar z$ resonant in the equation for $z$? Is $z^3$?
:::
