---
title: Hypersurfaces are enough
---

## Projecting a space curve

Let $\operatorname{char} k \ne 2$ and let $X \subseteq \mathbb{A}^3$ be the curve $y^2 = x + 1$, $z^2 = x - 1$. Project it to a plane by $(x, y, z) \mapsto (x, u)$ with $u = y + z$. We have $u^2 = 2x + 2yz$ and $(yz)^2 = x^2 - 1$. So $(u^2 - 2x)^2 = 4(x^2 - 1)$, that is,
$$ u^4 - 4xu^2 + 4 = 0 . $$ {#eq:vdim-plane-model}
On $X$ we have $(y + z)(y - z) = 2$, so $u \ne 0$ and
$$ y = \tfrac12\Bigl( u + \frac2u \Bigr) , \qquad z = \tfrac12\Bigl( u - \frac2u \Bigr) . $$
So no information is lost: the space curve is isomorphic to the plane curve @eq:vdim-plane-model. In general we lose a little on a smaller closed set. But every irreducible variety is birational to a hypersurface.

## Separable extensions

The proof uses the primitive element theorem, and this needs a separable extension. Here is an example of what can go wrong in characteristic $p$. Take the line with the function field $k(y)$, and let $x = y^p$. Then $x$ is a transcendence basis of $k(y)$ over $k$, but $k(y)$ is not separable over $k(x)$. The other choice $y$ is a good one. A good choice always exists.

::: lemma lem:vdim-separating (A separating transcendence basis) {lean="none: Mathlib has separable extensions and transcendence bases, but not a separating transcendence basis chosen among the generators over a perfect field"}
Let $k$ be a perfect field and $K = k(a_1, \dots, a_m)$ a finitely generated extension field. Then some of the elements $a_i$ form a transcendence basis of $K$ over $k$ such that $K$ is a finite separable extension of the field that they generate over $k$.
:::

::: proof
Induction on $m$. For $m = 0$ take the empty set. If $a_1, \dots, a_m$ are algebraically independent, take all of them. Otherwise let $G \in k[T_1, \dots, T_m]$ be a nonzero polynomial of smallest total degree with $G(a_1, \dots, a_m) = 0$. We claim that $\partial G/\partial T_i \ne 0$ for some $i$.

Suppose that all partial derivatives are $0$. Since $G$ is not constant, this is impossible in characteristic $0$. In characteristic $p$ all exponents in $G$ are divisible by $p$. The field $k$ is perfect, so all coefficients of $G$ are $p$th powers (A5, @thm:sepn-perfect-fields). Hence $G = H^p$ for a polynomial $H$ over $k$. Then $H(a_1, \dots, a_m) = 0$ and $H$ has a smaller degree than $G$, a contradiction.

Let $\partial G/\partial T_i \ne 0$, and let $L$ be the field generated over $k$ by all $a_j$ with $j \ne i$. The polynomial $g(T) = G(a_1, \dots, T, \dots, a_m) \in L[T]$, with $T$ in the place $i$, vanishes at $a_i$. Its derivative at $a_i$ is $(\partial G/\partial T_i)(a_1, \dots, a_m)$. This is not $0$, because $\partial G/\partial T_i$ is nonzero and has a smaller degree than $G$. So $a_i$ is a simple root of $g$. The minimal polynomial of $a_i$ over $L$ divides $g$, so $a_i$ is a simple root of it too, and $a_i$ is separable over $L$. By induction some of the $a_j$ with $j \ne i$ form a transcendence basis of $L$ over $k$ such that $L$ is finite and separable over the field $E$ that they generate. Then $K = L(a_i)$ is finite and separable over $E$ (A5, @cor:sepn-separable-tower).
:::

An algebraically closed field is perfect (A5, @def:sepn-perfect), so the lemma holds for our $k$.

::: theorem thm:vdim-hypersurface-model (Every variety is birational to a hypersurface) {lean="none: Mathlib has no birational equivalence of varieties and no primitive element theorem combined with a separating transcendence basis"}
Let $X$ be an irreducible quasi-projective variety of dimension $r$. Then $X$ is birational to an irreducible hypersurface in $\mathbb{A}^{r + 1}$, and to one in $\mathbb{P}^{r + 1}$.
:::

::: proof
The field $K = k(X)$ is finitely generated over $k$. By @lem:vdim-separating there is a transcendence basis $t_1, \dots, t_r$ of $K$ over $k$ such that $K$ is finite and separable over $E = k(t_1, \dots, t_r)$. By the primitive element theorem $K = E(u)$ for some $u \in K$ (A5, @thm:sepn-primitive-element).

Multiply the minimal polynomial of $u$ over $E$ by a common denominator, and divide it by the common factors of its coefficients. We get a polynomial $G \in k[t_1, \dots, t_r][T]$ with $G(u) = 0$. It is irreducible over $E$, and its coefficients have no common factor. By Gauss's lemma it is irreducible in $k[t_1, \dots, t_r, T]$. So $Y = V(G) \subseteq \mathbb{A}^{r + 1}$ is an irreducible hypersurface (@prop:avar-hypersurface).

Consider the homomorphism $k[t_1, \dots, t_r, T] \to K$ with $T \mapsto u$. If $H$ is in its kernel, then $G$ divides $H$ in $E[T]$, and by Gauss's lemma also in $k[t_1, \dots, t_r, T]$. So the kernel is $(G)$, and $k[Y]$ is isomorphic to the subring $k[t_1, \dots, t_r, u]$ of $K$. This ring has the field of fractions $E(u) = K$. So $k(Y) \cong k(X)$, and $X$ and $Y$ are birational (@cor:mrat-birational). For $\mathbb{P}^{r + 1}$ take the projective closure of $Y$, which is a hypersurface by @cor:pvar-hypersurface-closure.
:::

In particular every irreducible curve is birational to a plane curve. The theorem reduces many questions about a general point of $X$ to one equation. Chapter 5 uses it to show that most points of a variety are smooth. It does not say that $X$ is isomorphic to a hypersurface, and another choice of $u$ can give another hypersurface. The line and the cusp $y^2 = x^3$ are both models of the curve with the function field $k(t)$, and they are not isomorphic (@ex:avar-cusp).

::: check chk:vdim-hypersurface-model
1. Which plane curve do you get from the curve $y^2 = x + 1$, $z^2 = x - 1$ if you project by $(x, y, z) \mapsto (y, z)$?
2. Let $\operatorname{char} k = p$. Which of the elements $a_1 = t^p$ and $a_2 = t^{p + 1}$ of $k(t)$ form a separating transcendence basis as in @lem:vdim-separating?
3. Where does the proof of @thm:vdim-hypersurface-model use that $K$ is separable over $E$?
:::
