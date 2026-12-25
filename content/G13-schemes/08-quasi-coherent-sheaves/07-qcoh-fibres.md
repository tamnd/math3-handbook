---
title: Fibres and their rank
---

## Fibre and support

::: definition def:qcoh-fibre (Fibre and rank) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ be an $\mathcal{O}_X$-module on a scheme $X$, and $x \in X$. The **fibre of a sheaf of modules** $\mathcal{F}$ at $x$ is the vector space
$$ \mathcal{F} \otimes \kappa(x) = \mathcal{F}_x \otimes_{\mathcal{O}_{X, x}} \kappa(x) = \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x $$ {#eq:qcoh-fibre}
over the residue field $\kappa(x)$. Its dimension is the *rank* of $\mathcal{F}$ at $x$, written $\operatorname{rk}_x\mathcal{F}$.
:::

The fibre is the pullback of $\mathcal{F}$ under the morphism $\operatorname{Spec}\kappa(x) \to X$, by @eq:qcoh-pullback-stalk. For $\mathcal{F} = \widetilde{M}$ it is $M \otimes_A \kappa(x)$. A section $s$ near $x$ has a value $s(x)$ in the fibre. For $\mathcal{F} = \mathcal{O}_X$ this is the value of a function.

::: definition def:qcoh-support (Support of a sheaf)
The **support of a sheaf** $\mathcal{F}$ of modules is the set $\operatorname{Supp}\mathcal{F}$ of the points $x$ with $\mathcal{F}_x \ne 0$.
:::

::: lean def:qcoh-support
:::

For $\widetilde{M}$ this is the support of the module $M$ (@def:lclz-support).

## Generators of the fibre

::: proposition prop:qcoh-nakayama (Generators spread out) {lean="none: the statement uses the fibre and the rank of a sheaf of modules, which this library has not stated yet"}
Let $\mathcal{F}$ be a quasi-coherent sheaf of finite type on a scheme $X$, let $x \in X$, and let $s_1, \dots, s_n$ be sections of $\mathcal{F}$ over an open neighbourhood of $x$. If the values $s_1(x), \dots, s_n(x)$ generate the fibre $\mathcal{F} \otimes \kappa(x)$, then $s_1, \dots, s_n$ generate $\mathcal{F}|_V$ for an open neighbourhood $V$ of $x$.
:::

::: proof
We may take $X = \operatorname{Spec} A$, $\mathcal{F} = \widetilde{M}$ with $M$ finitely generated (@prop:qcoh-finite-type), and $s_i \in M$. Let $\mathfrak{p}$ be the prime of $x$. By @prop:lclz-generators the $s_i$ generate $M_{\mathfrak{p}}$. So the finitely generated module $Q = M/(As_1 + \dots + As_n)$ has $Q_{\mathfrak{p}} = 0$. Its support is closed (@thm:lclz-support), so $Q_f = 0$ for some $f \notin \mathfrak{p}$. Then the $s_i$ generate $\mathcal{F}$ on $V = D(f)$.
:::

In particular, if the fibre of such a sheaf $\mathcal{F}$ at $x$ is $0$, then $\mathcal{F} = 0$ near $x$.

::: theorem thm:qcoh-semicontinuous (The rank jumps up on closed sets) {lean="none: the statement uses the fibre and the rank of a sheaf of modules, which this library has not stated yet"}
Let $\mathcal{F}$ be a quasi-coherent sheaf of finite type on a scheme $X$.

1. For each $n$ the set $\{x \in X : \operatorname{rk}_x\mathcal{F} \ge n\}$ is closed. In other words, the rank is upper semicontinuous.
2. The support of $\mathcal{F}$ is the set with $\operatorname{rk}_x\mathcal{F} \ge 1$, and it is closed.
:::

::: proof
1. Let $\operatorname{rk}_x\mathcal{F} = r < n$. Choose sections near $x$ whose values are a basis of the fibre. By @prop:qcoh-nakayama these $r$ sections generate $\mathcal{F}$ on an open neighbourhood $V$ of $x$. So $\operatorname{rk}_y\mathcal{F} \le r < n$ for all $y \in V$. The set with $\operatorname{rk}_x\mathcal{F} < n$ is open.
2. The stalk $\mathcal{F}_x$ is finitely generated. By Nakayama's lemma it is $0$ exactly when the fibre is $0$. Now use part 1 with $n = 1$.
:::

::: example ex:qcoh-not-finite-type (Without finite type)
All three statements fail for quasi-coherent sheaves that are not of finite type. On $\operatorname{Spec}\mathbb{Z}$ the fibre of $\widetilde{\mathbb{Q}}$ is $0$ at each prime $p$ and $\mathbb{Q}$ at the generic point. So the empty family generates the fibre at $(2)$, but the sheaf is not $0$ near $(2)$. The set with rank at least $1$ is not closed. The support of $\bigoplus_p \mathbb{Z}/p$ is the set of all closed points. It is infinite and lacks the generic point, so it is not closed.
:::

The support is a closed set. Is it a closed subscheme? The *annihilator* $\operatorname{Ann}(\mathcal{F})$ is the sheaf of ideals of the functions $a \in \mathcal{O}_X(U)$ with $a\mathcal{F}|_U = 0$. For a finitely generated $A$-module $M$ and $f \in A$ we have $\operatorname{Ann}(M_f) = \operatorname{Ann}(M)_f$: if $a$ kills all generators in $M_f$, then $f^n a$ kills them in $M$ for some $n$. So for $\mathcal{F}$ quasi-coherent of finite type, $\operatorname{Ann}(\mathcal{F})$ is quasi-coherent. By @thm:lclz-support its closed subscheme has the points $\operatorname{Supp}\mathcal{F}$. In general it is larger than the reduced structure on this set (@prop:fpr-reduced). For $\mathbb{Z}/12$ the annihilator is $(12)$ and gives $\operatorname{Spec}\mathbb{Z}/12$. The reduced structure on $\{(2), (3)\}$ is $\operatorname{Spec}\mathbb{Z}/6$.

## Constant rank

A locally free sheaf of rank $r$ has the rank $r$ at each point. When is the converse true?

::: theorem thm:qcoh-constant-rank (Constant rank) {lean="none: the statement uses the fibre and the rank of a sheaf of modules, which this library has not stated yet"}
Let $X$ be a reduced scheme, and $\mathcal{F}$ a quasi-coherent sheaf of finite type on $X$ with $\operatorname{rk}_x\mathcal{F} = r$ for all $x \in X$. Then $\mathcal{F}$ is locally free of rank $r$.
:::

::: proof
Let $x \in X$. Choose sections $s_1, \dots, s_r$ near $x$ whose values are a basis of the fibre at $x$. By @prop:qcoh-nakayama they generate $\mathcal{F}$ on an affine open neighbourhood $V = \operatorname{Spec} A$ of $x$. Here we use that $\mathcal{F}$ is of finite type. So with $M = \Gamma(V, \mathcal{F})$ the map $u : A^r \to M$, $(a_i) \mapsto \sum a_i s_i$, is onto.

Let $a = (a_1, \dots, a_r)$ be in the kernel of $u$, and let $\mathfrak{q}$ be any prime of $A$. The map $\kappa(\mathfrak{q})^r \to M \otimes \kappa(\mathfrak{q})$ is onto, and both spaces have dimension $r$. So it is bijective. The vector of the values of the $a_i$ at $\mathfrak{q}$ is in its kernel. So $a_i \in \mathfrak{q}$ for all $i$. Thus each $a_i$ lies in all primes of $A$, so it is nilpotent (@cor:prsp-radical-primes). The scheme is reduced, so $a_i = 0$. Hence $u$ is an isomorphism, and $\mathcal{F}|_V \cong \mathcal{O}_V^r$.
:::

The proof uses neither a Noetherian ring nor a finite presentation. @fig:qcoh-constant-rank shows a family with a constant rank and one with a jump.

::: figure fig:qcoh-constant-rank {fig=g13-qcoh-constant-rank width=0.95}
Two families over a line. Left: the fibre is a line at each point, and the family is locally free. Right: the fibre is a line at each point but one. There it is a plane, and the family is not locally free.
:::

::: example ex:qcoh-constant-rank (Each hypothesis is needed)
1. *Reduced.* Let $X = \operatorname{Spec} k[\varepsilon]$ and $\mathcal{F}$ the sheaf of $M = k[\varepsilon]/(\varepsilon) = k$. The scheme has one point, and the rank there is $1$. But $M$ is not free, since $\varepsilon M = 0$.
2. *Finite type.* Let $A$ be a discrete valuation ring with the residue field $k$ and the field of fractions $K$, and $M = K \oplus k$. At the generic point the fibre is $K$. At the closed point it is $(K \otimes_A k) \oplus k = k$, because the uniformizer acts on $K$ as a bijection. So the rank is $1$ everywhere. But $M$ is not free, because $k \subset M$ is killed by the uniformizer.
:::

::: corollary cor:qcoh-generic-free (Free on an open set) {lean="none: the statement uses the fibre and the rank of a sheaf of modules, which this library has not stated yet"}
Let $X$ be an integral scheme with the generic point $\eta$, and $\mathcal{F}$ a quasi-coherent sheaf of finite type. The rank at each point is at least $r = \operatorname{rk}_\eta\mathcal{F}$. The points with rank $r$ form a nonempty open set $U$, and $U$ is the largest open set on which $\mathcal{F}$ is locally free.
:::

::: proof
The set with rank at least $r$ is closed and contains $\eta$, so it is $X$. So $U$ is the set with rank less than $r + 1$, which is open and contains $\eta$. On $U$ we use @thm:qcoh-constant-rank. On an open set where $\mathcal{F}$ is locally free, the rank is locally constant, and each nonempty open set contains $\eta$. So the rank is $r$ there.
:::

This is the picture of the opening question. The ideal $(x, y)$ has the rank $1$ at the generic point, so it is locally free of rank $1$ exactly on the plane without the origin.

::: check chk:qcoh-fibres
1. Find the rank of the sheaf of $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}$ at all points of $\operatorname{Spec}\mathbb{Z}$, and the set of @cor:qcoh-generic-free.
2. Let $C$ be the node $\operatorname{Spec} k[x, y]/(xy)$ and $\mathcal{F}$ the sheaf of $k[x, y]/(x)$. Find the rank at all points. Why is this no counterexample to @thm:qcoh-constant-rank?
3. Let $\mathcal{F}$ be quasi-coherent and of finite type on a connected reduced scheme with locally constant rank. Is $\mathcal{F}$ locally free of one rank?
4. Give a sheaf of finite type whose annihilator defines a closed subscheme that is not reduced and whose support is one point of the plane.
:::
