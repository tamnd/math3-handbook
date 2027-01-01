---
title: The Herbrand quotient
---

For a cyclic group the Tate groups of a module are two groups, $\widehat{H}^0$ and $\widehat{H}^1$. Their orders are often hard to find one at a time. The quotient of the two orders is easier. It is multiplicative in exact sequences, it is $1$ for finite modules, and for a lattice it depends only on the real representation. Class field theory uses it for the units and for the ideles, in Chapter 7.

In this section $G$ is cyclic of order $n$ with generator $\sigma$, and $N = N_G$. The letter $h$ denotes the Herbrand quotient, not an element of a subgroup.

::: definition def:tcoh-herbrand (Herbrand quotient) {lean="none: Mathlib has no Herbrand quotient"}
Let $M$ be a $G$-module such that $\widehat{H}^0(G, M)$ and $\widehat{H}^1(G, M)$ are finite. The **Herbrand quotient** of $M$ is
$$ h(M) = \frac{\lvert \widehat{H}^0(G, M) \rvert}{\lvert \widehat{H}^1(G, M) \rvert} = \frac{\lvert M^G/NM \rvert}{\lvert \ker(N)/(\sigma - 1)M \rvert} . $$ {#eq:tcoh-herbrand}
:::

The second form comes from @thm:tcoh-periodic. It does not depend on $\sigma$, since $(\sigma - 1)M = I_GM$ by @eq:tcoh-cyclic-ig. By periodicity, $h(M)$ is also the quotient of the orders of $\widehat{H}^{2q}$ and $\widehat{H}^{2q+1}$ for any $q$.

::: example ex:tcoh-herbrand-first (The first values)
For $\mathbb{Z}$ with the trivial action, $\widehat{H}^0 = \mathbb{Z}/n$ and $\widehat{H}^1 = 0$ by @ex:tcoh-cyclic-integers, so $h(\mathbb{Z}) = n$. For $\mathbb{Z}[G]$ both groups are $0$ by @prop:tcoh-induced-trivial, so $h(\mathbb{Z}[G]) = 1$. For $n = 2$ and the module $\mathbb{Z}^-$ of Section 1, the invariants are $0$, so $\widehat{H}^0 = 0$. The norm $1 + \sigma$ acts as $0$, so $\ker N = \mathbb{Z}$, and $(\sigma - 1)\mathbb{Z}^- = 2\mathbb{Z}$. So $\widehat{H}^1 = \mathbb{Z}/2$ and $h(\mathbb{Z}^-) = 1/2$.
:::

## Exact sequences and finite modules

::: proposition prop:tcoh-herbrand-exact (The Herbrand quotient is multiplicative) {lean="none: Mathlib has no Herbrand quotient"}
Let $0 \to A \to B \to C \to 0$ be an exact sequence of $G$-modules. If two of $h(A)$, $h(B)$ and $h(C)$ are defined, then the third one is defined, and
$$ h(B) = h(A)\, h(C) . $$ {#eq:tcoh-herbrand-exact}
:::

::: proof
Number the six groups of the hexagon @eq:tcoh-hexagon as $G_1, \dots, G_6$, in its order, so $G_1 = \widehat{H}^0(G, A)$ and $G_6 = \widehat{H}^1(G, C)$. Indices are taken modulo $6$. Each $G_k$ lies in an exact sequence $G_{k-1} \to G_k \to G_{k+1}$ with its two neighbours.

If the groups of two of the modules are finite, then every group of the third module lies between two finite groups in such a sequence. A group $G_k$ between two finite groups is finite: its image in $G_{k+1}$ is finite, and the kernel is the image of $G_{k-1}$, which is finite. So all six groups are finite.

Let $I_k$ be the image of $G_k \to G_{k+1}$. By exactness the kernel of $G_k \to G_{k+1}$ is $I_{k-1}$, so $\lvert G_k \rvert = \lvert I_{k-1} \rvert\, \lvert I_k \rvert$. Hence
$$ \lvert G_1 \rvert\, \lvert G_3 \rvert\, \lvert G_5 \rvert = \prod_{k=1}^{6} \lvert I_k \rvert = \lvert G_2 \rvert\, \lvert G_4 \rvert\, \lvert G_6 \rvert . $$
This is $\lvert \widehat{H}^0(A) \rvert\, \lvert \widehat{H}^0(C) \rvert\, \lvert \widehat{H}^1(B) \rvert = \lvert \widehat{H}^0(B) \rvert\, \lvert \widehat{H}^1(A) \rvert\, \lvert \widehat{H}^1(C) \rvert$, which is @eq:tcoh-herbrand-exact.
:::

::: proposition prop:tcoh-herbrand-finite (Finite modules) {lean="none: Mathlib has no Herbrand quotient"}
If $M$ is finite, then $h(M) = 1$.
:::

::: proof
The map $\sigma - 1\colon M \to M$ has the kernel $M^G$ and the image $(\sigma - 1)M$. So $\lvert M \rvert = \lvert M^G \rvert\, \lvert (\sigma - 1)M \rvert$. In the same way $N\colon M \to M$ gives $\lvert M \rvert = \lvert \ker N \rvert\, \lvert NM \rvert$. So
$$ \lvert \widehat{H}^1(G, M) \rvert = \frac{\lvert \ker N \rvert}{\lvert (\sigma - 1)M \rvert} = \frac{\lvert M \rvert / \lvert NM \rvert}{\lvert M \rvert / \lvert M^G \rvert} = \frac{\lvert M^G \rvert}{\lvert NM \rvert} = \lvert \widehat{H}^0(G, M) \rvert . $$
:::

::: corollary cor:tcoh-herbrand-finite-index (Finite kernel and cokernel) {lean="none: Mathlib has no Herbrand quotient"}
Let $\varphi\colon M \to M'$ be a homomorphism of $G$-modules with finite kernel and finite cokernel. If $h(M)$ or $h(M')$ is defined, then both are defined, and $h(M) = h(M')$.
:::

::: proof
Apply @prop:tcoh-herbrand-exact to $0 \to \ker\varphi \to M \to \varphi(M) \to 0$ and to $0 \to \varphi(M) \to M' \to \operatorname{coker}\varphi \to 0$. The outer modules of these sequences are finite, so their quotients are $1$ by @prop:tcoh-herbrand-finite. So $h(M) = h(\varphi(M)) = h(M')$, and each of these is defined when one of them is.
:::

If $M$ is finitely generated as an abelian group, then $h(M)$ is defined. Indeed, $\widehat{H}^0$ and $\widehat{H}^1$ are subquotients of $M$, so they are finitely generated, and $n$ kills them by @cor:tcoh-killed. A finitely generated abelian group killed by $n$ is finite.

## Lattices

A *lattice* for $G$ is a $G$-module that is free of finite rank as an abelian group. For a lattice $M$ we write $M_{\mathbb{Q}} = M \otimes \mathbb{Q}$ and $M_{\mathbb{R}} = M \otimes \mathbb{R}$. After a choice of a basis, $M = \mathbb{Z}^r$, and $\sigma$ acts by an invertible integer matrix $A$.

::: theorem thm:tcoh-herbrand-lattice (The Herbrand quotient of a lattice) {lean="none: Mathlib has no Herbrand quotient"}
Let $M$ and $M'$ be lattices for $G$ such that $M_{\mathbb{R}} \cong M'_{\mathbb{R}}$ as $\mathbb{R}[G]$-modules. Then $h(M) = h(M')$.
:::

::: proof
The plan in four lines:

1. The $G$-linear maps $M_{\mathbb{Q}} \to M'_{\mathbb{Q}}$ form a $\mathbb{Q}$-space $V$, and a $\mathbb{Q}$-basis of $V$ is also an $\mathbb{R}$-basis of the real $G$-linear maps.
2. The determinant is a polynomial in the coordinates for this basis, and it is not $0$ at a real point.
3. So it is not $0$ at a rational point, and this point gives a $G$-linear isomorphism $\varphi\colon M_{\mathbb{Q}} \to M'_{\mathbb{Q}}$.
4. An integer multiple of $\varphi$ maps $M$ into $M'$ with finite cokernel, and @cor:tcoh-herbrand-finite-index finishes.

*Step 1.* Choose bases, so $M = \mathbb{Z}^r$ and $M' = \mathbb{Z}^{s}$, with the integer matrices $A$ and $B$ of $\sigma$. Since $M_{\mathbb{R}} \cong M'_{\mathbb{R}}$, we have $r = s$. A linear map given by an $r \times r$ matrix $Y$ is $G$-linear exactly when $YA = BY$, since $\sigma$ generates $G$. This is a system of $r^2$ homogeneous linear equations in the entries of $Y$, with integer coefficients. Bring it to reduced row echelon form by Gaussian elimination over $\mathbb{Q}$. The same form is valid over $\mathbb{R}$, since the operations are the same. Setting one free variable to $1$ and the others to $0$ gives a solution for each free variable. These solutions $Y_1, \dots, Y_d$ have rational entries, and they form a basis of the solutions over $\mathbb{Q}$ and also over $\mathbb{R}$.

*Step 2.* Let $D(t_1, \dots, t_d) = \det(t_1Y_1 + \dots + t_dY_d)$, a polynomial with rational coefficients. An isomorphism $M_{\mathbb{R}} \to M'_{\mathbb{R}}$ of $\mathbb{R}[G]$-modules has a matrix $\sum_i a_iY_i$ with $a \in \mathbb{R}^d$ by Step 1, and $D(a) \neq 0$. So $D$ is not the zero polynomial.

*Step 3.* By @lem:tcoh-nonzero-value with the infinite field $\mathbb{Q}$ there is $b \in \mathbb{Q}^d$ with $D(b) \neq 0$. So $Y = \sum_i b_iY_i$ is an invertible rational matrix with $YA = BY$.

*Step 4.* Choose an integer $m \geq 1$ such that $mY$ has integer entries. Then $\varphi = mY$ maps $\mathbb{Z}^r$ into $\mathbb{Z}^r$, it is $G$-linear, and $\det\varphi \neq 0$. So $\varphi\colon M \to M'$ is injective. By @thm:fab-smith its cokernel is a sum of groups $\mathbb{Z}/d_i$ with $d_1 \cdots d_r = \lvert \det\varphi \rvert \neq 0$, so it is finite. By @cor:tcoh-herbrand-finite-index, $h(M) = h(M')$.
:::

The proof uses no characters of $G$. It only uses that a rational linear system has a rational basis of real solutions, and that a nonzero polynomial has a nonzero rational value.

::: pitfall pit:tcoh-herbrand-real (The real representation must agree)
The ranks do not decide $h$ by themselves. For $n = 2$ the lattices $\mathbb{Z}$ and $\mathbb{Z}^-$ both have rank $1$, but $h(\mathbb{Z}) = 2$ and $h(\mathbb{Z}^-) = 1/2$. Here $\sigma$ acts on $\mathbb{R}$ as $1$ and on $\mathbb{R}^-$ as $-1$, so the real modules are not isomorphic.
:::

## Units of quadratic rings

Let $K$ be a quadratic field, $G = \{1, \sigma\}$ its Galois group over $\mathbb{Q}$, and $E$ the group of units of the ring of integers $\mathcal{O}_K$ of $K$, written with multiplication. Then $E^G = \{\pm 1\}$, the norm is $N(u) = u\,\sigma(u)$, and $(\sigma - 1)E$ is the group of the quotients $\sigma(u)/u$.

::: example ex:tcoh-units-gaussian (The units of the Gaussian integers)
Let $E = \mathbb{Z}[i]^\times = \{\pm 1, \pm i\}$ under complex conjugation. Every unit has $N(u) = u\bar u = 1$, so $NE = \{1\}$ and $\ker N = E$. The quotients $\bar u/u$ are $1$ for $u = \pm 1$ and $-1$ for $u = \pm i$. So
$$ \widehat{H}^0(G, E) = \{\pm 1\}/\{1\} \cong \mathbb{Z}/2 , \qquad \widehat{H}^1(G, E) = E/\{\pm 1\} \cong \mathbb{Z}/2 , $$
and $h(E) = 1$, as @prop:tcoh-herbrand-finite says for a finite module.
:::

::: example ex:tcoh-units-sqrt2 (The units of the ring of the square root of two)
Let $E = \mathbb{Z}[\sqrt 2]^\times$, with $\sigma(\sqrt 2) = -\sqrt 2$. By @prop:qfld-units with the discriminant $8$, every unit is $\pm\varepsilon^k$ with $\varepsilon = 1 + \sqrt 2$. Since $N(\varepsilon) = (1 + \sqrt 2)(1 - \sqrt 2) = -1$, we have $\sigma(\varepsilon) = -\varepsilon^{-1}$.

1. $NE$ consists of the norms $(-1)^k$, so $NE = \{\pm 1\} = E^G$, and $\widehat{H}^0(G, E) = 0$.
2. $\ker N$ consists of the units $\pm\varepsilon^{2k}$. The quotient $\sigma(u)/u$ for $u = \pm\varepsilon^k$ is $(-1)^k\varepsilon^{-2k}$, so $(\sigma - 1)E$ is generated by $-\varepsilon^{-2}$. It has index $2$ in $\ker N$, so $\widehat{H}^1(G, E) \cong \mathbb{Z}/2$.

So $h(E) = 1/2$. Multiplicativity gives the same value without these computations: $E/\{\pm 1\}$ is free of rank $1$, with $\sigma$ acting as $-1$, so $h(E) = h(\{\pm 1\})\, h(\mathbb{Z}^-) = 1 \cdot 1/2$ by @prop:tcoh-herbrand-exact.
:::

The program of Section 9 confirms both values, and it gives $h = 1/2$ also for $\mathbb{Z}[\sqrt 3]^\times$. @exr:tcoh-real-quadratic-units treats all real quadratic fields.

::: check chk:tcoh-herbrand
1. Let $n = p$ be prime. Use @prop:tcoh-herbrand-exact with $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ to find $h(I_G)$.
2. Let $M$ be a lattice on which $G$ acts with the trivial action, of rank $r$. Find $h(M)$.
3. Use @thm:tcoh-herbrand-lattice to show $h(\mathbb{Z} \oplus I_G) = h(\mathbb{Z}[G])$ for $G$ of order $2$, and check it with the values of @ex:tcoh-herbrand-first.
:::
