---
title: Smooth points
---

## Orders on a circle

Consider the circle $x^2 + y^2 = 1$ near the point $(1, 0)$, for $\operatorname{char} k \ne 2$. The functions $y$ and $x - 1$ both vanish there. On the circle $(x - 1)(x + 1) = -y^2$. So $x - 1$ is $y^2$ times the unit $-1/(x + 1)$ of the local ring, and its zero set is the tangent line. At a smooth point every function can be compared with one function in this way.

::: theorem thm:pcrv-dvr (The local ring at a smooth point) {lean="none: Mathlib has discrete valuation rings, but no local ring of a plane curve at a smooth point to compare with them"}
Let $F$ be a nonconstant form in $k[x, y, z]$, or let $f$ be a nonconstant polynomial in $k[x, y]$, without repeated factors. Let $C$ be the variety $V(F)$ or $V(f)$, and let $p$ be a smooth point of $C$. Then the local ring $\mathcal{O}_{C, p}$ is a discrete valuation ring. The equation of every line through $p$ other than the tangent line is a uniformizer.
:::

For a form we use an affine part that contains $p$. The characteristic of $k$ is arbitrary.

::: proof
Move $p$ to the origin of an affine part, and let $f$ be the equation there. It has no repeated factors, and only one component goes through $p$ (@prop:tspc-one-component). By @prop:pcrv-local-ring $\mathcal{O}_{C, p} = R/(f)$ with $R = k[x, y]_{(x, y)}$. The ring $R$ is regular of dimension $2$ (@prop:rlr-polynomial-local). Let $\mathfrak{n} = (x, y)R$ be its maximal ideal. By @prop:pcrv-simple the lowest part $f_1$ of $f$ has degree $1$. The class of $f$ in $\mathfrak{n}/\mathfrak{n}^2 = kx \oplus ky$ is $f_1 \ne 0$, so $f \notin \mathfrak{n}^2$. By @cor:rlr-hypersurface the ring $R/(f)$ is regular. Its dimension is $1$ (@prop:hsam-plane-curve). So it is a discrete valuation ring by @prop:rlr-dimension-one.

Let $\ell = \alpha x + \beta y$ be the equation of a line that is not the tangent $f_1 = 0$. Then $\ell$ and $f_1$ form a basis of $\mathfrak{n}/\mathfrak{n}^2$. By Nakayama's lemma (@thm:jrad-nakayama) $\ell$ and $f$ generate $\mathfrak{n}$. So the class of $\ell$ generates the maximal ideal $\mathfrak{m}_p$ of $R/(f)$. A generator of the maximal ideal of a discrete valuation ring has value $1$, by @lem:dede-powers and @def:dede-uniformizer.
:::

Let $\operatorname{ord}_p$ be the valuation of $\mathcal{O}_{C, p}$, and put $\operatorname{ord}_p(0) = \infty$. If $t$ is a uniformizer, then $\operatorname{ord}_p(g) = n$ means that $g = ut^n$ with $u(p) \ne 0$. We call $\operatorname{ord}_p(g)$ the *order* of $g$ at $p$. Orders of products add. A form is not a function on $C$, but it has an order too.

::: definition def:pcrv-order (Order of a form) {lean="none: Mathlib has no local ring of a plane curve at a smooth point as a discrete valuation ring, so the order of a form has no statement there"}
Let $F$ be a curve without repeated factors and $p$ a smooth point of $C = V(F)$. Let $G \in k[x, y, z]$ be $0$ or a form of degree $e$. The *order* of $G$ at $p$ is $\operatorname{ord}_p(G) = \operatorname{ord}_p(G/L^e)$, where $L$ is a linear form with $L(p) \ne 0$.
:::

The choice of $L$ does not matter. For another choice $L'$ the quotient $(L/L')^e$ is a unit of $\mathcal{O}_{C, p}$, so its order is $0$.

The order can be infinite. Let $F_1$ be the component of $F$ through $p$. There is only one by @prop:pcrv-simple. Then $\operatorname{ord}_p(G) = \infty$ exactly when $F_1$ divides $G$. To see this, note that the other irreducible factors of $f$ are units of $R$. So $R/(f) = R/(f_1)$ with the irreducible polynomial $f_1$ of $F_1$, and $g$ is $0$ in this ring exactly when $f_1$ divides $g$.

