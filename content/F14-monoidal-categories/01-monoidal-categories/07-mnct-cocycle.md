---
title: Associators that are not trivial
---

In all our examples the associator only moves brackets. For vector spaces the pentagon failed with $-\alpha$. With a grading the scalar can depend on the degrees. Let $G$ be a group with neutral element $1$, and let $\omega \colon G^3 \to K^\times$ be a map to the nonzero elements of $K$. On $G$-graded spaces we put
$$ \alpha^\omega \colon (U \otimes V) \otimes W \to U \otimes (V \otimes W) , \qquad (u \otimes v) \otimes w \mapsto \omega(a, b, c) \, u \otimes (v \otimes w) $$ {#eq:mnct-alpha-omega}
for $u \in U_a$, $v \in V_b$ and $w \in W_c$. For which $\omega$ is this a monoidal category?

## The equation for $\omega$

::: definition def:mnct-cocycle (Cocycle, coboundary)
Let $G$ be a group and $K$ a field. A map $\omega \colon G^3 \to K^\times$ is a **3-cocycle of a group** $G$ with values in $K^\times$ if
$$ \omega(b, c, d) \, \omega(a, bc, d) \, \omega(a, b, c) = \omega(a, b, cd) \, \omega(ab, c, d) $$ {#eq:mnct-cocycle}
for all $a, b, c, d \in G$. It is normalized if $\omega(a, 1, b) = 1$ for all $a, b \in G$. The coboundary of a map $\beta \colon G^2 \to K^\times$ is the map
$$ \partial \beta (a, b, c) = \frac{\beta(b, c) \, \beta(a, bc)}{\beta(ab, c) \, \beta(a, b)} . $$ {#eq:mnct-coboundary}
:::

The products and the inverses of cocycles are cocycles. For a normalized cocycle the value is $1$ as soon as one of the three arguments is $1$. To see this, put $b = 1$ in @eq:mnct-cocycle, which gives $\omega(1, c, d) = 1$, and then $c = 1$, which gives $\omega(a, b, 1) = 1$.

::: theorem thm:mnct-vec-omega (Graded spaces with a cocycle)
Let $\omega \colon G^3 \to K^\times$ be a map. Then $\alpha^\omega$ is a natural isomorphism of $G$-graded spaces.

1. The pentagon holds for $\alpha^\omega$ exactly if $\omega$ is a 3-cocycle.
2. The triangle holds for $\alpha^\omega$ and the usual unit maps $\lambda$ and $\rho$ exactly if $\omega(a, 1, b) = 1$ for all $a, b \in G$.

So for each normalized 3-cocycle $\omega$ the graded spaces with $\alpha^\omega$, $\lambda$ and $\rho$ form a linear monoidal category. We call it $\mathsf{Vect}_K(G, \omega)$.
:::

::: proof
The space $(U \otimes V) \otimes W$ is the direct sum of the spaces $(U_a \otimes V_b) \otimes W_c$, and on each of them $\alpha^\omega$ is $\alpha$ times a nonzero scalar. So it is an isomorphism, and it keeps degrees. Morphisms of graded spaces keep degrees too, so they commute with these scalars, and $\alpha^\omega$ is natural.

1. Let $u$, $v$, $w$ and $x$ have the degrees $a$, $b$, $c$ and $d$. Both routes send $((u \otimes v) \otimes w) \otimes x$ to a multiple of $u \otimes (v \otimes (w \otimes x))$. On the long route the three edges give the scalars $\omega(a, b, c)$, then $\omega(a, bc, d)$, since $v \otimes w$ has degree $bc$, and then $\omega(b, c, d)$. On the short route they are $\omega(ab, c, d)$, since $u \otimes v$ has degree $ab$, and then $\omega(a, b, cd)$. If @eq:mnct-cocycle holds, the two routes agree on these vectors, and these span the space. Conversely, take $K_a$, $K_b$, $K_c$ and $K_d$ with the vectors $1$. If the routes agree, the scalars are equal.
2. Let $u$ have degree $a$ and $v$ degree $b$. The element $z \in K$ has degree $1$. Then $(1 \otimes \lambda) \circ \alpha^\omega$ sends $(u \otimes z) \otimes v$ to $\omega(a, 1, b) \, u \otimes z v$, and $\rho \otimes 1$ sends it to $zu \otimes v$. These agree for all $u$, $z$ and $v$ exactly if $\omega(a, 1, b) = 1$.

The maps $\alpha^\omega$, $\lambda$ and $\rho$ are isomorphisms, and $\otimes$ is bilinear on morphisms as for vector spaces.
:::

We lose nothing if we keep to normalized cocycles, because each cocycle becomes normalized after we multiply it by a coboundary (@exr:mnct-normalize).

## When does the cocycle matter?

Can a clever choice of the product maps remove $\omega$? We look for a monoidal functor that is the identity on spaces and maps.

::: proposition prop:mnct-coboundary (Coboundaries can be removed)
Let $\omega$ and $\omega'$ be normalized 3-cocycles of $G$ with values in $K^\times$. The identity functor of graded spaces extends to a strong monoidal functor $\mathsf{Vect}_K(G, \omega) \to \mathsf{Vect}_K(G, \omega')$ exactly if $\omega'/\omega$ is a coboundary.
:::

::: proof
Let $\varphi_{V, W} \colon V \otimes W \to V \otimes W$ be a natural isomorphism. On $K_a \otimes K_b$, which has dimension $1$, it is a scalar $\beta(a, b) \in K^\times$. For $v \in V_a$ and $w \in W_b$ there are morphisms $K_a \to V$, $1 \mapsto v$, and $K_b \to W$, $1 \mapsto w$. The naturality of $\varphi$ for them gives $\varphi(v \otimes w) = \beta(a, b) \, v \otimes w$. Conversely, each map $\beta \colon G^2 \to K^\times$ gives a natural isomorphism by this formula. The map $\varphi_0 \colon K \to K$ is a scalar $c \neq 0$.

On vectors of degrees $a$, $b$ and $c'$ the equation @eq:mnct-lax-assoc says
$$ \omega(a, b, c') \, \beta(ab, c') \, \beta(a, b) = \beta(a, bc') \, \beta(b, c') \, \omega'(a, b, c') . $$ {#eq:mnct-omega-beta}
Here $F(\alpha)$ on the left is $\alpha^\omega$, and $\alpha^{\omega'}$ on the right belongs to the target. So the equation holds exactly if $\omega'/\omega = \partial(\beta^{-1})$. If such a functor exists, $\omega'/\omega$ is a coboundary.

Conversely, let $\omega'/\omega$ be a coboundary, and write it as $\partial(\beta^{-1})$. We still need the unit equations @eq:mnct-lax-unit, which say $\beta(1, a) c = 1 = \beta(a, 1) c$ for all $a$. Put $b = 1$ in @eq:mnct-omega-beta. Both cocycles are normalized, so $\beta(a, c') \beta(a, 1) = \beta(a, c') \beta(1, c')$. So $\beta(a, 1) = \beta(1, c')$ for all $a$ and $c'$. All these values are one number $b_0$, and $c = b_0^{-1}$ solves the unit equations.
:::

The quotient of the 3-cocycles by the coboundaries is the group cohomology $H^3(G, K^\times)$. We do not use this fact, but it is the reason for the names.

## The sign of the group with two elements

We write $\mathbb{Z}/2 = \{0, 1\}$ with addition. The neutral element is now $0$.

::: proposition prop:mnct-z2 (A sign that cannot be removed)
Let $\omega \colon (\mathbb{Z}/2)^3 \to K^\times$ be the map with $\omega(1, 1, 1) = -1$ and with the value $1$ at the other seven triples. It is a normalized 3-cocycle. If the characteristic of $K$ is not $2$, then $\omega$ is not a coboundary.
:::

::: proof
We have $\omega(a, b, c) = (-1)^{abc}$. For @eq:mnct-cocycle we compare the exponents modulo $2$. Modulo $2$ we may compute with $b + c$ as with a sum of integers. The left-hand side has the exponent
$$ bcd + a(b + c)d + abc = bcd + abd + acd + abc , $$
and the right-hand side has $ab(c + d) + (a + b)cd = abc + abd + acd + bcd$. They are equal. The value at $(a, 0, c)$ is $1$, so $\omega$ is normalized.

Let $\beta \colon (\mathbb{Z}/2)^2 \to K^\times$ be any map. By @eq:mnct-coboundary,
$$ \partial \beta(1, 1, 1) = \frac{\beta(1, 1) \, \beta(1, 0)}{\beta(0, 1) \, \beta(1, 1)} = \frac{\beta(1, 0)}{\beta(0, 1)} , \qquad \partial \beta(1, 0, 1) = \frac{\beta(0, 1) \, \beta(1, 1)}{\beta(1, 1) \, \beta(1, 0)} = \frac{\beta(0, 1)}{\beta(1, 0)} . $$
So $\partial \beta(1, 1, 1) \cdot \partial \beta(1, 0, 1) = 1$ for each coboundary. But $\omega(1, 1, 1) \, \omega(1, 0, 1) = -1$, and $-1 \neq 1$ in $K$.
:::

@fig:mnct-pentagon-z2 shows why this works and $-\alpha$ does not. On the long route the middle edge has the factor $\omega(1, 1 + 1, 1) = \omega(1, 0, 1) = 1$, so only two signs remain, and they cancel.

::: figure fig:mnct-pentagon-z2 {fig=f14-mnct-pentagon-z2 width=0.95}
The pentagon for four vectors of degree $1$ in $\mathbb{Z}/2$, with the cocycle of @prop:mnct-z2. Each corner shows the degrees of the factors, and each edge has its value of $\omega$. The product of the values is $1$ on both routes.
:::

::: example ex:mnct-sixteen (The sixteen equations)
For $\mathbb{Z}/2$ the condition @eq:mnct-cocycle is a list of $2^4 = 16$ equations. For the $\omega$ of @prop:mnct-z2 eleven of them say $1 = 1$ without a sign, and five contain a sign. For $(a, b, c, d) = (0, 1, 1, 1)$, $(1, 0, 1, 1)$, $(1, 1, 0, 1)$ and $(1, 1, 1, 0)$ there is one factor $-1$ on each side. For example, $(1, 1, 0, 1)$ reads
$$ \omega(1, 0, 1) \, \omega(1, 1, 1) \, \omega(1, 1, 0) = \omega(1, 1, 1) \, \omega(0, 0, 1) , \qquad 1 \cdot (-1) \cdot 1 = (-1) \cdot 1 . $$
The equation for $(1, 1, 1, 1)$ is the one in the figure, and it reads $(-1) \cdot 1 \cdot (-1) = 1 \cdot 1$.

There are $2^8 = 256$ functions $(\mathbb{Z}/2)^3 \to \{1, -1\}$. A program tries them all. Exactly $8$ are cocycles, and $2$ of these are normalized: the constant $1$ and $\omega$.
:::

## A program for the pentagon

For a finite group with $n$ elements a computer can check the $n^4$ equations @eq:mnct-cocycle. Let the values of $\omega$ be powers of a root of unity $\zeta$ of order $m$. We store the exponent $w(a, b, c)$ of $\omega(a, b, c) = \zeta^{w(a, b, c)}$ modulo $m$, so products become sums. With the multiplication table `g` of the group, the package `cocycle` computes for each quadruple

```go file=examples/F14/cocycle/cocycle.go region=pentagon
ab, bc, cd := g[a][b], g[b][c], g[c][d]
long = w(a, b, c) + w(a, bc, d) + w(b, c, d)
short = w(ab, c, d) + w(a, b, cd)
```

and it compares `long` and `short` modulo $m$. For $\mathbb{Z}/n$ the carry of the addition gives cocycles that generalize the sign (@exr:mnct-z3).

The categories $\mathsf{Vect}_K(G, \omega)$ have the same objects, morphisms and products as the graded spaces, and only the associators are different. Chapter 2 uses the sign to show that a monoidal category cannot always be made strict on a skeleton. In Chapter 5 the question returns which of them have a natural way to exchange the factors of $V \otimes W$.

::: check chk:mnct-cocycle
1. Write @eq:mnct-cocycle for $\mathbb{Z}/2$ and $(a, b, c, d) = (0, 1, 1, 1)$ with the $\omega$ of @prop:mnct-z2.
2. Why is $\omega$ a coboundary if $K$ has characteristic $2$?
3. Is the constant map $\omega = -1$ on $G^3$ a cocycle? Compare with @sec:mnct-opening.
:::
