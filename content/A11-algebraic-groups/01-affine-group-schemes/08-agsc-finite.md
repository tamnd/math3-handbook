---
title: Finite group schemes
---

As in F14, an affine group scheme $G$ is finite when $A = \mathcal{O}(G)$ has finite dimension over $k$, and $\dim_k A$ is the order of $G$.

## The Lie algebra of a Frobenius kernel

::: proposition prop:agsc-frobenius-lie (The Lie algebra of a Frobenius kernel) {lean="none: Mathlib has no Frobenius kernels"}
Let $G = G_0 \otimes k$ as in Section 1.3, and let $r \geq 1$. Then $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. In particular $\operatorname{Lie}(\mathrm{GL}_{n,(r)}) = \mathfrak{gl}_n$.
:::

::: proof
Let $q = p^r$. By @eq:agsc-frobenius-kernel the ideal of $G_{(r)}$ in $A = \mathcal{O}(G)$ is $J = (y_1^q, \dots, y_m^q)$, where $y_i = x_i - x_i(e)$, so $y_i(e) = 0$. By part 4 of @thm:agsc-lie-algebra, $\operatorname{Lie}(G_{(r)})$ is the set of $D \in \operatorname{Der}_k(A, k_e)$ with $D(J) = 0$. For such $D$ and $a \in A$ the Leibniz rule into $k_e$ gives
$$ D(a y_i^q) = a(e) \, D(y_i^q) + y_i(e)^q \, D(a) = a(e) \, q \, y_i(e)^{q - 1} D(y_i) = 0 , $$
since $y_i(e) = 0$ and $q \geq 2$. So every derivation kills $J$, and $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. For $G = \mathrm{GL}_n$ use part 3 of @thm:agsc-lie-algebra.
:::

So $\mathrm{GL}_{n,(r)}$ has one point, Krull dimension $0$ and a Lie algebra of dimension $n^2$, and by @prop:agsc-smooth it is not smooth. The package `examples/A11/hopf` confirms the dimension, the Lie algebra and the Krull dimension in ten cases with $n \leq 2$, and the one point over $\mathbb{F}_p$ in the eight cases with $p \leq 3$.

## Three groups of order $p$

In a Hopf algebra $A$ an element $g$ is [[grouplike-element|group-like]] if $\Delta(g) = g \otimes g$ and $g(e) = 1$, and $f$ is [[primitive-element-of-a-coalgebra|primitive]] if $\Delta(f) = f \otimes 1 + 1 \otimes f$. By @ex:agsc-artin-schreier the algebra of the constant group $\mathbb{Z}/p$ is also $k[x]/(x^p - x)$ with $x$ primitive.

::: proposition prop:agsc-order-p (Three groups of order p) {lean="none: Mathlib has no group schemes of order p"}
Let $\operatorname{char} k = p > 0$. The groups $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ have order $p$, and their algebras have the following invariants.

| $G$ | $\mathcal{O}(G)$ reduced | number of group-like elements | dimension of the primitive elements | $\lvert G(k) \rvert$ | $\dim \operatorname{Lie}(G)$ |
| --- | --- | --- | --- | --- | --- |
| $\mu_p$ | no | $p$ | $0$ | $1$ | $1$ |
| $\alpha_p$ | no | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{Z}/p$ | yes | $1$ | $1$ | $p$ | $0$ |

So no two of the three groups are isomorphic.
:::

*Plan of the proof.* We compare coefficients in the basis $x^i \otimes x^j$, and for $\mathbb{Z}/p$ we use functions on $\mathbb{Z}/p$.

::: proof
*The group $\mu_p$.* Here $A = k[x]/(x^p - 1)$, $\Delta(x^i) = x^i \otimes x^i$, and $x - 1 \neq 0$ with $(x - 1)^p = 0$. The $p$ elements $x^i$ with $0 \leq i < p$ are group-like. By @prop:hpfm-grouplike group-like elements are linearly independent, so there are no others. If $f = \sum c_i x^i$ is primitive, the coefficients of $x^i \otimes x^i$ for $i \geq 1$ and of $1 \otimes 1$ give $c_i = 0$ and $c_0 = 2c_0$, so $f = 0$. A point is an $r \in k$ with $(r - 1)^p = 0$, so $r = 1$. A derivation into $k_e$ is fixed by $c = D(x)$, and each $c$ occurs, since $D(x^p - 1) = pc = 0$.

