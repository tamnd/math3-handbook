---
title: Functions on a Riemann surface
---

A chart turns a function on a piece of a Riemann surface into a function on an open set of $\mathbb{C}$. A property that holomorphic transition maps keep can then be read in any chart. This section carries over holomorphic and meromorphic functions, the identity theorem and the maximum principle, and finds all meromorphic functions on $\mathbb{P}^1$ and on a torus.

## Holomorphic and meromorphic functions

::: definition def:rsurf-meromorphic (Holomorphic and meromorphic functions)
Let $X$ be a Riemann surface and $W \subseteq X$ an open set. A function $f \colon W \to \mathbb{C}$ is *holomorphic* if $f \circ \varphi^{-1}$ is holomorphic on $\varphi(U \cap W)$ for each chart $\varphi \colon U \to V$ of $X$. Let $P \subseteq X$ be a set without limit points in $X$. A **meromorphic function on a Riemann surface** $X$ is a holomorphic function $f$ on $X \setminus P$ such that $f \circ \varphi^{-1}$ has a pole at $\varphi(p)$ for each $p \in P$ and each chart $\varphi$ at $p$. The points of $P$ are the poles of $f$.
:::

::: lean def:rsurf-meromorphic
:::

It is enough to check the charts of one atlas. If $\psi$ is another chart, then $f \circ \psi^{-1} = (f \circ \varphi^{-1}) \circ (\varphi \circ \psi^{-1})$ near each point, and the transition map is holomorphic. For the same reason, a pole in one chart is a pole in every chart. A function $f$ is meromorphic exactly when each point has a chart in which $f$ is a [[meromorphic-function]] in the sense of N5 (@def:laur-meromorphic). A pole is a point where $|f(x)| \to \infty$ as $x \to p$, by @thm:laur-pole-order.

