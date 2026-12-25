---
title: Brauer characters
---

The trace of a $k[G]$-module is a poor invariant in characteristic $p$. For example, the trace of $1$ on $k^p$ is $0$. Brauer lifted the eigenvalues to $\mathbb{C}$ and added them there.

## Lifting roots of unity

Let $|G| = n = p^am$ with $p \nmid m$, and let $\zeta = e^{2\pi i/n}$. Let $P$ be the monic polynomial of least degree over $\mathbb{Q}$ with $P(\zeta) = 0$. It has integer coefficients by @prop:bpq-rational. Let $f$ be a monic irreducible factor of $P$ modulo $p$, and let $F = \mathbb{F}_p[x]/(f)$. We fix this choice for the rest of the chapter.

Each element of $\mathbb{Z}[\zeta]$ is $h(\zeta)$ for some $h \in \mathbb{Z}[x]$. Put $\theta(h(\zeta)) = \bar h(\bar x)$, where $\bar h$ is $h$ modulo $p$ and $\bar x$ is the class of $x$ in $F$. This is well defined. If $h(\zeta) = 0$, then $P$ divides $h$, and since $P$ is monic the quotient is in $\mathbb{Z}[x]$. So $f$ divides $\bar h$. Thus $\theta: \mathbb{Z}[\zeta] \to F$ is a surjective ring map. Let $\mathfrak{p}$ be its kernel, and let $R$ be the set of the $a/b$ with $a, b \in \mathbb{Z}[\zeta]$ and $b \notin \mathfrak{p}$. Then $\theta(a/b) = \theta(a)/\theta(b)$ extends $\theta$ to $R$.

Let $\mu_m$ be the group of complex $m$th roots of unity. Then $\theta$ is injective on $\mu_m$. Indeed, $\prod_{j=1}^{m-1}(1 - \zeta_m^j) = m$, the value at $1$ of $(x^m - 1)/(x - 1)$, where $\zeta_m = \zeta^{p^a}$. Since $\theta(m) \ne 0$, no factor $1 - \zeta_m^j$ is in $\mathfrak{p}$, so $\theta(\zeta_m^i) \ne \theta(\zeta_m^{i+j})$ for $0 < j < m$. So $F$ has $m$ distinct roots of $x^m - 1$, the images $\theta(\mu_m)$. Let $\iota$ be the inverse of $\theta: \mu_m \to \theta(\mu_m)$.

Here $p$ need not divide $|G|$. For $|G| = 7$, $\Phi_7 \equiv (x^3 + x + 1)(x^3 + x^2 + 1)$ modulo $2$, in line with @prop:irrt-cyclotomic-mod-q, since $2$ has the order $3$ modulo $7$. With $f = x^3 + x + 1$ we get $F = \mathbb{F}_8$, and $\iota$ sends $\bar x^j$ to $\zeta^j$ (@fig:modr-lift).

::: figure fig:modr-lift {fig=a8-modr-lift width=0.9}
The seven roots of $x^7 - 1$ in $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$, written as bit vectors, matched with the seventh roots of unity on the circle by $\bar x^j \mapsto \zeta^j$.
:::

## The Brauer character

Let $k$ be a field that contains $F$. Let $V$ be a $k[G]$-module and let $g$ be $p$-regular. The order of $g$ divides $m$, so $\rho(g)$ is a root of $x^m - 1$. This polynomial has $m$ distinct roots in $F$. So $\rho(g)$ is diagonalizable, with eigenvalues $\lambda_1, \dots, \lambda_d$ in $\theta(\mu_m)$.

::: definition def:modr-brauer-character (Brauer character)
The **Brauer character** of $V$ is the function $\varphi_V(g) = \iota(\lambda_1) + \dots + \iota(\lambda_d)$ on the $p$-regular elements of $G$.
:::

::: lean def:modr-brauer-character
:::

It is a class function with $\varphi_V(1) = \dim V$. A submodule $U$ gives a basis in which $\rho(g)$ is block triangular, so $\varphi_V = \varphi_U + \varphi_{V/U}$. So $\varphi_V$ is the sum of the Brauer characters of the composition factors. A module over a subfield of $F$, such as $\mathbb{F}_p$, first has its scalars extended to $F$.

