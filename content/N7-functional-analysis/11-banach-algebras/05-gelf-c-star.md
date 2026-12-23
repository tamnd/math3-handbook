---
title: "$C^*$-algebras"
---

The Gelfand transform of $\ell^1(\mathbb{Z})$ is not onto $C(\mathbb{T})$, since a continuous function need not have an absolutely convergent Fourier series. Its norm is also smaller than the norm of $\ell^1(\mathbb{Z})$ for most elements. This section adds an involution and finds the algebras for which the transform is an isometry onto all of $C(\Delta(A))$.

::: definition def:gelf-c-star (C*-algebra)
An involution on a Banach algebra $A$ with unit is a map $a \mapsto a^*$ of $A$ to itself such that
$$ (a + b)^* = a^* + b^* , \quad (z a)^* = \overline{z} \, a^* , \quad (a b)^* = b^* a^* , \quad a^{**} = a $$
for all $a, b \in A$ and $z \in \mathbb{C}$. A **Banach *-algebra** is a Banach algebra with unit and an involution with $\lVert a^* \rVert = \lVert a \rVert$ for each $a$. A **C*-algebra** is a Banach *-algebra in which
$$ \lVert a^* a \rVert = \lVert a \rVert^2 \qquad (a \in A) . $$ {#eq:gelf-c-star}
:::

::: lean def:gelf-c-star
:::

An element $a$ is self-adjoint if $a^* = a$, normal if $a^* a = a a^*$, and unitary if $a^* a = a a^* = 1$. The unit is self-adjoint, since $1^*$ is a unit: $1^* a = (a^* 1)^* = a$, and in the same way $a 1^* = a$. Each $a$ is $a = h + i k$ with the self-adjoint elements
$$ h = \tfrac12 (a + a^*) , \qquad k = \tfrac{1}{2 i} (a - a^*) . $$
If $a$ is invertible, then $a^*$ is invertible, with $(a^*)^{-1} = (a^{-1})^*$. So $\sigma(a^*) = \{ \overline{z} : z \in \sigma(a) \}$.

## Examples

1. For a Hilbert space $H \ne \{0\}$, $B(H)$ with the Hilbert adjoint $T \mapsto T^*$ of Chapter 8 is a C*-algebra. The identities of an involution hold by @thm:sptr-adjoint, which also gives $\lVert T^* \rVert = \lVert T \rVert$ and $\lVert T^* T \rVert = \lVert T \rVert^2$.
2. A closed subalgebra of $B(H)$ that contains $I$ and contains $T^*$ with each $T$ is a C*-algebra, with the same norm and involution. For instance, for $T \in B(H)$ let $C^*(T)$ be the smallest closed subalgebra of $B(H)$ that contains $I$, $T$ and $T^*$. It is the closure of the set of the polynomials in $T$ and $T^*$.
3. For a compact Hausdorff space $K$, $C(K)$ with $f^* = \overline{f}$ is a commutative C*-algebra (@exr:gelf-c-star-ck).
4. On $\ell^1(\mathbb{Z})$, $(x^*)_n = \overline{x_{-n}}$ defines an involution with $\lVert x^* \rVert_1 = \lVert x \rVert_1$. In terms of $W$, it sends $f$ to $\overline{f}$. So $\ell^1(\mathbb{Z})$ is a Banach *-algebra. It is not a C*-algebra (@exr:gelf-c-star-ck).

In example 2, if $T$ is normal, then each polynomial in $T$ and $T^*$ commutes with each other one, so $C^*(T)$ is commutative. The self-adjoint, normal and unitary elements of $B(H)$ are the [[self-adjoint-operator|self-adjoint]], [[normal-operator|normal]] and [[unitary-operator|unitary]] operators.

## The spectrum in a $C^*$-algebra

For self-adjoint operators, @thm:sptr-self-adjoint showed that the spectrum is real, and @thm:sptr-normal-radius that $r(T) = \lVert T \rVert$ for a normal $T$. Both facts hold in each C*-algebra. The proofs use only @eq:gelf-c-star.

::: proposition prop:gelf-self-adjoint-real (Self-adjoint and normal elements)
Let $A$ be a C*-algebra.

1. If $h \in A$ is self-adjoint, then $\sigma(h) \subseteq \mathbb{R}$.
2. If $a \in A$ is normal, then $r(a) = \lVert a \rVert$.
:::

::: proof
For part 1, let $z = \alpha + i \beta \in \sigma(h)$ with $\alpha, \beta$ real, and let $t \in \mathbb{R}$. Since $(z + i t) - (h + i t) = z - h$, the number $z + i t$ lies in $\sigma(h + i t)$. So by @prop:gelf-spectrum and @eq:gelf-c-star,
$$ |z + i t|^2 \le \lVert h + i t \rVert^2 = \lVert (h - i t)(h + i t) \rVert = \lVert h^2 + t^2 \rVert \le \lVert h \rVert^2 + t^2 . $$
The left side is $\alpha^2 + \beta^2 + 2 \beta t + t^2$. So $\alpha^2 + \beta^2 + 2 \beta t \le \lVert h \rVert^2$ for each real $t$, and this forces $\beta = 0$.

For part 2, let first $h$ be self-adjoint. Then $\lVert h^2 \rVert = \lVert h^* h \rVert = \lVert h \rVert^2$. The powers of $h$ are self-adjoint, so $\lVert h^{2^k} \rVert = \lVert h \rVert^{2^k}$ by induction. Let $a$ be normal, and let $b = a^{2^k}$. Then $b^* b = (a^* a)^{2^k}$, since $a$ and $a^*$ commute, and $a^* a$ is self-adjoint. So
$$ \lVert a^{2^k} \rVert^2 = \lVert (a^* a)^{2^k} \rVert = \lVert a^* a \rVert^{2^k} = \lVert a \rVert^{2^{k+1}} . $$
Along $n = 2^k$, @prop:gelf-radius gives $r(a) = \lVert a \rVert$.
:::

::: lean prop:gelf-self-adjoint-real
:::

Part 2 shows that the norm of a C*-algebra is determined by its algebra: $\lVert a \rVert^2 = \lVert a^* a \rVert = r(a^* a)$, and the spectral radius uses only products and inverses.

## Stone-Weierstrass for complex functions

The theorem of Gelfand and Naimark needs the Stone-Weierstrass theorem for a compact Hausdorff space that need not be metric. N3 proved it for compact metric spaces (@thm:sw-stone-weierstrass). Chapter 7 proved it for each compact Hausdorff space $K$ and real scalars (@thm:wtop-de-branges). We pass to complex scalars. A subalgebra $\mathcal{B}$ of $C(K)$ is self-adjoint if $\overline{f} \in \mathcal{B}$ for each $f \in \mathcal{B}$.

::: lemma lem:gelf-complex-sw (Complex Stone-Weierstrass)
Let $K$ be a compact Hausdorff space, and let $\mathcal{B}$ be a self-adjoint subalgebra of the complex $C(K)$ that contains the constants and separates the points of $K$. Then $\mathcal{B}$ is dense in $C(K)$.
:::

::: proof
Let $\mathcal{B}_{\mathbb{R}}$ be the set of the real functions in $\mathcal{B}$. It is a real subalgebra of the real $C(K)$, and it contains the real constants. For $f \in \mathcal{B}$, $\operatorname{Re} f = \frac12 (f + \overline{f})$ and $\operatorname{Im} f = \operatorname{Re}(- i f)$ lie in $\mathcal{B}_{\mathbb{R}}$. If $f(s) \ne f(t)$, then $\operatorname{Re} f$ or $\operatorname{Im} f$ takes different values at $s$ and $t$. So $\mathcal{B}_{\mathbb{R}}$ separates points, and it is dense in the real $C(K)$ by @thm:wtop-de-branges. Let $g \in C(K)$ and $\varepsilon > 0$. Take $u, v \in \mathcal{B}_{\mathbb{R}}$ with $\lVert \operatorname{Re} g - u \rVert_\infty < \varepsilon$ and $\lVert \operatorname{Im} g - v \rVert_\infty < \varepsilon$. Then $u + i v \in \mathcal{B}$ and $\lVert g - (u + i v) \rVert_\infty < 2 \varepsilon$.
:::

::: lean lem:gelf-complex-sw
:::

The lemma fails without self-adjointness. The disc algebra contains the constants and separates the points of $\overline{\mathbb{D}}$, since it contains $u(z) = z$. It is closed, and it is not all of $C(\overline{\mathbb{D}})$ (by the same method as in @exr:gelf-not-dense).

## The commutative Gelfand-Naimark theorem

The **commutative Gelfand-Naimark theorem** says that the commutative C*-algebras with unit are exactly the algebras $C(K)$.

::: theorem thm:gelf-naimark (Commutative Gelfand-Naimark)
Let $A$ be a commutative C*-algebra with unit. Then the Gelfand transform $a \mapsto \hat{a}$ is a bijection of $A$ onto $C(\Delta(A))$ that keeps the norm, sends products to products, and satisfies $\widehat{a^*} = \overline{\hat{a}}$.
:::

::: proof
First, $\varphi(a^*) = \overline{\varphi(a)}$ for each character $\varphi$. Write $a = h + i k$ with $h, k$ self-adjoint. By @lem:gelf-character-norm and part 1 of @prop:gelf-self-adjoint-real, $\varphi(h) \in \sigma(h) \subseteq \mathbb{R}$, and $\varphi(k)$ is real too. So $\varphi(a^*) = \varphi(h - i k) = \varphi(h) - i \varphi(k) = \overline{\varphi(a)}$. This is $\widehat{a^*} = \overline{\hat{a}}$.

Each element of $A$ is normal, since $A$ is commutative. By part 3 of @thm:gelf-transform and part 2 of @prop:gelf-self-adjoint-real, $\lVert \hat{a} \rVert_\infty = r(a) = \lVert a \rVert$. So the transform keeps the norm, and it is one to one. Its range $\mathcal{B}$ is complete, so it is closed in $C(\Delta(A))$. By part 1 of @thm:gelf-transform and the first step, $\mathcal{B}$ is a self-adjoint subalgebra that contains the constants. It separates points: if $\varphi \ne \psi$, then $\hat{a}(\varphi) = \varphi(a) \ne \psi(a) = \hat{a}(\psi)$ for some $a$. By @lem:gelf-complex-sw, $\mathcal{B}$ is dense, so $\mathcal{B} = C(\Delta(A))$.
:::

::: lean thm:gelf-naimark
:::

The theorem gives the converse of example 3. Each commutative C*-algebra with unit is $C(K)$ for a compact Hausdorff space $K$, and $K = \Delta(A)$ is determined by the algebra, by @prop:gelf-ck-characters.

::: check chk:gelf-c-star
1. Let $u$ be a unitary element of a C*-algebra. Show that $\lVert u \rVert = 1$ and that $\sigma(u) \subseteq \mathbb{T}$.
2. Show that $\lVert a^* \rVert = \lVert a \rVert$ follows from @eq:gelf-c-star, for $a \ne 0$.
3. In $B(\mathbb{C}^2)$, let $h$ be the self-adjoint matrix with the rows $(0, 1)$ and $(1, 0)$. Find $\sigma(h)$ and check part 2 of @prop:gelf-self-adjoint-real.
:::
