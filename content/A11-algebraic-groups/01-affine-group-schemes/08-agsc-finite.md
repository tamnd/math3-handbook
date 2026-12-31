---
title: Finite group schemes
---

As in F14, an affine group scheme $G$ is finite when $A = \mathcal{O}(G)$ has finite dimension over $k$. We call $\dim_k A$ the order of $G$. In this section we compute the Lie algebra of a Frobenius kernel, we separate the three groups $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ of order $p$, and we define the Cartier dual. The dual of a finite commutative group scheme is the group scheme of the dual Hopf algebra.

## The Lie algebra of a Frobenius kernel

In Section 1.3 we found that $G_{(r)}$ has one point over every field. Its Lie algebra is as large as that of $G$.

::: proposition prop:agsc-frobenius-lie (The Lie algebra of a Frobenius kernel) {lean="none: Mathlib has no Frobenius kernel of a group scheme and no Lie algebra of a group scheme"}
Let $G = G_0 \otimes k$ as in Section 1.3, and let $r \geq 1$. Then $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. In particular $\operatorname{Lie}(\mathrm{GL}_{n,(r)}) = \mathfrak{gl}_n$.
:::

::: proof
Let $q = p^r$. By @eq:agsc-frobenius-kernel the ideal of $G_{(r)}$ in $A = \mathcal{O}(G)$ is $J = (y_1^q, \dots, y_m^q)$, where $y_i = x_i - x_i(e)$, so $y_i(e) = 0$. By part 4 of @thm:agsc-lie-algebra, $\operatorname{Lie}(G_{(r)})$ is the set of $D \in \operatorname{Der}_k(A, k_e)$ with $D(J) = 0$. Let $D$ be such a derivation and $a \in A$. The Leibniz rule into $k_e$ gives
$$ D(a y_i^q) = a(e) \, D(y_i^q) + y_i(e)^q \, D(a) = a(e) \, q \, y_i(e)^{q - 1} D(y_i) = 0 , $$
since $y_i(e) = 0$ and $q - 1 \geq 1$. So every derivation kills $J$, and $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. For $G = \mathrm{GL}_n$ use part 3 of @thm:agsc-lie-algebra.
:::

So $\mathrm{GL}_{n,(r)}$ has one point, an algebra of dimension $p^{rn^2}$, Krull dimension $0$ and a Lie algebra of dimension $n^2$. By @prop:agsc-smooth it is not smooth for $n \geq 1$. The tests of `examples/A11/hopf` take ten cases with $n \leq 2$ and $p^{rn^2} \leq 625$. In each case they find $\dim \operatorname{Lie}(\mathrm{GL}_{n,(r)}) = \dim \operatorname{Lie}(\mathrm{GL}_n)$ and Krull dimension $0$. They find $\dim \operatorname{Lie}(\mathrm{SL}_{2,(1)}) = 3$ with an algebra of dimension $p^3$ for $p = 2, 3, 5$.

## Three groups of order $p$

In a Hopf algebra $A$ an element $g$ is [[grouplike-element|group-like]] if $\Delta(g) = g \otimes g$ and $g(e) = 1$, and $f$ is [[primitive-element-of-a-coalgebra|primitive]] if $\Delta(f) = f \otimes 1 + 1 \otimes f$. The constant group $\mathbb{Z}/p$ is item 9 of @prop:agsc-examples. By @ex:agsc-artin-schreier its algebra is also $k[x]/(x^p - x)$ with $x$ primitive.

::: proposition prop:agsc-order-p (Three groups of order p) {lean="none: Mathlib has group-like and primitive elements of coalgebras, but not the group schemes mu_p, alpha_p and Z/p as Hopf algebras of dimension p"}
Let $\operatorname{char} k = p > 0$. The groups $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ have order $p$, and their algebras have the following invariants.

