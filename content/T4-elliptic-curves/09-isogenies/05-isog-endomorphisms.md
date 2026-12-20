---
title: The endomorphism ring
---

Sums and composites of endomorphisms are again endomorphisms or zero, so they form a ring.

::: definition def:isog-endomorphism-ring (Endomorphism ring of an elliptic curve)
Let $E$ be an elliptic curve over $K$. The **endomorphism ring of an elliptic curve** $E$ is $\operatorname{End}(E) = \operatorname{Hom}(E, E)$, with $(\alpha + \beta)(P) = \alpha(P) + \beta(P)$ and the product $\alpha\beta = \alpha \circ \beta$. Its units form the group $\operatorname{Aut}(E)$ of automorphisms of $E$.
:::

The ring axioms hold because each $\alpha$ is a homomorphism. The map $n \mapsto [n]$ is an injective ring homomorphism $\mathbb{Z} \to \operatorname{End}(E)$. Since the degree is multiplicative, $\operatorname{End}(E)$ has no zero divisors, and $\operatorname{Hom}(E, E')$ has no elements of finite order (@exr:isog-no-zero-divisors). All endomorphisms here are over $\overline{K}$.

## The possible rings

::: theorem thm:isog-endomorphism-classification (The endomorphism ring)
Let $E$ be an elliptic curve over $K$, and $\alpha \in \operatorname{End}(E)$.

1. $t = \alpha + \hat{\alpha}$ is an integer, and $\alpha^2 - t\alpha + \deg \alpha = 0$. If $\alpha \notin \mathbb{Z}$, then $t^2 < 4\deg \alpha$, and $\mathbb{Z}[\alpha]$ is isomorphic to $\mathbb{Z}[T]/(T^2 - tT + \deg \alpha)$, a subring of an imaginary quadratic field.
2. The ring $\operatorname{End}(E)$ is $\mathbb{Z}$, an order in an imaginary quadratic field, or an order in a definite quaternion algebra over $\mathbb{Q}$.
3. If $p = 0$, then $\operatorname{End}(E)$ is commutative. For $E$ over $\mathbb{F}_q$, it is an order in a quaternion algebra exactly when $E$ is supersingular.
:::

Here an *order* is a subring that is a free $\mathbb{Z}$-module of rank equal to the dimension of the algebra. A definite quaternion algebra over $\mathbb{Q}$ has a basis $1, \beta, \gamma, \beta\gamma$ with $\beta^2 = a$, $\gamma^2 = b$ and $\gamma\beta = -\beta\gamma$, for negative rationals $a$ and $b$. We prove part 1 and the case $K \subseteq \mathbb{C}$ of part 3, and cite the rest.

::: proof
1. Let $d = \deg \alpha$. By @thm:isog-dual, $\widehat{1 - \alpha}(1 - \alpha) = (1 - \hat{\alpha})(1 - \alpha) = 1 - (\alpha + \hat{\alpha}) + d$. So $\alpha + \hat{\alpha} = 1 + d - \deg(1 - \alpha)$ is an integer $t$, and $\alpha^2 - t\alpha + d = \alpha^2 - (\alpha + \hat{\alpha})\alpha + \hat{\alpha}\alpha = 0$. By the definition of $B$ in @prop:isog-deg-quadratic, $B(1, -\alpha) = \deg(1 - \alpha) - 1 - d = -t$, so $B(1, \alpha) = t$ by bilinearity. Hence
$$ \deg(m - n\alpha) = m^2 - tmn + dn^2 \geq 0 $$
for all integers $m, n$, and $t^2 \leq 4d$ by the same proposition. If $t^2 = 4d$, then $\deg(t - 2\alpha) = t^2 - 2t^2 + 4d = 0$, so $2\alpha = [t]$. If $t$ were odd, $[t]$ would be a bijection on $E[2]$, while $2\alpha$ kills $E[2]$. So $t$ is even, and $2(\alpha - t/2) = 0$ gives $\alpha = t/2 \in \mathbb{Z}$. So for $\alpha \notin \mathbb{Z}$ we have $t^2 < 4d$. Then the form is positive definite, and $m - n\alpha \neq 0$ unless $m = n = 0$. Every element of $\mathbb{Z}[T]/(T^2 - tT + d)$ is some $m - nT$, so $\mathbb{Z}[\alpha]$ is isomorphic to that ring, which embeds in $\mathbb{Q}(\sqrt{t^2 - 4d})$.

3. For $K \subseteq \mathbb{C}$, every isogeny of curves over $\mathbb{C}$ comes from a holomorphic map of their tori [@silverman2009, Theorem VI.4.1]. By @thm:ctor-maps, $\operatorname{End}(E)$ is then the ring of $c \in \mathbb{C}$ with $c\Lambda \subseteq \Lambda$, which is commutative.

The remaining claims are in [@silverman2009, Section III.9]. They are the rank bound 4, the list of three kinds, and the case of a general field of characteristic 0. The link with supersingular curves is [@silverman2009, Theorem V.3.1], and Deuring found it [@deuring1941].
:::

For $\varphi$ over $\mathbb{F}_q$, part 1 is @lem:ecff-char-poly.

## Extra endomorphisms

Let $E$ be $y^2 = x^3 - x$, with $i \in \overline{K}$ a square root of $-1$. The endomorphism $[i](x, y) = (-x, iy)$ has degree 1 and $[i]^2 = [-1]$ (@exr:isog-i-squared). So $a + bi \mapsto a + b[i]$ is a ring homomorphism $\mathbb{Z}[i] \to \operatorname{End}(E)$. Here $t = 0$, so $\deg(a + b[i]) = a^2 + b^2$, the homomorphism is injective, and $1 + [i]$ has degree 2. Its kernel is the set of points with $(-x, iy) = (x, -y)$, which is $\{O, (0, 0)\}$.

That is the kernel of the 2-isogeny $\phi$ onto $y^2 = x^3 + 4x$ of @prop:isog-two-isogeny. So @lem:isog-factor gives $1 + [i] = \lambda\phi$ with $\lambda$ of degree 1. On the torus of Chapter 8, $[i]$ is the quarter turn $z \mapsto iz$ (@fig:isog-i-action).

::: figure fig:isog-i-action {fig=t4-isog-i-action width=0.7}
The endomorphism $[i]$ of $y^2 = x^3 - x$ on its torus $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}i)$, after scaling. Multiplication by $i$ turns the solid square a quarter turn about 0 to the dashed square. Of the four points of order dividing 2, it fixes the two ringed points $0$ and $(1 + i)/2$, which are $O$ and $(0, 0)$ on the curve. It swaps $1/2$ and $i/2$, which are $(1, 0)$ and $(-1, 0)$. The kernel of $1 + [i]$ is $\{0, (1 + i)/2\}$.
:::