*The group $\alpha_p$.* Here $A = k[x]/(x^p)$, $x$ is a nonzero nilpotent, and $\Delta(x^i) = \sum_j \binom{i}{j} x^j \otimes x^{i - j}$. Let $g = \sum c_i x^i$ be group-like. Then $c_0 = g(e) = 1$. For $1 \leq i \leq p - 1$ the coefficient of $x \otimes x^{i - 1}$ gives $i c_i = c_1 c_{i - 1}$, so $c_i = c_1^i / i!$. For $x \otimes x^{p - 1}$ it gives $0 = c_1 c_{p - 1} = c_1^p / (p - 1)!$, since $x^p = 0$. So $c_1 = 0$ and $g = 1$. If $f = \sum c_i x^i$ is primitive, the coefficient of $1 \otimes 1$ gives $c_0 = 0$, and that of $x \otimes x^{i - 1}$ gives $i c_i = 0$ for $2 \leq i \leq p - 1$. So the primitive elements form the line $kx$. The only point is $0$, and each $D(x) = c$ occurs, since $D(x^p) = 0$.

*The group $\mathbb{Z}/p$.* Here $A = k^{\Gamma}$ with $\Gamma = \mathbb{Z}/p$, a product of fields, so $A$ is reduced. Since $\Delta(f)(a, b) = f(a + b)$ and $f(e) = f(0)$, the group-like elements are the homomorphisms $g \colon \Gamma \to k^\times$. Then $u = g(1)$ has $(u - 1)^p = u^p - 1 = 0$, so $g = 1$. The primitive elements are the homomorphisms $\Gamma \to k$; since $p = 0$ in $k$, each value $f(1)$ occurs, and they form a line. The points are the $p$ evaluations. In the form $k[x]/(x^p - x)$ a derivation into $k_e$ has $0 = D(x^p - x) = -D(x)$, so $\operatorname{Lie}(\mathbb{Z}/p) = 0$.

An isomorphism of group schemes is an isomorphism of Hopf algebras by part 3 of @thm:tnag-hopf, so it preserves each column. The rows differ.
:::

The dual $A^*$ of @thm:hpfm-dual has the unit $e$ and the counit $\lambda \mapsto \lambda(1)$.

::: lemma lem:agsc-dual-points (Points and the Lie algebra in the dual) {lean="none: Mathlib has no duals of finite group schemes"}
Let $G$ be a finite group scheme with $A = \mathcal{O}(G)$. Then $G(k)$ is the set of group-like elements of $A^*$, and $\operatorname{Der}_k(A, k_e)$ is the space of primitive elements of $A^*$.
:::

::: proof
Since $A$ is finite-dimensional, $(A \otimes A)^* = A^* \otimes A^*$. Let $\lambda \in A^*$. By @eq:hpfm-dual, $\Delta(\lambda)(a \otimes b) = \lambda(ab)$. So $\Delta(\lambda) = \lambda \otimes \lambda$ says that $\lambda$ is multiplicative, and the counit condition says $\lambda(1) = 1$: the group-like elements are the homomorphisms $A \to k$. In the same way $(\lambda \otimes e + e \otimes \lambda)(a \otimes b) = \lambda(a)b(e) + a(e)\lambda(b)$, so $\lambda$ is primitive exactly if it is a derivation into $k_e$.
:::

Milne proves, for a cocommutative $A$, that a derivation is primitive in the dual [@milne2015a, Lemma 13.35]; the converse is the computation above.

## Cartier duality

A group scheme $G$ is commutative if each $G(R)$ is commutative, that is, if $\tau \circ \Delta = \Delta$ with $\tau(a \otimes b) = b \otimes a$. To see this, note that $gh = [g, h] \circ \Delta$ and $hg = [g, h] \circ \tau \circ \Delta$ by @eq:tnag-group-law, and for the two inclusions $g, h$ of $A$ in $A \otimes A$ the map $[g, h]$ is the identity.

::: definition def:agsc-cartier-dual (The Cartier dual) {lean="none: Mathlib has no Cartier dual"}
Let $G$ be a finite commutative group scheme with $A = \mathcal{O}(G)$. By @thm:hpfm-dual, $A^*$ is a Hopf algebra. It is commutative, since $\Delta$ is cocommutative, and its coproduct is cocommutative, since $A$ is commutative. The **Cartier dual** $G^D$ is the finite commutative group scheme with $\mathcal{O}(G^D) = A^*$.
:::

For a finite commutative $G$, the group-like and primitive elements of $\mathcal{O}(G)$ are the points and the Lie algebra of $G^D$, since $\mathcal{O}(G)^{**} = \mathcal{O}(G)$.

::: proposition prop:agsc-cartier-duality (Cartier duality) {lean="none: Mathlib has no Cartier dual"}
Let $G$ be a finite commutative group scheme.

1. $G^D$ has the same order as $G$, and $(G^D)^D \cong G$. Isomorphic groups have isomorphic duals.
2. For every $n \geq 1$, $(\mathbb{Z}/n)^D \cong \mu_n$ and $\mu_n^D \cong \mathbb{Z}/n$.
3. If $\operatorname{char} k = p > 0$, then $\alpha_p^D \cong \alpha_p$.
:::