| $G$ | $\mathcal{O}(G)$ reduced | number of group-like elements | dimension of the primitive elements | $\lvert G(k) \rvert$ | $\dim \operatorname{Lie}(G)$ |
| --- | --- | --- | --- | --- | --- |
| $\mu_p$ | no | $p$ | $0$ | $1$ | $1$ |
| $\alpha_p$ | no | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{Z}/p$ | yes | $1$ | $1$ | $p$ | $0$ |

So no two of the three groups are isomorphic.
:::

*Plan of the proof.* We find the group-like and the primitive elements by a comparison of coefficients in the basis $x^i \otimes x^j$ of $A \otimes A$. For $\mathbb{Z}/p$ we use the algebra $k^{\mathbb{Z}/p}$ of functions. Points and derivations come from the relations.

::: proof
*The group $\mu_p$.* Here $A = k[x]/(x^p - 1)$ with $\Delta(x^i) = x^i \otimes x^i$. The element $x - 1$ is not $0$, but $(x - 1)^p = x^p - 1 = 0$, so $A$ is not reduced. The $p$ elements $x^i$ with $0 \leq i < p$ are group-like. By @prop:hpfm-grouplike the group-like elements are linearly independent, so there are at most $\dim A = p$ of them. Let $f = \sum c_i x^i$ be primitive. The coefficient of $x^i \otimes x^i$ is $c_i$ in $\Delta(f)$, and it is $0$ in $f \otimes 1 + 1 \otimes f$ for $i \geq 1$. The coefficient of $1 \otimes 1$ gives $c_0 = 2c_0$. So $f = 0$. A point is an $r \in k$ with $0 = r^p - 1 = (r - 1)^p$, so $r = 1$. A derivation $D$ into $k_e$ is fixed by $c = D(x)$, and every $c$ occurs, since $D(x^p - 1) = p \cdot 1^{p - 1} c = 0$.

*The group $\alpha_p$.* Here $A = k[x]/(x^p)$, and $x$ is a nonzero nilpotent element. Since $x \otimes 1$ and $1 \otimes x$ commute, $\Delta(x^i) = \sum_{j} \binom{i}{j} x^j \otimes x^{i - j}$. Let $g = \sum c_i x^i$ be group-like. Then $c_0 = g(e) = 1$. For $1 \leq i \leq p - 1$ the coefficient of $x \otimes x^{i - 1}$ is $i c_i$ in $\Delta(g)$ and $c_1 c_{i - 1}$ in $g \otimes g$. So $c_i = c_1^i / i!$ for $i \leq p - 1$. The coefficient of $x \otimes x^{p - 1}$ is $0$ in $\Delta(g)$, since $x^p = 0$, and it is $c_1 c_{p - 1} = c_1^p / (p - 1)!$ in $g \otimes g$. So $c_1 = 0$ and $g = 1$. Now let $f = \sum c_i x^i$ be primitive. The coefficient of $1 \otimes 1$ gives $c_0 = 0$. For $2 \leq i \leq p - 1$ the coefficient of $x \otimes x^{i - 1}$ is $i c_i$ in $\Delta(f)$ and $0$ in $f \otimes 1 + 1 \otimes f$. So $f = c_1 x$, and $x$ is primitive. The only point is $r = 0$. A derivation into $k_e$ is fixed by $D(x) = c$, and every $c$ occurs, since $D(x^p) = p \cdot 0^{p - 1} c = 0$.

*The group $\mathbb{Z}/p$.* Here $A = k^{\Gamma}$ with $\Gamma = \mathbb{Z}/p$, a product of $p$ copies of $k$, so $A$ is reduced. The coproduct is $\Delta(f)(a, b) = f(a + b)$, and $f(e) = f(0)$. So $g$ is group-like exactly if $g(a + b) = g(a)g(b)$ and $g(0) = 1$, that is, if $g$ is a homomorphism $\Gamma \to k^\times$. Its value $u = g(1)$ satisfies $0 = u^p - 1 = (u - 1)^p$, so $u = 1$ and $g = 1$. In the same way $f$ is primitive exactly if $f(a + b) = f(a) + f(b)$, that is, if $f$ is a homomorphism $\Gamma \to k$. Since $p = 0$ in $k$, every value $f(1)$ occurs, so the primitive elements form a space of dimension $1$. The points are the $p$ evaluations at the elements of $\Gamma$. In the algebra $k[x]/(x^p - x)$ a derivation into $k_e$ satisfies $0 = D(x^p - x) = p \cdot 0^{p - 1} D(x) - D(x) = -D(x)$, so $\operatorname{Lie}(\mathbb{Z}/p) = 0$.