Let $f$ be meromorphic near $p$, and let $z$ be a chart centred at $p$. Then $f$ has a Laurent series $f = \sum_{n \ge m} c_n z^n$ near $p$, with $c_m \neq 0$ unless $f$ is $0$ near $p$. The order of $f$ at $p$ is
$$ \operatorname{ord}_p f = m , $$ {#eq:rsurf-order}
with $\operatorname{ord}_p 0 = \infty$. If $m > 0$, then $f$ has a zero of order $m$ at $p$ (@def:cif-order-of-zero). If $m < 0$, it has a pole of order $-m$ (@def:laur-order). The order does not depend on the chart. Let $w$ be a second chart centred at $p$, with $z = h(w)$ near $p$. Then $h(0) = 0$ and $h'(0) \neq 0$, so $h(w) = w k(w)$ with $k(0) \neq 0$. Write $f = z^m g(z)$ with $g(0) \neq 0$. In the chart $w$, $f = w^m k(w)^m g(h(w))$, and the last two factors do not vanish at $0$. So the order in $w$ is $m$ as well. For two functions, $\operatorname{ord}_p (fg) = \operatorname{ord}_p f + \operatorname{ord}_p g$, since the leading terms multiply.

## The identity theorem and the maximum principle

::: proposition prop:rsurf-identity (Identity theorem)
Let $X$ be a Riemann surface, and let $f$ and $g$ be holomorphic on $X$. If $f = g$ on a set $E \subseteq X$ that has a limit point in $X$, then $f = g$ on $X$.
:::

::: proof
Let $A$ be the set of points $x \in X$ such that $f = g$ on a neighbourhood of $x$. It is open by its definition. Let $a$ be a limit point of $E$, and take a chart $\varphi \colon U \to D$ at $a$ onto a disc. The functions $f \circ \varphi^{-1}$ and $g \circ \varphi^{-1}$ agree on $\varphi(E \cap U)$, which has the limit point $\varphi(a)$. So they agree on $D$ by @thm:cif-identity, and $a \in A$. Let $x$ lie in the closure of $A$, and take a chart $\psi \colon U' \to D'$ at $x$ onto a disc. The set $A \cap U'$ is open and not empty, so the two functions agree on an open set of $D'$, and on all of $D'$ by @thm:cif-identity. So $x \in A$, and $A$ is closed. Since $X$ is connected and $A$ is not empty, $A = X$.
:::

::: lean prop:rsurf-identity
:::

So the zeros of a holomorphic function that is not $0$ have no limit point in $X$. The same holds for a meromorphic function, applied on $X$ minus its poles, which is connected because the poles are isolated. So if $f$ is meromorphic and not $0$, then $1/f$ is meromorphic, with poles at the zeros of $f$. The meromorphic functions on $X$ form a field, which contains the holomorphic functions.

::: theorem thm:rsurf-compact-constant (Holomorphic functions on a compact surface)
Let $X$ be a compact Riemann surface. Each holomorphic function on $X$ is constant.
:::

::: proof
Let $f$ be holomorphic on $X$. The continuous function $|f|$ has a maximum on the compact space $X$, at a point $p$. Take a chart $\varphi \colon U \to D$ at $p$ onto a disc. Then $|f \circ \varphi^{-1}|$ has a maximum at $\varphi(p)$, so $f \circ \varphi^{-1}$ is constant on $D$ by the [[maximum-modulus-principle]] (@thm:cif-maximum-modulus). So $f = f(p)$ on the open set $U$, and $f = f(p)$ on $X$ by @prop:rsurf-identity.
:::

::: lean thm:rsurf-compact-constant
:::

A meromorphic function on a compact surface $X$ has finitely many poles, since a set without limit points in a compact space is finite. By @thm:rsurf-compact-constant, a meromorphic function without poles is constant. So two meromorphic functions with the same poles and the same principal parts in some charts differ by a constant. Whether a compact surface has any nonconstant meromorphic function at all is a hard question. Part II answers it.

## The sphere and the tori

::: proposition prop:rsurf-sphere-functions (Meromorphic functions on the sphere) {lean="none: Mathlib does not make the Riemann sphere a complex manifold"}
The meromorphic functions on $\mathbb{P}^1$ are the rational functions. If $f = p/q$ with polynomials $p \ne 0$ and $q$ without common zero, then
$$ \operatorname{ord}_\infty f = \deg q - \deg p , \qquad \sum_{x \in \mathbb{P}^1} \operatorname{ord}_x f = 0 . $$ {#eq:rsurf-sphere-orders}
:::

::: proof
Let $f$ be meromorphic on $\mathbb{P}^1$. Its poles are finite in number, so $f$ is holomorphic on $|z| > R$ for some $R$. In the chart $w = 1/z$ at $\infty$, the function is $f(1/w)$, which has a removable singularity or a pole at $0$. So $f$ is meromorphic on the extended plane in the sense of N5, and it is rational by @thm:laur-rational. Conversely, a rational function is meromorphic on $\mathbb{C}$, and $f(1/w)$ is a rational function of $w$. For $f = p/q$,
$$ f(1/w) = \frac{p(1/w)}{q(1/w)} = w^{\deg q - \deg p} \, \frac{w^{\deg p} p(1/w)}{w^{\deg q} q(1/w)} , $$
and the last quotient has the value $a/b \ne 0$ at $w = 0$, for the leading coefficients $a$ of $p$ and $b$ of $q$. This gives $\operatorname{ord}_\infty f$. In $\mathbb{C}$ the zeros of $p$ have orders adding up to $\deg p$, and the poles of $f$, the zeros of $q$, have orders adding up to $\deg q$. So the orders in $\mathbb{C}$ add up to $\deg p - \deg q$, and the sum over $\mathbb{P}^1$ is $0$.
:::

For example, $f(z) = z^2/(z - 1)$ has a double zero at $0$, a simple pole at $1$ and a simple pole at $\infty$. The orders add up to $2 - 1 - 1 = 0$.

On a torus $X = \mathbb{C}/\Lambda$ the quotient map $\pi$ is the inverse of a chart on each disc $D(a, \varepsilon)$ of @ex:rsurf-torus. So $f \mapsto f \circ \pi$ carries the meromorphic functions on $X$ to the meromorphic functions $g$ on $\mathbb{C}$ with $g(z + \omega) = g(z)$ for all $\omega \in \Lambda$. These are the [[elliptic-function|elliptic functions]] of @def:ell-elliptic-function. Conversely, an elliptic function $g$ gives the function $f([z]) = g(z)$ on $X$, which is $g$ itself in each chart $\varphi_a$. For example, the Weierstrass function $\wp$ of N5 gives a meromorphic function on $X$ with one pole, of order $2$, at the point $[0]$. A holomorphic elliptic function is constant, by @thm:rsurf-compact-constant, which is the first theorem of Liouville on elliptic functions.

::: check chk:rsurf-functions
1. Find the orders of $f(z) = (z^2 + 1)/z$ at each point of $\mathbb{P}^1$, and check @eq:rsurf-sphere-orders.
2. Let $f$ be holomorphic on $\mathbb{C}/\Lambda$ minus one point $p$, with a pole of order $1$ at $p$. Integrate $f \circ \pi$ around a parallelogram of $\Lambda$ whose sides miss the poles, and show that no such $f$ exists.
3. Show that a holomorphic function on the unit disc need not be constant, and say which hypothesis of @thm:rsurf-compact-constant fails.
:::
