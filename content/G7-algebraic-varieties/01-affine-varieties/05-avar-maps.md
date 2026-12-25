---
title: Polynomial maps
---

The map $t \mapsto (t^2 - 1, t^3 - t)$ of @sec:avar-opening goes from the line to a curve, and its coordinates are polynomials. We now study such maps between any two affine varieties, and show that they are the same thing as homomorphisms of rings.

## Maps and pullbacks

::: definition def:avar-polynomial-map (Polynomial map and pullback)
Let $X \subseteq \mathbb{A}^n$ and $Y \subseteq \mathbb{A}^m$ be affine varieties. A **polynomial map of varieties** $\varphi : X \to Y$ is a map of the form
$$ \varphi(p) = (f_1(p), \dots, f_m(p)) , \qquad f_1, \dots, f_m \in k[X] , $$
such that $\varphi(p) \in Y$ for all $p \in X$. For $g \in k[Y]$ the function $\varphi^*g = g \circ \varphi$ on $X$ is the **pullback of functions** along $\varphi$. A polynomial map is an isomorphism if it has an inverse map that is a polynomial map too.
:::

::: lean def:avar-polynomial-map
:::

The function $\varphi^*g$ is $p \mapsto g(f_1(p), \dots, f_m(p))$, a polynomial in the $f_i$, so it lies in $k[X]$. The map $\varphi^* : k[Y] \to k[X]$ is a homomorphism of $k$-algebras, since sums and products of functions are formed at each point. It goes in the other direction (@fig:avar-pullback): the map $\varphi$ carries points from $X$ to $Y$, and $\varphi^*$ carries functions from $Y$ to $X$. The coordinate functions $y_1, \dots, y_m$ of $Y$ have the pullbacks $\varphi^*y_i = f_i$. For a second polynomial map $\psi : Y \to Z$,
$$ (\psi \circ \varphi)^* = \varphi^* \circ \psi^* . $$ {#eq:avar-composition}

::: figure fig:avar-pullback {fig=g7-avar-pullback width=0.95}
The map $\varphi(t) = (t^2 - 1, t^3 - t)$ from the line to the nodal cubic $C$, and a function $g$ on $C$. The pullback $\varphi^*g$ is a function on the line, with the value $g(\varphi(t))$ at $t$. Points go from left to right, and $\varphi^*$ sends functions from right to left.
:::

::: example ex:avar-first-maps (Three maps)
1. The map $\varphi : \mathbb{A}^1 \to V(y - x^2)$, $t \mapsto (t, t^2)$, has the inverse $(x, y) \mapsto x$. So the parabola is isomorphic to the line. The pullback sends $x$ to $t$ and $y$ to $t^2$, and it is the isomorphism $k[x, y]/(y - x^2) \cong k[t]$.
2. The projection $\varphi : V(xy - 1) \to \mathbb{A}^1$, $(x, y) \mapsto x$, has the image $\mathbb{A}^1 \setminus \{0\}$, which is not closed. The pullback $k[x] \to k[x, y]/(xy - 1)$ is injective and not surjective.
3. The map $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$, $(a, b) \mapsto (a, ab)$, squeezes the line $a = 0$ to the origin. Its image is the set of the points $(c, d)$ with $c \neq 0$, together with $(0, 0)$. This set is neither open nor closed. The pullback sends $x$ to $x$ and $y$ to $xy$, and it is injective.
:::

A polynomial map is continuous. For an ideal $J$ of $k[Y]$, a point $p$ lies in $\varphi^{-1}(V(J))$ exactly when $g(\varphi(p)) = 0$ for all $g \in J$, so
$$ \varphi^{-1}(V(J)) = V(\varphi^*(J)) . $$ {#eq:avar-preimage}
As a consequence, the closure of $\varphi(X)$ is irreducible when $X$ is irreducible. Indeed, let $\overline{\varphi(X)} = Z_1 \cup Z_2$ with closed sets $Z_i$. Then $X = \varphi^{-1}(Z_1) \cup \varphi^{-1}(Z_2)$, so one of the preimages is $X$. Then $\varphi(X)$ lies in this $Z_i$, and so does its closure.

## Maps are homomorphisms

::: theorem thm:avar-pullback (Polynomial maps and homomorphisms) {lean="none: Mathlib has no polynomial maps between affine varieties as sets of points, so the bijection with the homomorphisms of coordinate rings has no statement there"}
Let $X$ and $Y$ be affine varieties. The map $\varphi \mapsto \varphi^*$ is a bijection from the polynomial maps $X \to Y$ to the homomorphisms of $k$-algebras $k[Y] \to k[X]$. A polynomial map $\varphi$ is an isomorphism exactly when $\varphi^*$ is an isomorphism.
:::

::: proof
Let $Y \subseteq \mathbb{A}^m$ with coordinate functions $y_1, \dots, y_m$. They generate $k[Y]$ as a $k$-algebra.

*Injective.* The coordinates of $\varphi$ are the functions $\varphi^*y_i$. So $\varphi^*$ determines $\varphi$.

*Surjective.* Let $\alpha : k[Y] \to k[X]$ be a homomorphism of $k$-algebras, and put $f_i = \alpha(y_i)$. Consider the map $\varphi : X \to \mathbb{A}^m$ with $\varphi(p) = (f_1(p), \dots, f_m(p))$. We show that $\varphi(X) \subseteq Y$. Let $G \in k[y_1, \dots, y_m]$ be a polynomial in $I(Y)$. Then $G(y_1, \dots, y_m) = 0$ in $k[Y]$. Since $\alpha$ is a homomorphism of $k$-algebras,
$$ G(f_1, \dots, f_m) = \alpha(G(y_1, \dots, y_m)) = \alpha(0) = 0 \quad \text{in } k[X] . $$
So $G(\varphi(p)) = 0$ for each $p \in X$ and each $G \in I(Y)$, which means $\varphi(p) \in V(I(Y)) = Y$. Thus $\varphi$ is a polynomial map $X \to Y$. The homomorphisms $\varphi^*$ and $\alpha$ agree on the generators $y_i$, so $\varphi^* = \alpha$.

*Isomorphisms.* If $\psi$ is a polynomial inverse of $\varphi$, then @eq:avar-composition shows that $\psi^*$ is an inverse of $\varphi^*$. Conversely, let $\varphi^*$ be an isomorphism. Its inverse $k[X] \to k[Y]$ is $\psi^*$ for a polynomial map $\psi : Y \to X$. Then $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$ is the identity, which is the pullback of the identity map of $X$. By injectivity, $\psi \circ \varphi$ is the identity of $X$. In the same way $\varphi \circ \psi$ is the identity of $Y$.
:::

On points the theorem reads as follows. For $p \in X$ and $g \in k[Y]$ we have $(\varphi^*g)(p) = g(\varphi(p))$, so
$$ (\varphi^*)^{-1}(\mathfrak{m}_p) = \mathfrak{m}_{\varphi(p)} . $$ {#eq:avar-point-map}
So $\varphi$ is the restriction of the map $\operatorname{Spec} k[X] \to \operatorname{Spec} k[Y]$ of A7, @prop:prsp-functorial, to the closed points.

So isomorphic varieties have isomorphic coordinate rings, for all embeddings in affine spaces. Which rings occur? Every finitely generated $k$-algebra $A$ without nilpotent elements except $0$ is the coordinate ring of a variety (A7, @sec:nlst-strong): write $A \cong k[x_1, \dots, x_n]/J$ with a radical ideal $J$, and take $V(J)$.

## Reading a map from its pullback

A polynomial map $\varphi : X \to Y$ is called dominant if $\varphi(X)$ is dense in $Y$. The projection of the hyperbola to the line is dominant and not surjective.

::: proposition prop:avar-pullback-properties (Injective and surjective pullbacks) {lean="none: Mathlib has no polynomial maps between affine varieties as sets of points, so the closure of the image and closed embeddings have no statement there"}
Let $\varphi : X \to Y$ be a polynomial map of affine varieties.

1. The closure of $\varphi(X)$ in $Y$ is $V(\ker \varphi^*)$. So $\varphi$ is dominant exactly when $\varphi^*$ is injective.
2. $\varphi$ is an isomorphism from $X$ onto a closed subvariety of $Y$ exactly when $\varphi^*$ is surjective.
:::

::: proof
1. A function $g \in k[Y]$ vanishes on $\varphi(X)$ exactly when $\varphi^*g = g \circ \varphi$ is $0$. So $I_Y(\varphi(X)) = \ker \varphi^*$, and the closure is $V(\ker \varphi^*)$ as in @eq:avar-closure. It is $Y$ exactly when $\ker\varphi^* \subseteq I_Y(Y) = 0$.
2. This part is @exr:avar-pullback-onto. The proof there uses @thm:avar-pullback.
:::

::: example ex:avar-cusp (A bijection that is not an isomorphism)
Let $\varphi : \mathbb{A}^1 \to \mathbb{A}^2$, $\varphi(t) = (t^2, t^3)$. The image is the cuspidal cubic $Y = V(y^2 - x^3)$ (@fig:avar-cusp): if $b^2 = a^3$ with $a \neq 0$, then $t = b/a$ satisfies $t^2 = a$ and $t^3 = b$, and if $a = 0$, then $b = 0$ and $t = 0$. The same computation shows that $\varphi : \mathbb{A}^1 \to Y$ is a bijection. It works in every characteristic.

The pullback $k[Y] \to k[t]$ is injective, since $\varphi$ is surjective. Its image is
$$ k[t^2, t^3] = \{ g \in k[t] : \text{the coefficient of } t \text{ in } g \text{ is } 0 \} . $$ {#eq:avar-cusp-ring}
Indeed, products of $t^2$ and $t^3$ have degree $0$ or at least $2$, and every exponent $n \geq 2$ is $2i + 3j$ with $i, j \geq 0$. So $k[t^2, t^3]$ has no element of degree $1$. The pullback is not surjective, and by @prop:avar-pullback-properties $\varphi$ is not an isomorphism.

There is no other isomorphism between $Y$ and $\mathbb{A}^1$ either. The ring $k[t]$ is integrally closed. The ring $k[t^2, t^3]$ is not, since $t = t^3/t^2$ is a root of $z^2 - t^2$ and does not lie in the ring (A7, @exr:intx-cusp).
:::

::: figure fig:avar-cusp {fig=g7-avar-cusp width=0.9}
The map $t \mapsto (t^2, t^3)$ from the line to the curve $y^2 = x^3$. Each point of the curve comes from one value of $t$. At $t = 0$ both coordinates have the derivative $0$, and the curve has a sharp point.
:::

The map of the example is even a homeomorphism, since both spaces have the cofinite topology (@sec:avar-dictionary). So a variety is more than a topological space: it is a space together with its functions.

::: example ex:avar-frobenius (The Frobenius map)
Let $k$ have characteristic $p > 0$. The map $\Phi : \mathbb{A}^1 \to \mathbb{A}^1$, $\Phi(a) = a^p$, is a bijection. It is injective, since $a^p - b^p = (a - b)^p$, and surjective, since $k$ is algebraically closed. The pullback $k[x] \to k[x]$ sends $x$ to $x^p$, and its image is $k[x^p]$. So $\Phi$ is not an isomorphism.
:::

::: check chk:avar-maps
1. Find the polynomial map $\varphi : \mathbb{A}^1 \to \mathbb{A}^2$ whose pullback sends $x$ to $t + 1$ and $y$ to $t^2$. Find the equation of its image.
2. Show that $(x, y) \mapsto (x, y + x^2)$ is an isomorphism from $\mathbb{A}^2$ to $\mathbb{A}^2$.
3. Let $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$ be $(a, b) \mapsto (a + b, \, a^2 + 2ab + b^2)$. Find the kernel of $\varphi^*$ and the closure of the image.
:::