An isomorphism of group schemes is an isomorphism of Hopf algebras by part 3 of @thm:tnag-hopf, and it preserves every column of the table. The rows differ, so the three groups are pairwise not isomorphic.
:::

The last two columns come from the dual algebra $A^*$ of @thm:hpfm-dual. Its unit is the counit $e$ of $A$, and its counit is $\lambda \mapsto \lambda(1)$.

::: lemma lem:agsc-dual-points (Points and the Lie algebra in the dual) {lean="none: Mathlib has the dual of a coalgebra, but not the identification of points and derivations with group-like and primitive elements of the dual"}
Let $G$ be a finite group scheme with $A = \mathcal{O}(G)$. Then $G(k)$ is the set of group-like elements of $A^*$, and $\operatorname{Der}_k(A, k_e)$ is the space of primitive elements of $A^*$.
:::

::: proof
Since $A$ is finite-dimensional, $(A \otimes A)^* = A^* \otimes A^*$. Let $\lambda \in A^*$. By @eq:hpfm-dual, $\Delta(\lambda)(a \otimes b) = \lambda(ab)$, while $(\lambda \otimes \lambda)(a \otimes b) = \lambda(a)\lambda(b)$. So $\Delta(\lambda) = \lambda \otimes \lambda$ means that $\lambda$ is multiplicative, and the counit condition means $\lambda(1) = 1$. Hence the group-like elements are the homomorphisms $A \to k$, the points. In the same way $(\lambda \otimes e + e \otimes \lambda)(a \otimes b) = \lambda(a)b(e) + a(e)\lambda(b)$. So $\lambda$ is primitive exactly if $\lambda(ab) = a(e)\lambda(b) + b(e)\lambda(a)$, that is, if $\lambda$ is a derivation into $k_e$.
:::

This is [@milne2015a, Lemma 13.35] for the primitive elements. In the table the pair of columns "group-like, primitive" of $G$ is the pair "points, Lie" of the group with the algebra $A^*$. The rows of $\mu_p$ and $\mathbb{Z}/p$ change places, and the row of $\alpha_p$ stays. The next part explains this.

## Cartier duality

An affine group scheme $G$ is commutative if $G(R)$ is commutative for every $R$. This holds exactly if $\Delta$ is cocommutative, $\tau \circ \Delta = \Delta$ with $\tau(a \otimes b) = b \otimes a$. Indeed, by @eq:tnag-group-law, $gh = [g, h] \circ \Delta$ and $hg = [g, h] \circ \tau \circ \Delta$. For $R = A \otimes A$ and the two inclusions $g$ and $h$ of $A$, the map $[g, h]$ is the identity. So $gh = hg$ gives $\Delta = \tau \circ \Delta$, and conversely $\tau \circ \Delta = \Delta$ gives $gh = hg$ for all $g, h$.

::: definition def:agsc-cartier-dual (The Cartier dual) {lean="none: Mathlib has the dual of a finite-dimensional Hopf algebra only as a module, without the Cartier dual of a group scheme"}
Let $G$ be a finite commutative group scheme with $A = \mathcal{O}(G)$. By @thm:hpfm-dual, $A^*$ is a Hopf algebra. It is commutative, since $\Delta$ is cocommutative, and its coproduct is cocommutative, since $A$ is commutative. The **Cartier dual** $G^D$ is the finite commutative group scheme with $\mathcal{O}(G^D) = A^*$.
:::

::: proposition prop:agsc-cartier-duality (Cartier duality) {lean="none: Mathlib has no Cartier dual of a finite commutative group scheme"}
Let $G$ be a finite commutative group scheme.