For $G = C_7 = \langle g \rangle$ and $p = 2$, the module $F$, with $g$ acting as $\bar x$, gives $\varphi(g^j) = \zeta^j$. The same space $F$ over $\mathbb{F}_2$ is a simple $\mathbb{F}_2[G]$-module of dimension $3$. Over $F$, $g$ has the eigenvalues $\bar x$, $\bar x^2$ and $\bar x^4$, so $\varphi(g) = \zeta + \zeta^2 + \zeta^4 = (-1 + i\sqrt 7)/2$. The module is defined over $\mathbb{F}_2$, and its Brauer character is not real.

## Reduction modulo p

A representation $\rho: G \to \mathrm{GL}_d(\mathbb{C})$ can be given by matrices with entries in $R$. This rests on two facts that we do not prove [@serre1977, Parts II and III]. First, $\rho$ is equivalent to a representation over $\mathbb{Q}(\zeta)$. Second, the $\mathbb{Q}(\zeta)$-space then has a basis whose $R$-span is stable under $G$.

::: definition def:modr-reduction (Reduction modulo p)
Let $\rho$ have its matrices in $\mathrm{GL}_d(R)$. Then $\bar\rho = \theta \circ \rho: G \to \mathrm{GL}_d(F)$ is a **reduction modulo p of a representation** $\rho$. Its module is $F^d$, or $k^d$ for $k \supseteq F$.
:::

::: lean def:modr-reduction
:::

::: proposition prop:modr-reduction-character (The Brauer character of a reduction) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
For each $p$-regular $g$, $\varphi_{\bar\rho}(g) = \chi_\rho(g)$.
:::

::: proof
The characteristic polynomial of $\rho(g)$ is $c(x) = \prod_i(x - \varepsilon_i)$ with $\varepsilon_i \in \mu_m$, and its coefficients are in $R$. Apply $\theta$ to them. Since $\theta$ is a ring map, the result is the characteristic polynomial of $\bar\rho(g)$, and it is $\prod_i(x - \theta(\varepsilon_i))$. So the eigenvalues of $\bar\rho(g)$ are the $\theta(\varepsilon_i)$, and $\varphi_{\bar\rho}(g) = \sum_i\varepsilon_i = \chi_\rho(g)$.
:::

A representation has many $R$-forms, and their reductions need not be isomorphic. For $C_2$ and $p = 2$, the trivial module plus the sign module and the permutation module of $\mathbb{Z}^2$ are two $R$-forms of $1 + \operatorname{sgn}$. Their reductions are $k \oplus k$ and $J_2$. The composition factors agree.

::: theorem thm:modr-brauer-nesbitt (Brauer and Nesbitt) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
Let $k \supseteq F$ be algebraically closed. The Brauer characters of the simple $k[G]$-modules are linearly independent over $\mathbb{C}$. So two $k[G]$-modules have the same composition factors exactly when they have the same Brauer character.
:::

We use it without proof. @exr:modr-brauer-nesbitt guides a proof. With @prop:modr-reduction-character, the composition factors of $\bar\rho$ depend only on $\chi_\rho$.

Over $\mathbb{R}$ an irreducible character can need the quaternions to be realized (Chapter 10 of this volume explains the Schur index). Over a finite field this cannot happen. The endomorphism ring of a simple $\mathbb{F}_q[G]$-module is a finite division ring, so it is a field by @thm:csa-little-wedderburn. So every factor of $\mathbb{F}_q[G]/J$ in @thm:artw-artin-wedderburn is a matrix ring over a finite field.

::: check chk:modr-brauer
1. Let each element of $C_7$ act as the identity on $V = \mathbb{F}_2^2$. Find $\varphi_V(1)$ and the trace of $1$ on $V$.
2. For $p = 3$ and $|G| = 8$, which field $F$ arises?
3. If $p \nmid |G|$, on which elements of $G$ is a Brauer character defined, and what does @prop:modr-reduction-character give there?
:::
