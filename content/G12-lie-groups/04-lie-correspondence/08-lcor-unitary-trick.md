---
title: Weyl's trick
---

The step from $\mathfrak{sl}(2, \mathbb{R})$ to $\mathfrak{sl}(2, \mathbb{C})$ in the last proof works for other real forms too. For the compact form $\mathfrak{su}(n)$ it joins the representations of a compact group to those of a complex one. Weyl used this in 1925.

A representation $\Phi \colon SL(n, \mathbb{C}) \to GL(V)$ on a complex space of finite dimension is holomorphic if the entries of $\Phi(g)$ are holomorphic functions of the entries of $g$, in the sense of @def:gliea-complex-lie-group. This holds exactly if $d\Phi_I$ is complex linear: the differential at $g$ is $gZ \mapsto \Phi(g) \, d\Phi_I(Z)$.

::: proposition prop:lcor-unitary-trick (Representations of $SU(n)$ and of $SL(n, \mathbb{C})$) {lean="none: the proof needs the integration of homomorphisms of Lie algebras, which this library has not stated yet"}
Let $n \ge 2$, and let $V$ be a complex vector space of finite dimension. Restriction and differential give bijections between:

- the holomorphic representations of $SL(n, \mathbb{C})$ on $V$;
- the continuous representations of $SU(n)$ on $V$;
- the complex linear representations of $\mathfrak{sl}(n, \mathbb{C})$ on $V$;
- the real linear representations of $\mathfrak{su}(n)$ on $V$.

Four representations that belong together have the same invariant subspaces. Each representation of these four kinds is a direct sum of irreducible ones.
:::

::: proof
*The algebras.* By @eq:gliea-skew-hermitian each $Z \in \mathfrak{sl}(n, \mathbb{C})$ is $X + iY$ with unique $X, Y \in \mathfrak{su}(n)$. So a real linear representation $\varphi$ of $\mathfrak{su}(n)$ has exactly one complex linear extension $\varphi_{\mathbb{C}}(X + iY) = \varphi(X) + i\varphi(Y)$. It keeps brackets, since both sides of $\varphi_{\mathbb{C}}([Z, Z']) = [\varphi_{\mathbb{C}}(Z), \varphi_{\mathbb{C}}(Z')]$ are complex bilinear and agree for $Z, Z' \in \mathfrak{su}(n)$. So it is a representation of $\mathfrak{sl}(n, \mathbb{C})$.

*The groups.* The group $SU(n)$ is simply connected (@thm:gsub-pi1-classical). So the differential is a bijection from the smooth representations of $SU(n)$ to those of $\mathfrak{su}(n)$ (@thm:lcor-integrate), and each continuous one is smooth (@thm:gexp-continuous-smooth). By @thm:gsub-polar, $SL(n, \mathbb{C})$ is diffeomorphic to the product of $SU(n)$ and a real vector space. So it is simply connected too. Hence each $\varphi_{\mathbb{C}}$ integrates to a representation $\Phi$ of $SL(n, \mathbb{C})$, which is holomorphic since $\varphi_{\mathbb{C}}$ is complex linear. The restriction of $\Phi$ to $SU(n)$ has the differential $\varphi$. So the four sets are in bijection.

*Invariant subspaces.* Let $W \subseteq V$ be a subspace. If a connected group keeps $W$, then its algebra does, by the derivative of $t \mapsto F(\exp tX)w$. If the algebra keeps $W$, then the exponentials do, and they generate the group. And $\varphi$ keeps $W$ exactly if $\varphi_{\mathbb{C}}$ does, because $W$ is a complex subspace. The algebra $\mathfrak{sl}(n, \mathbb{C})$ is semisimple (@ex:kill-semisimple), so by @thm:ssla-weyl its representations are sums of irreducible ones. By the first part of this step the same holds for the other three kinds.
:::

Weyl went in the other direction. For a compact group one gets an invariant inner product by an average over the group, and this gives the complements of invariant subspaces. The proposition carries them to $\mathfrak{sl}(n, \mathbb{C})$. The name "unitary trick" stands for this step.

::: example ex:lcor-su2-reps (The representations of $SU(2)$ and $SO(3)$)
Let $V_m$ be the space of the homogeneous polynomials of degree $m$ in two variables $z_1, z_2$, of dimension $m + 1$. The group $SL(2, \mathbb{C})$ acts by $(gf)(z) = f(g^{-1}z)$, and this is holomorphic. By @prop:lcor-unitary-trick the space $V_m$ is irreducible under $SU(2)$ exactly if it is under $\mathfrak{sl}(2, \mathbb{C})$.

It is. The diagonal matrices $\operatorname{diag}(a, a^{-1})$ act on $z_1^jz_2^{m - j}$ by $a^{m - 2j}$, and these numbers are different for a good $a$. So a nonzero invariant subspace $W$ contains a monomial. The element $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ of the algebra acts by $-z_2\partial/\partial z_1$, and its transpose by $-z_1\partial/\partial z_2$. They lead from one monomial to all others. So $W = V_m$. By @thm:sltw-classification these are all irreducible representations of $\mathfrak{sl}(2, \mathbb{C})$, and so of $SU(2)$.

The element $-1 \in SU(2)$ acts on $V_m$ by $(-1)^m$. By @cor:lcor-descend the representation $V_m$ comes from $SO(3)$ exactly if $m$ is even. So the irreducible complex representations of $SO(3)$ have the dimensions $1, 3, 5, \dots$, one for each.
:::

::: pitfall pit:lcor-holomorphic (Only the holomorphic ones)
The group $SL(2, \mathbb{C})$ has more representations if we do not ask that they are holomorphic. The map $g \mapsto \bar g$ is one on $\mathbb{C}^2$. On $SU(2)$ it is isomorphic to $g \mapsto g$, but on $SL(2, \mathbb{C})$ it is not, because the traces $\overline{\operatorname{tr} g}$ and $\operatorname{tr} g$ are different functions.
:::

::: check chk:lcor-unitary-trick
1. Which steps of the proof need that $SU(n)$ and $SL(n, \mathbb{C})$ are simply connected?
2. Is the proposition true for $U(1)$ and $\mathbb{C}^\times$ in the place of $SU(n)$ and $SL(n, \mathbb{C})$, for the two groups?
3. Which $V_m$ are representations of $SO(3)$ of dimension less than $6$?
:::