1. $G^D$ has the same order as $G$, and $(G^D)^D \cong G$. Isomorphic groups have isomorphic duals.
2. For every $n \geq 1$, $(\mathbb{Z}/n)^D \cong \mu_n$ and $\mu_n^D \cong \mathbb{Z}/n$.
3. If $\operatorname{char} k = p > 0$, then $\alpha_p^D \cong \alpha_p$.
:::

::: proof
1. $\dim A^* = \dim A$. By @thm:hpfm-dual the evaluation $A \to A^{**}$ is an isomorphism of Hopf algebras, so $(G^D)^D \cong G$ by part 3 of @thm:tnag-hopf. An isomorphism $\varphi^*$ of Hopf algebras has a transpose that is again an isomorphism of Hopf algebras, since the structure maps of the duals are the transposes.

2. Let $A = k^{\Gamma}$ with $\Gamma = \mathbb{Z}/n$, and let $\hat{e}_a \in A^*$ be the evaluation at $a$, so $(\hat{e}_a)$ is the basis dual to $(e_a)$. By @eq:hpfm-dual and $\Delta(f)(a, b) = f(a + b)$,
$$ (\hat{e}_a \hat{e}_b)(f) = f(a + b) , \qquad \Delta(\hat{e}_a)(f \otimes f') = f(a) f'(a) , \qquad S(\hat{e}_a)(f) = f(-a) . $$
So $\hat{e}_a \hat{e}_b = \hat{e}_{a + b}$, $\Delta(\hat{e}_a) = \hat{e}_a \otimes \hat{e}_a$, $\hat{e}_a(1) = 1$ and $S(\hat{e}_a) = \hat{e}_{-a}$. The unit of $A^*$ is the counit $f \mapsto f(0)$, which is $\hat{e}_0$. Put $u = \hat{e}_1$. Then $u^n = \hat{e}_n = \hat{e}_0 = 1$, so $x \mapsto u$ defines an algebra homomorphism $k[x]/(x^n - 1) \to A^*$. It sends the basis $x^a$ to the basis $\hat{e}_a$, so it is bijective. It respects $\Delta$, the counit and $S$ on the generator $x$, by item 4 of @prop:agsc-examples. Both sides of each condition are algebra homomorphisms, so they agree on all of $k[x]/(x^n - 1)$. Hence $(\mathbb{Z}/n)^D \cong \mu_n$, and part 1 gives $\mu_n^D \cong (\mathbb{Z}/n)^{DD} \cong \mathbb{Z}/n$.

3. Let $A = k[x]/(x^p)$ and let $(\xi_i)$ be the basis of $A^*$ dual to $(x^i)$, for $0 \leq i < p$. Then
$$ (\xi_i \xi_j)(x^m) = (\xi_i \otimes \xi_j)\Big(\sum_l \binom{m}{l} x^l \otimes x^{m - l}\Big) , $$
which is $\binom{i + j}{i}$ for $m = i + j$ and $0$ otherwise. So $\xi_i \xi_j = \binom{i + j}{i} \xi_{i + j}$ if $i + j < p$, and $\xi_i \xi_j = 0$ if $i + j \geq p$. Let $y = \xi_1$. By induction, $y^i = (i - 1)! \, \xi_1 \xi_{i - 1} = i! \, \xi_i$ for $i < p$, and $y^p = (p - 1)! \, \xi_1 \xi_{p - 1} = 0$. Further $\Delta(y)(x^a \otimes x^b) = y(x^{a + b})$, which is $1$ for $(a, b) = (1, 0)$ or $(0, 1)$ and $0$ otherwise. The unit of $A^*$ is the counit $\xi_0$, so $\Delta(y) = y \otimes 1 + 1 \otimes y$. Also $y(1) = 0$, and $S(y)(x^m) = y((-x)^m)$ gives $S(y) = -y$. So $x \mapsto y$ defines an algebra homomorphism $k[x]/(x^p) \to A^*$. It sends $x^i$ to $i! \, \xi_i$, and $i!$ is invertible for $i < p$, so it is bijective. It respects $\Delta$, the counit and $S$ on $x$, by item 8 of @prop:agsc-examples. As in part 2 it is an isomorphism of Hopf algebras.
:::

Part 3 is [@milne2015a, Example 13.32], which computes $y^i = i! \, \xi_i$ in the same way. For $\mu_p$ the dual element $z$ with $z(x^i) = i$ is primitive by @lem:agsc-dual-points. The basis $(\xi_i)$ dual to $(x^i)$ consists of orthogonal idempotents, since $\Delta(x^m) = x^m \otimes x^m$. So $z = \sum_i i \, \xi_i$ satisfies $z^p = \sum_i i^p \xi_i = z$, which is the relation of $\mathbb{Z}/p$ in the form $k[x]/(x^p - x)$.

The functor $G \mapsto G^D$ has a description by points. Milne shows that $G^D(R)$ is the group of homomorphisms $G_R \to \mathbb{G}_{m, R}$ of group functors on $R$-algebras [@milne2015a, Theorem 13.30]. He also proves that over an algebraically closed field every group scheme of order $p$ is $\mathbb{Z}/p$, $\mu_p$ or $\alpha_p$ [@milne2015a, Proposition 13.36].

::: figure fig:agsc-order-p {fig=a11-agsc-order-p width=0.95}
The three groups of order $p$ with their algebras. Cartier duality exchanges $\mu_p$ and $\mathbb{Z}/p$ and sends $\alpha_p$ to itself.
:::

## Computing the duals

The package `examples/A11/hopf` stores a finite Hopf algebra by its structure constants in a basis $b_0, \dots, b_{n - 1}$. The entry `Mul[i][j][k]` is the coefficient of $b_k$ in $b_i b_j$, and `Comul[k][i*n+j]` is the coefficient of $b_i \otimes b_j$ in $\Delta(b_k)$. The dual table is the transpose of these arrays.

```go file=examples/A11/hopf/finite.go region=dual
D.Mul = make([][][]E, n)
for i := 0; i < n; i++ {
    D.Mul[i] = make([][]E, n)
    for j := 0; j < n; j++ {
        D.Mul[i][j] = make([]E, n)
        for k := 0; k < n; k++ {
            D.Mul[i][j][k] = T.Comul[k][i*n+j]
        }
    }
}
D.Comul = make([][]E, n)
D.Antipode = make([][]E, n)
for k := 0; k < n; k++ {
    D.Comul[k] = make([]E, n*n)
    D.Antipode[k] = make([]E, n)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            D.Comul[k][i*n+j] = T.Mul[i][j][k]
        }
        D.Antipode[k][i] = T.Antipode[i][k]
    }
}
```

Over $\mathbb{F}_p$ for $p = 2, 3, 5$ the tests check the Hopf axioms for the three algebras and their duals. They count the group-like elements by a search through all $p^p$ vectors, and they find the table of @prop:agsc-order-p, with the points and the Lie algebra read off from the dual. The isomorphisms of @prop:agsc-cartier-duality are checked from the generators $\hat{e}_1$, $y$ and $z$. The tests also check that $y$ gives no isomorphism from $\mathcal{O}(\mu_p)$ onto $\mathcal{O}(\alpha_p)^*$, and that $\hat{e}_1$ gives none from $\mathcal{O}(\alpha_p)$ onto $\mathcal{O}(\mathbb{Z}/p)^*$. Finally the double dual has the same product table as the original algebra, entry by entry.

::: check chk:agsc-finite
1. Show that $\operatorname{Lie}(\mu_{p^r}) = \operatorname{Lie}(\mathbb{G}_m)$ with @prop:agsc-frobenius-lie, and find its dimension.
2. Which of the invariants in @prop:agsc-order-p can you compute from the algebra $\mathcal{O}(G)$ without its coproduct?
3. Find the group-like elements of $\mathcal{O}(\alpha_p)^*$ and of $\mathcal{O}(\mu_p)^*$, and compare with $\alpha_p(k)$ and $\mu_p(k)$.
:::
