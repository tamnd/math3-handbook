---
title: Polynomial convexity
---

The polynomials are the simplest holomorphic functions. In this section only they are allowed.

::: definition def:dhol-polynomial (Polynomial hull) {lean="none: not in Mathlib"}
Let $K \subset \mathbb{C}^n$ be compact and not empty. The *polynomial hull* of $K$ is
$$ \hat K = \Bigl\{ z \in \mathbb{C}^n : \lvert p(z) \rvert \le \max_K \lvert p \rvert \text{ for all polynomials } p \Bigr\} . $$ {#eq:dhol-polynomial}
The set $K$ is a **polynomially convex set** if $\hat K = K$. The empty set is polynomially convex too.
:::

This hull is not new: $\hat K = \hat K_{\mathbb{C}^n}$. Polynomials are entire functions, so $\hat K_{\mathbb{C}^n} \subseteq \hat K$. Conversely let $z \in \hat K$ and let $f$ be entire. By @thm:hsev-taylor the partial sums of the Taylor series of $f$ at 0 converge to $f$ uniformly on the compact set $K \cup \{z\}$. They are polynomials, so $\lvert f(z) \rvert \le \max_K \lvert f \rvert$ in the limit. By @prop:dhol-hull $\hat K$ is compact and lies in the closed convex hull of $K$. So each compact convex set is polynomially convex.

## One variable

Let $K \subset \mathbb{C}$ be compact, and let $U$ be a bounded component of $\mathbb{C} \setminus K$. The boundary of $U$ lies in $K$. By @cor:cif-maximum-boundary $\lvert p \rvert \le \max_K \lvert p \rvert$ on $U$ for each polynomial $p$. So $U \subseteq \hat K$. This proves one half of a theorem: a polynomially convex set in the plane has a connected complement. The other half is true too, and Section 6.5 proves it: if $\mathbb{C} \setminus K$ is connected, then $K$ is polynomially convex. So in the plane polynomial convexity is a property of the topology of $\mathbb{C} \setminus K$.

## Two circles

In $\mathbb{C}^2$ the shape of the complement says nothing.

::: example ex:dhol-circles (Two circles in two variables)
Let
$$ K_1 = \{ (\zeta, 0) : \lvert \zeta \rvert = 1 \} , \qquad K_2 = \{ (\zeta, \bar\zeta) : \lvert \zeta \rvert = 1 \} . $$ {#eq:dhol-circles}

*The hull of $K_1$* is the disc $\{ (\zeta, 0) : \lvert \zeta \rvert \le 1 \}$. The polynomials $z$ and $w$ show that $\lvert z \rvert \le 1$ and $w = 0$ on the hull. The maximum principle for $p(\cdot, 0)$ shows that the whole disc belongs to it.

*The set $K_2$ is its own hull.* On $K_2$ we have $zw = \zeta \bar\zeta = 1$, so the polynomial $zw - 1$ is 0 on $K_2$ and on the hull. We have also $\lvert z \rvert \le 1$ and $\lvert w \rvert \le 1$ on the hull. From $\lvert z \rvert \lvert w \rvert = 1$ it follows that $\lvert z \rvert = \lvert w \rvert = 1$, and $w = \frac1z = \bar z$. So each point of the hull is in $K_2$.
:::

The map $(z, w) \mapsto (z, w + \bar z)$ is a real linear bijection of $\mathbb{C}^2$, and it maps $K_1$ onto $K_2$. So the two circles lie in $\mathbb{C}^2$ in the same way for a real observer, and their complements are homeomorphic. Only the complex structure sees a difference. The circle $K_1$ bounds a holomorphic disc. By the example no holomorphic disc has its boundary on $K_2$. More exactly: if $\varphi \colon \overline\Delta \to \mathbb{C}^2$ is continuous, holomorphic on $\Delta$, and $\varphi(\partial\Delta) \subseteq K_2$, then $\varphi(\overline\Delta) \subseteq \hat K_2 = K_2$ by the maximum principle, and $\varphi$ is constant, because its first component has the constant modulus 1.

::: figure fig:dhol-circles {fig=n15-dhol-circles width=0.95 panels=2}
The two circles, drawn over the $z$-plane. The height is the real part of $w$. Left: the circle $K_1$ and its hull, a flat disc. Right: the circle $K_2$. It is a closed curve with $w = \bar z$, and nothing is added in the hull.
:::

## A polyhedron inside a polydisc

Each compact set $K$ with $\hat K_\Omega = K$ has small analytic polyhedra around it, by @cor:dhol-polyhedra. If $K$ is polynomially convex, then its proof works with polynomials: a point $p \notin K$ has a polynomial that is larger at $p$ than on $K$. So the functions $f_1, \ldots, f_m$ in the polyhedron can be polynomials. Oka's idea is to look at such a set from a higher dimension.

::: proposition prop:dhol-oka-map (Polyhedra as submanifolds of a polydisc) {lean="none: not in Mathlib"}
Let $P$ be an analytic polyhedron in $\Omega \subseteq \mathbb{C}^n$, given by $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$, and let $R > 0$ be so large that $\lvert z_j \rvert < R$ for all $z \in \overline P$ and all $j$. Put
$$ \varphi \colon P \to \Delta^{n+m} , \qquad \varphi(z) = \Bigl( \frac{z_1}R, \ldots, \frac{z_n}R, f_1(z), \ldots, f_m(z) \Bigr) . $$ {#eq:dhol-oka-map}
Then $\varphi$ is injective, and $M = \varphi(P)$ is a closed subset of $\Delta^{n+m}$ and a complex submanifold of dimension $n$. The inverse map $M \to P$ is the restriction of the linear map $(u, v) \mapsto Ru$.
:::

::: proof
The first $n$ components determine $z$. This gives the injectivity and the inverse map.

*$M$ is closed.* Let $z_k \in P$ and let $\varphi(z_k) \to (u, v) \in \Delta^{n+m}$. Then $z_k \to z = Ru \in \overline P \subset \Omega$, so $f(z) = v$ and $\lvert f_j(z) \rvert < 1$ for all $j$. So $z$ lies in the set $N$ of @eq:dhol-polyhedron. As in part 6 of @prop:dhol-operations the component of $N$ that contains $z$ meets $P$, so $z \in P$ and $(u, v) = \varphi(z) \in M$.

*$M$ is a submanifold.* The set $U = \{ (u, v) \in \Delta^{n+m} : Ru \in P \}$ is open and contains $M$. The map $(u, v) \mapsto (u, v - f(Ru))$ is biholomorphic from $U$ onto an open set, with inverse $(u, v') \mapsto (u, v' + f(Ru))$. It maps $M$ onto the part of this open set where the last $m$ coordinates are 0. This is @def:hsev-submanifold.
:::

A polydisc is the simplest domain that we know. So a problem on $P$ becomes a problem on $\Delta^{n+m}$, if functions on $M$ extend to the polydisc. Section 6.5 uses this map to approximate functions by polynomials, and Chapter 10 comes back to it.

::: check chk:dhol-polynomial
1. What is the polynomial hull of the annulus $1 \le \lvert z \rvert \le 2$ in $\mathbb{C}$?
2. Is $\{ (\zeta, 1) : \lvert \zeta \rvert = 1 \} \subset \mathbb{C}^2$ polynomially convex?
3. Let $P$ be the disc $D(0, \frac12)$, given in $\Omega = \mathbb{C}$ by $f_1 = 2z$, and let $R = 1$. What is the set $M \subset \Delta^2$?
:::
