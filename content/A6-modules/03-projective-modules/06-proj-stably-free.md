---
title: Stably free modules
---

## Free after adding a free module

::: definition def:proj-stably-free (Stably free module)
A left $R$-module $P$ is a **stably free module** when $P \oplus R^m \cong R^n$ for some $m$ and $n$.
:::

::: lean def:proj-stably-free
:::

A free module of finite rank is stably free, with $m = 0$, and a stably free module is projective, as a direct summand of $R^n$. The ideal $I$ of @sec:proj-ideal is projective and not stably free. By part 3 of @thm:proj-steinitz, applied to $I \oplus R^m = R^{(m + 1) - 1} \oplus I$ and $R^n = R^{n - 1} \oplus R$, an isomorphism $I \oplus R^m \cong R^n$ would need $n = m + 1$ and $I = \lambda R$, and $I$ is not principal. So the three classes are different:
$$ \text{free of finite rank} \subsetneq \text{stably free} \subsetneq \text{finitely generated projective} , $$
and this section shows that the first inclusion is strict.

Over a commutative ring $R$, a row $a = (a_1, \dots, a_n)$ is unimodular when $a_1b_1 + \cdots + a_nb_n = 1$ for some $b_1, \dots, b_n \in R$. Then the map $a: R^n \to R$, $v \mapsto a_1v_1 + \cdots + a_nv_n$, is onto, and $r \mapsto rb$, with $b$ the column of the $b_i$, is a section of it, since $a(rb) = r$. By the splitting lemma,
$$ \ker a \oplus R \cong R^n . $$ {#eq:proj-unimodular}
So the kernel of a unimodular row is stably free. For $n = 2$ it is free, with the basis $(-a_2, a_1)$ (@exr:proj-length-two). For $n = 3$ it need not be.

## The tangent vectors on the sphere

Let $R = \mathbb{R}[x, y, z]/(x^2 + y^2 + z^2 - 1)$. Each element of $R$ is a polynomial function on the sphere $S^2 = \{p \in \mathbb{R}^3 : |p| = 1\}$, since the polynomial $x^2 + y^2 + z^2 - 1$ is $0$ on $S^2$. The row $w = (x, y, z)$ is unimodular, with $b = w$, since $x^2 + y^2 + z^2 = 1$ in $R$. Let $K$ be the kernel of $w: R^3 \to R$. An element $u = (u_1, u_2, u_3)$ of $K$ satisfies $xu_1 + yu_2 + zu_3 = 0$, so at each point $p$ of the sphere the vector $u(p)$ is orthogonal to $p$. So $K$ is a module of tangent vector fields on the sphere, with polynomial coordinates.

::: proposition prop:proj-sphere (The tangent module of the sphere) {lean="none: the proof needs the hairy ball theorem, which Mathlib does not have"}
Let $R$, $w$ and $K$ be as above. Then $R^3 = K \oplus Rw$, so $K \oplus R \cong R^3$ and $K$ is stably free. The module $K$ is not free.
:::

::: proof
The first part is @eq:proj-unimodular with $b = w$: each $v \in R^3$ is $(v - (w \cdot v)w) + (w \cdot v)w$, with the first term in $K$.

Suppose that $K$ is free. It is finitely generated, as a quotient of $R^3$, so a basis of $K$ is finite, say with $m$ elements. Then $R^{m + 1} \cong R^3$, and $m = 2$ since commutative rings have invariant basis number (@cor:lmod-ibn-commutative). Let $u$, $v$ be a basis of $K$. Each constant vector $c \in \mathbb{R}^3$ is an element of $R^3 = K \oplus Rw$, so $c = \alpha u + \beta v + \gamma w$ with $\alpha, \beta, \gamma \in R$. At a point $p$ of the sphere this reads $c = \alpha(p)u(p) + \beta(p)v(p) + \gamma(p)p$. So the three vectors $u(p)$, $v(p)$ and $p$ span $\mathbb{R}^3$, and in particular $u(p) \neq 0$. Then $p \mapsto u(p)$ is a tangent vector field on $S^2$ that is nowhere $0$, and its coordinates are polynomials, so it is smooth. The hairy ball theorem says that there is no such field. So $K$ is not free.
:::

The hairy ball theorem is a result of topology, which G3 proves from the Poincaré-Hopf theorem; we use it here without proof. @fig:proj-sphere draws the module.

::: figure fig:proj-sphere {fig=a6-proj-sphere width=0.9}
Let $R = \mathbb{R}[x, y, z]/(x^2 + y^2 + z^2 - 1)$. The kernel $K$ of $(x\ y\ z): R^3 \to R$ is the module of polynomial tangent vector fields on the sphere. The map $r \mapsto r(x, y, z)$ splits the sequence, so $K \oplus R \cong R^3$ and $K$ is stably free. The hairy ball theorem shows that $K$ is not free.
:::

The same module gives the idempotents promised in @sec:proj-idempotents. Let $w$ also stand for the column $(x, y, z)^{\mathsf{T}}$, and let $e = ww^{\mathsf{T}} \in M_3(R)$. Then $e^2 = w(w^{\mathsf{T}}w)w^{\mathsf{T}} = e$, the image $eR^3 = Rw$ is isomorphic to $R$, and the kernel is $K$. The idempotent $f = \operatorname{diag}(1, 0, 0)$ has the image $R$ too, and the kernel $R^2$. Since $K \not\cong R^2$, the idempotents $e$ and $f$ are not conjugate in $M_3(R)$.

## The Quillen-Suslin theorem

Over the polynomial ring $\mathbb{R}[x, y, z]$ itself no such example exists. Serre asked in 1955 whether every finitely generated projective module over a polynomial ring $k[x_1, \dots, x_n]$ over a field is free [@serre1955]. Quillen and Suslin answered the question in 1976, independently and by different methods [@quillen1976; @suslin1976].

::: theorem thm:proj-quillen-suslin (Quillen-Suslin) {lean="none: the Quillen-Suslin theorem is not in Mathlib"}
Let $k$ be a field. Every finitely generated projective module over $k[x_1, \dots, x_n]$ is free.
:::

We state it without proof. For $n = 1$ it is @thm:proj-pid-free. For larger $n$ it says that the phenomenon of the sphere needs the relation $x^2 + y^2 + z^2 = 1$. In the polynomial ring, a unimodular row is the first row of an invertible matrix, and its kernel is free (@exr:proj-unimodular-completion).

::: check chk:proj-stably-free
1. Over $R = \mathbb{Z}$, is the row $(2, 3)$ unimodular? Find a basis of its kernel.
2. Show that $R \oplus R \oplus K \cong R^4$ for the module $K$ of @prop:proj-sphere.
3. Over $R = \mathbb{Z}/6$, is the projective module $3R$ stably free?
:::
