---
title: Isogenies
---

Throughout the chapter $K$ is a field of characteristic $p \neq 2$, with $p = 0$ allowed, and $\overline{K}$ is an algebraic closure of $K$. An elliptic curve over $K$ will be given by an equation
$$ E : \ y^2 = f(x) , \qquad f(x) = x^3 + a_2x^2 + a_4x + a_6 \in K[x] , $$ {#eq:isog-curve}
where $f$ has three distinct roots in $\overline{K}$. Completing the square in $y$ is an admissible change (@def:glaw-change) when $p \neq 2$, so every curve of @def:glaw-elliptic-curve has such an equation. The short form $y^2 = x^3 + ax + b$ and the form $y^2 = x^3 + ax^2 + bx$ of Chapter 4 are special cases. Characteristic 2 needs the long Weierstrass form, and we leave it to [@silverman2009, Chapter III].

## Rational maps

The function field $\overline{K}(E)$ is the field of fractions of $\overline{K}[x, y]/(y^2 - f(x))$, as in @cor:cubc-function-field. Since $f$ has distinct roots, it is not a square in $\overline{K}(x)$. So $\overline{K}(E) = \overline{K}(x)(y)$ has degree 2 over $\overline{K}(x)$, and each $h \in \overline{K}(E)$ is $h = a + by$ for unique $a, b \in \overline{K}(x)$. At a point $P = (x_0, y_0)$ where $a$ and $b$ are defined we put $h(P) = a(x_0) + b(x_0)y_0$.

A nonzero $h$ vanishes at only finitely many points. Indeed $N = a^2 - b^2f$ is not zero, since $f$ is not a square, and $h(P) = 0$ gives $N(x_0) = h(P)\,(a(x_0) - b(x_0)y_0) = 0$. So $x_0$ is one of the finitely many roots of the numerator of $N$, and each root gives at most two points.

Let $E' : y^2 = g(x)$ be a second curve of the form @eq:isog-curve. A *rational map* $\phi : E \to E'$ is a pair $(R_1, R_2)$ of elements of $\overline{K}(E)$ with $R_2^2 = g(R_1)$. It sends $P$ to $(R_1(P), R_2(P))$ wherever both are defined, and this point lies on $E'$. We take on credit that the map extends to all of $E(\overline{K})$, with values in $E'(\overline{K})$ [@silverman2009, Proposition II.2.1]. By the last paragraph, two rational maps that agree at infinitely many points are equal. A constant map is a rational map; the map with value $O'$ everywhere counts as constant. The map is *defined over* $K$ when $R_1, R_2 \in K(E)$.

::: definition def:isog-isogeny (Isogeny)
Let $E$ and $E'$ be elliptic curves over $K$. An **isogeny** $\phi : E \to E'$ is a rational map that is not constant and sends $O$ to $O'$. The curves are *isogenous* when there is an isogeny from $E$ to $E'$. An isogeny from $E$ to itself is an *endomorphism* of $E$.
:::

Here are the first examples. Each of them sends $O$ to $O$.

1. For an integer $n \neq 0$, the **multiplication-by-n map** $[n] : E \to E$ sends $P$ to $nP$. The addition formulas of @prop:glaw-formulas show that it is a rational map. It is not constant. For odd $n$ it fixes the three points $(e, 0)$ of order 2, where $e$ is a root of $f$. For $n = 2$ the first coordinate of $2P$ is a rational function of $x$ that is not constant (@sec:isog-degree). A composite of nonconstant maps is not constant, as we show there, and $[n] = [-1]^c[2]^k[m]$ with $m$ odd. Its kernel is the group $E[n]$ of points with $nP = O$ (@def:tors-torsion-point).
2. For $E$ over $\mathbb{F}_q$, the Frobenius endomorphism $\varphi(x, y) = (x^q, y^q)$ of @def:ecff-frobenius is an endomorphism.
3. The map $\phi$ of @prop:mord-two-isogeny is an isogeny from $y^2 = x^3 + ax^2 + bx$ to $\bar{E}$, and its partner $\psi$ goes back. For $y^2 = x^3 - x$, where $a = 0$ and $b = -1$, the map is $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ onto $y^2 = x^3 + 4x$ (@fig:isog-opening).
4. If $K$ contains a square root $i$ of $-1$, then $[i](x, y) = (-x, iy)$ is an endomorphism of $y^2 = x^3 - x$, since $(iy)^2 = -(x^3 - x) = (-x)^3 - (-x)$.

A translation $P \mapsto P + T$ with $T \neq O$ is a rational map that is not an isogeny, since it moves $O$. The definition asks only that $O$ go to $O'$. It does not ask that $\phi$ respect addition, and the next theorem says that this comes for free.

::: theorem thm:isog-homomorphism (Isogenies are homomorphisms)
Let $\phi : E \to E'$ be an isogeny. Then $\phi(P + Q) = \phi(P) + \phi(Q)$ for all $P, Q \in E(\overline{K})$.
:::

We do not prove the theorem in general; see [@silverman2009, Theorem III.4.8]. The proof there uses the divisor class group of the curve. For a curve over a subfield of $\mathbb{C}$ there is a proof through the torus of Chapter 8, which @exr:isog-homomorphism-tori asks for. In all our examples the homomorphism property is visible. For $[n]$ and $\varphi$ it holds by @prop:ecff-frobenius-hom, for the 2-isogeny by @prop:mord-two-isogeny, and $[i]$ is a homomorphism because it is a linear change of coordinates that maps $E$ to itself and fixes $O$, so it takes lines to lines.

The *kernel* of $\phi$ is $\ker \phi = \{P \in E(\overline{K}) : \phi(P) = O'\}$, a subgroup by the theorem. So the isogenies are the nonzero homomorphisms $E(\overline{K}) \to E'(\overline{K})$ given by rational functions, and the endomorphisms of Chapter 6 are the endomorphisms here together with $0$. The sum $\phi + \psi$ of two isogenies, given by $P \mapsto \phi(P) + \psi(P)$, is a rational map that sends $O$ to $O'$. It is an isogeny unless it is the zero map. We write $\operatorname{Hom}(E, E')$ for the group of isogenies $E \to E'$ together with $0$. Composition of isogenies is again an isogeny, by @sec:isog-degree. As in Chapter 6 we write $n$ for $[n]$ and $\psi\phi$ for $\psi \circ \phi$.

## The shape of an isogeny

The next lemma proves what Chapter 6 promised: the first coordinate of $\phi(P)$ is a rational function of $x(P)$ alone.

::: lemma lem:isog-form (The form of an isogeny)
Let $\phi : E \to E'$ be an isogeny between curves $y^2 = f(x)$ and $y^2 = g(x)$. Then there are $r, s \in \overline{K}(x)$, with $r$ not constant and $s \neq 0$, such that
$$ \phi(x, y) = \bigl(r(x), \ y\,s(x)\bigr) , \qquad f(x)\,s(x)^2 = g(r(x)) . $$ {#eq:isog-form}
:::

::: proof
Let $\sigma$ be the automorphism $a + by \mapsto a - by$ of $\overline{K}(E)$ over $\overline{K}(x)$. In coordinates, $h \circ [-1] = \sigma(h)$, since $-(x, y) = (x, -y)$. Write $\phi = (R_1, R_2)$. Since $\phi$ is a homomorphism by @thm:isog-homomorphism, $\phi(-P) = -\phi(P)$ for all $P$. Comparing coordinates at all but finitely many points gives $\sigma(R_1) = R_1$ and $\sigma(R_2) = -R_2$. Writing $R_1 = a + by$, the first equation says $b = 0$, so $R_1 = r(x)$. The second says that $R_2$ has no part in $\overline{K}(x)$, so $R_2 = y\,s(x)$. The relation $R_2^2 = g(R_1)$ becomes $f s^2 = g(r)$.

If $s = 0$, then $g(r) = 0$, so $r$ is a root of $g$ and $\phi$ is constant. If $r$ is a constant $c$, then $f s^2 = g(c)$ is a constant. Then $f$ would be a constant times a square in $\overline{K}(x)$ unless $s = 0$, which we have excluded. So $r$ is not constant and $s \neq 0$.
:::

For the isogeny $\phi$ of $y^2 = x^3 - x$ above, $r = (x^2 - 1)/x$ and $s = (x^2 + 1)/x^2$. Its kernel is $\{O, T\}$ with $T = (0, 0)$, the point where $r$ has a pole. The point $P = (2, \sqrt6)$ on the branch and $P + T = (-\tfrac12, \tfrac{\sqrt6}{4})$ on the oval both go to $(\tfrac32, \tfrac54\sqrt6)$. That is what a homomorphism with kernel $\{O, T\}$ must do.

Each of the three points of order 2 of $y^2 = x^3 - x$ is the kernel of an isogeny of this kind, onto three different curves (@fig:isog-kernel). Section 9.3 gives the formulas, and @sec:isog-dual shows that the kernel fixes the curve up to isomorphism.

::: figure fig:isog-kernel {fig=t4-isog-kernel width=0.85}
The real points of $y^2 = x^3 - x$ and its three points of order 2, $T_1 = (-1, 0)$, $T_2 = (0, 0)$ and $T_3 = (1, 0)$. The fourth point of $E[2]$ is $O$, at infinity. The subgroup $\{O, T_k\}$ is the kernel of an isogeny of degree 2 onto the curve named beside $T_k$: $y^2 = x^3 - 11x + 14$, $y^2 = x^3 + 4x$ and $y^2 = x^3 - 11x - 14$. The first and the last have $j = 287496$, and the middle one has $j = 1728$.
:::

::: check chk:isog-isogenies
1. Is $(x, y) \mapsto (x + 1, y)$ an isogeny from $y^2 = x^3 - x$ to $y^2 = (x - 1)^3 - (x - 1)$? Is it an isomorphism of curves?
2. Find $r$ and $s$ of @lem:isog-form for $[-1]$ and for $[i]$ on $y^2 = x^3 - x$.
3. Why is a constant map $E \to E'$ with value $O'$ not an isogeny, although it is a homomorphism?
:::