::: example ex:pcrv-order-infinity (A point at infinity)
Let $\operatorname{char} k \ne 2$ and $F = y^2z - x^3 + xz^2$, the curve of $y^2 = x^3 - x$. Its only point with $z = 0$ is $p = [0 : 1 : 0]$. In the affine part $y = 1$ the equation is $z = x^3 - xz^2$. The linear part is $z$, so $p$ is a smooth point with the tangent $z = 0$, and $x$ is a uniformizer. From $z(1 + xz) = x^3$ we get $\operatorname{ord}_p(z) = 3$.
:::

## Lines through a point

At every point, also at a singular one, we can restrict the equation to a line.

::: proposition prop:pcrv-lines (Lines through a point) {lean="none: Mathlib has no restriction of a form to a line of P^2 with the order of its zero, so the comparison with the multiplicity has no statement there"}
Let $F$ be a curve of degree $d$, $p \in \mathbb{P}^2$, and $L$ a line through $p$. If $L$ is not a component of $F$, let $r$ be the order of the zero of the form $F|_L$ at $p$, with $r = 0$ if $F(p) \neq 0$.

1. If $L$ is not a component of $F$, then $m_p(F) \le r \le d$. We have $r = m_p(F)$ exactly when $L$ is not a tangent line of $F$ at $p$.
2. If $L$ is a component of $F$, then $L$ is a tangent line of $F$ at each of its points.
3. If $q \ne p$ is a second point of $L$ and $m_p(F) + m_q(F) > d$, then $L$ is a component of $F$.
4. If $p$ is a smooth point of $F$, $F$ has no repeated factors and $L$ is not a component, then $r = \operatorname{ord}_p(L)$, the order of the linear form $L$ on $V(F)$.
:::

::: proof
Put $p$ at the origin of an affine part and let $L$ consist of the points $(t\alpha, t\beta)$. With $m = m_p(F)$ the restriction is
$$ f(t\alpha, t\beta) = t^m f_m(\alpha, \beta) + t^{m + 1} f_{m + 1}(\alpha, \beta) + \cdots . $$
So its order at $t = 0$ is at least $m$, and it is $m$ exactly when $f_m(\alpha, \beta) \ne 0$, that is, when $L$ is not a tangent line. A nonzero form of degree $d$ in two variables has a zero of order at most $d$. This proves 1. If $L$ is a component, all $f_j(\alpha, \beta)$ are $0$, in particular $f_m(\alpha, \beta)$. This proves 2. In 3, if $L$ were not a component, the form $F|_L$ of degree $d$ would have zeros of total order more than $d$.

For 4 let $\ell$ be the equation of $L$ at the origin. The ring $R/(f, \ell)$ is the quotient of $R/(\ell) \cong k[t]_{(t)}$ by the class $f(t\alpha, t\beta)$, so its dimension over $k$ is $r$. It is also the quotient of the valuation ring $R/(f)$ by $\ell = u\pi^n$ with $n = \operatorname{ord}_p(\ell)$, a unit $u$ and a uniformizer $\pi$. Its dimension is $n$, since each quotient $\mathfrak{m}_p^i/\mathfrak{m}_p^{i + 1}$ has dimension $1$. So $r = n$.
:::

So $m_p(F)$ is the smallest order with which a line through $p$ meets the curve (@fig:pcrv-line-order).

::: figure fig:pcrv-line-order {fig=g7-pcrv-line-order width=0.62}
Lines through the cusp of $y^2 = x^3$. A line $y = cx$ with $c \neq 0$ has a zero of order $2$ at the cusp and meets the curve once more at $(c^2, c^3)$. The tangent $y = 0$ has a zero of order $3$ and no other point.
:::

The fourth part counts the same number once on the line and once on the curve. Chapter 7 attaches such a number to any two curves without a common component.

::: check chk:pcrv-order
1. Let $C$ be the parabola $y = x^2$ and $p$ the origin. Find the orders of $x$, $y$, $y - x$ and $y^3 - x^5$ at $p$.
2. A curve $F$ has degree $4$ and two triple points. Show that $F$ has a line as a component.
3. Where does the proof of @thm:pcrv-dvr fail for the cusp $y^2 = x^3$ at the origin?
:::