::: proof
1. $\dim A^* = \dim A$. By @thm:hpfm-dual the evaluation $A \to A^{**}$ is an isomorphism of Hopf algebras, so $(G^D)^D \cong G$ by part 3 of @thm:tnag-hopf. The transpose of an isomorphism of Hopf algebras is one, since the maps of the duals are the transposes.

2. Let $A = k^{\Gamma}$ with $\Gamma = \mathbb{Z}/n$, and let $\hat{e}_a \in A^*$ be the evaluation at $a$, the basis dual to $(e_a)$. By @eq:hpfm-dual and $\Delta(f)(a, b) = f(a + b)$,
$$ (\hat{e}_a \hat{e}_b)(f) = f(a + b) , \qquad \Delta(\hat{e}_a)(f \otimes f') = f(a) f'(a) , \qquad S(\hat{e}_a)(f) = f(-a) . $$
So $\hat{e}_a \hat{e}_b = \hat{e}_{a + b}$, $\Delta(\hat{e}_a) = \hat{e}_a \otimes \hat{e}_a$, $\hat{e}_a(1) = 1$ and $S(\hat{e}_a) = \hat{e}_{-a}$, and the unit is the counit $\hat{e}_0$. Put $u = \hat{e}_1$. Then $u^n = \hat{e}_0 = 1$, so $x \mapsto u$ gives an algebra map $k[x]/(x^n - 1) \to A^*$. It sends the basis $x^a$ to the basis $\hat{e}_a$, and it respects $\Delta$, the counit and $S$ on $x$ by item 4 of @prop:agsc-examples. Both sides of each condition are algebra maps, so it is an isomorphism of Hopf algebras. So $(\mathbb{Z}/n)^D \cong \mu_n$, and by part 1, $\mu_n^D \cong \mathbb{Z}/n$.

3. Let $A = k[x]/(x^p)$ and let $(\xi_i)$ be the basis of $A^*$ dual to $(x^i)$. Then $(\xi_i \xi_j)(x^m) = (\xi_i \otimes \xi_j)\big(\sum_l \binom{m}{l} x^l \otimes x^{m - l}\big)$ is $\binom{i + j}{i}$ for $m = i + j$ and $0$ otherwise. So $\xi_i \xi_j = \binom{i + j}{i} \xi_{i + j}$ if $i + j < p$, and $\xi_i \xi_j = 0$ if $i + j \geq p$. Let $y = \xi_1$. By induction $y^i = i! \, \xi_i$ for $i < p$, and $y^p = (p - 1)! \, \xi_1 \xi_{p - 1} = 0$. Next $\Delta(y)(x^a \otimes x^b) = y(x^{a + b})$ is $1$ for $a + b = 1$ and $0$ otherwise, so $\Delta(y) = y \otimes 1 + 1 \otimes y$, with the unit $\xi_0$. Also $y(1) = 0$, and $S(y)(x^m) = y((-x)^m)$ gives $S(y) = -y$. So $x \mapsto y$ gives an algebra map $k[x]/(x^p) \to A^*$ that sends $x^i$ to $i! \, \xi_i$, so it is bijective. It respects $\Delta$, the counit and $S$ on $x$ by item 8 of @prop:agsc-examples, and as in part 2 it is an isomorphism of Hopf algebras.
:::

Part 3 is [@milne2015a, Example 13.32]. Over an algebraically closed field of characteristic $p$ each group of order $p$ is $\mathbb{Z}/p$, $\mu_p$ or $\alpha_p$; in other characteristics it is $\mathbb{Z}/p$ [@milne2015a, Proposition 13.36]. See @fig:agsc-order-p.

::: figure fig:agsc-order-p {fig=a11-agsc-order-p width=0.95}
The three groups of order $p$ over an algebraically closed field of characteristic $p$, with their algebras. Cartier duality exchanges $\mu_p$ and $\mathbb{Z}/p$ and sends $\alpha_p$ to itself.
:::

## Computing the duals

The package `examples/A11/hopf` stores a finite Hopf algebra by structure constants, with the transpose as the dual. For $p = 2, 3, 5$ its tests find the table of @prop:agsc-order-p and check the isomorphisms of @prop:agsc-cartier-duality.

::: check chk:agsc-finite
1. Show that $\operatorname{Lie}(\mu_{p^r}) = \operatorname{Lie}(\mathbb{G}_m)$ with @prop:agsc-frobenius-lie, and find its dimension.
2. Which of the invariants in @prop:agsc-order-p can you compute from the algebra $\mathcal{O}(G)$ without its coproduct?
3. Find the group-like elements of $\mathcal{O}(\alpha_p)^*$ and of $\mathcal{O}(\mu_p)^*$, and compare with $\alpha_p(k)$ and $\mu_p(k)$.
:::