Over $\mathbb{F}_5$ the two isogenies of degree 3 of Section 9.3 lie in $\mathbb{Z}[\varphi]$. By @lem:ecff-char-poly, $\deg(r + s\varphi) = r^2 - 3rs + 5s^2$, so $2 + \varphi$ and $1 + \varphi$ have degree 3, and both are separable. On $E(\mathbb{F}_5)$ the map $\varphi$ is the identity, so $(2 + \varphi)P = 3P$, and the kernel of $2 + \varphi$ is $\{O, (2, \pm1)\}$. If $y^2 = 3$, then $y^5 = 9y = -y$, so $\varphi(1, y) = (1, -y)$, and the kernel of $1 + \varphi$ is $\{O, (1, \pm\sqrt3)\}$. By @lem:isog-factor, each is Vélu's isogeny with that kernel followed by an isomorphism.

## A noncommutative ring

By @prop:ecff-x3-minus-x, $y^2 = x^3 - x$ is supersingular over $\mathbb{F}_p$ for $p \equiv 3 \pmod 4$. Then $i \notin \mathbb{F}_p$, so $i^p = -i$. Let $\varphi$ be the Frobenius endomorphism over $\mathbb{F}_p$. Then
$$ \varphi[i](x, y) = (-x^p, \ i^py^p) = (-x^p, -iy^p) , \qquad [i]\varphi(x, y) = (-x^p, \ iy^p) . $$
So $\varphi[i] = -[i]\varphi$. Since $[i]\varphi \neq 0$ and $\operatorname{End}(E)$ has no elements of order 2, the two products differ. The trace is $a_p = 0$, so $\varphi^2 = -p$. With $\beta = [i]$ and $\gamma = \varphi$ we have $\beta^2 = -1$, $\gamma^2 = -p$ and $\gamma\beta = -\beta\gamma$. A noncommutative ring is neither $\mathbb{Z}$ nor an order in a field. So by part 2 of @thm:isog-endomorphism-classification, $\operatorname{End}(E)$ is an order in a quaternion algebra, as part 3 predicts for a supersingular curve. @exr:isog-deuring1941 computes the degree on $\mathbb{Z} + \mathbb{Z}\beta + \mathbb{Z}\gamma + \mathbb{Z}\beta\gamma$.

::: check chk:isog-endomorphisms
1. Find $t$ and the quadratic equation of part 1 of @thm:isog-endomorphism-classification for $\alpha = 1 + [i]$ on $y^2 = x^3 - x$.
2. Over $\mathbb{F}_5$, find $\deg(1 - \varphi)$ for $y^2 = x^3 + x + 1$, and say what it counts.
3. Why can $[i]$ and $\varphi$ commute on $y^2 = x^3 - x$ over $\mathbb{F}_p$ when $p \equiv 1 \pmod 4$?
:::
