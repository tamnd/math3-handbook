---
title: Primitive rings
---

A left primitive ring is a ring with a faithful simple left module. We fix the side on which the division ring of the module acts, and we prove the first properties.

In this chapter every ring has a unit element $1$, a ring homomorphism keeps $1$, and every module is a left module on which $1$ acts as the identity. An ideal is a two-sided ideal. For a subset $X$ of a left $R$-module $V$ we write
$$ \operatorname{Ann}(X) = \{ r \in R : rx = 0 \text{ for all } x \in X \} . $$
This is a left ideal of $R$. The annihilator $\operatorname{Ann}(V)$ of the whole module is a two-sided ideal: if $rV = 0$ and $s \in R$, then $rsV \subseteq rV = 0$ and $srV = 0$. The module $V$ is faithful when $\operatorname{Ann}(V) = 0$, that is, when only $r = 0$ acts on $V$ as zero.

## The division ring acts on the right

Let $V$ be a [[simple-module|simple]] left $R$-module. By [[schur-lemma|Schur's lemma]] (A6, @thm:ssm-schur), the ring $E = \operatorname{End}_R(V)$ is a division ring. A6 writes maps on the left, so the product $\varphi \psi$ in $E$ is the map $v \mapsto \varphi(\psi(v))$. We let
$$ D = E^{\mathrm{op}} , \qquad v \cdot d = d(v) \quad (v \in V, \ d \in D) . $$ {#eq:prmt-right-action}
In $D$ the product $d d'$ is the map $d' \circ d$, so $v \cdot (d d') = d'(d(v)) = (v \cdot d) \cdot d'$. Each $d$ is $R$-linear, so $r(v d) = (rv) d$. So $V$ is a right vector space over $D$, and $R$ acts on it by $D$-linear maps. We call $D$ the division ring of $V$, and we keep this convention in the whole chapter. It is the convention of A6, where the Artin-Wedderburn theorem uses the division rings $D_i = E_i^{\mathrm{op}}$ (@thm:artw-artin-wedderburn).

Let $v_1, \dots, v_n$ be a basis of $V_D$. A $D$-linear map $T$ with $T v_j = \sum_i v_i a_{ij}$ sends $v = \sum_j v_j c_j$ to $\sum_i v_i \bigl( \sum_j a_{ij} c_j \bigr)$. So $T$ acts on the column of coordinates $c$ as the matrix $A = (a_{ij})$ acts on columns, and composition of maps is the product of matrices in the same order. This gives an isomorphism of rings
$$ \operatorname{End}(V_D) \cong M_n(D) . $$ {#eq:prmt-end-matrices}
Each $r \in R$ acts on $V$ by a $D$-linear map, so $r \mapsto (v \mapsto rv)$ is a ring homomorphism $\rho : R \to \operatorname{End}(V_D)$. Its kernel is $\operatorname{Ann}(V)$.

## The definition

::: definition def:prmt-primitive (Left primitive ring, primitive ideal) {lean="none: Mathlib has IsSimpleModule and Module.End but no primitive rings"}
A ring $R$ is a **left primitive ring** when it has a faithful simple left module. An ideal $P$ of $R$ is a **primitive ideal** when $P = \operatorname{Ann}(V)$ for a simple left $R$-module $V$. With right modules in place of left modules we get right primitive rings.
:::

A simple module is not zero, and every module over the zero ring is zero. So the zero ring is not left primitive.

The ring $R/\operatorname{Ann}(V)$ acts on $V$, and $V$ is a faithful simple module over it, with the same submodules. Conversely, a faithful simple module $W$ of $R/P$ is a simple $R$-module with $\operatorname{Ann}(W) = P$. So an ideal $P$ is primitive exactly when $R/P$ is a left primitive ring. Also $\operatorname{Ann}(V)$ is the intersection of the left ideals $\operatorname{Ann}(v)$ for $v \neq 0$, which are maximal left ideals by A6, @prop:ssm-simple-cyclic.

::: proposition prop:prmt-basic (First properties) {lean="none: Mathlib has no primitive rings"}
Let $R$ be a ring.

1. If $R$ is a simple ring, then $R$ is left primitive.
2. If $R$ is left primitive, then $R$ is a [[prime-ring]].
3. If $R$ is commutative, then $R$ is left primitive exactly when $R$ is a field.
4. Every maximal ideal of $R$ is primitive, and every primitive ideal of $R$ is prime.
:::

::: proof
1. A simple ring is not $0$. The left ideals of $R$ other than $R$ form a set that contains $0$. A chain in it has its union in it, since no member of the chain contains $1$. So [[zorns-lemma|Zorn's lemma]] (A2, @thm:fld-zorn) gives a maximal left ideal $\mathfrak{m}$, and $V = R/\mathfrak{m}$ is simple by A6, @prop:ssm-simple-cyclic. The ideal $\operatorname{Ann}(V)$ is not $R$, since $1 \cdot (1 + \mathfrak{m}) \neq 0$. As $R$ is simple, $\operatorname{Ann}(V) = 0$.

2. Let $V$ be a faithful simple module. Then $R \neq 0$. Let $a, b \in R$ with $aRb = 0$ and $b \neq 0$. As $V$ is faithful, there is $v \in V$ with $bv \neq 0$. The submodule $Rbv$ is not zero, so $Rbv = V$. Then $aV = aRbv = 0$, and $a = 0$. By the element form @prop:prsr-elements, $R$ is prime.

3. A field $k$ is a simple module over itself, and it is faithful. Conversely, let $R$ be commutative with a faithful simple module $V$. Then $V \cong R/\mathfrak{m}$ for a maximal left ideal $\mathfrak{m}$. If $x \in \mathfrak{m}$ and $r \in R$, then $x(r + \mathfrak{m}) = rx + \mathfrak{m} = 0$. If $x(1 + \mathfrak{m}) = 0$, then $x \in \mathfrak{m}$. So $\operatorname{Ann}(V) = \mathfrak{m}$, and faithfulness gives $\mathfrak{m} = 0$. So $0$ is a maximal ideal: for $x \neq 0$ we get $Rx = R$, and $x$ is a unit. So $R$ is a field.

4. If $M$ is a maximal ideal, then $R/M$ is a simple ring, so it is left primitive by part 1, and $M$ is primitive. If $P$ is primitive, then $R/P$ is left primitive, so it is prime by part 2, and $P$ is prime by @prop:prsr-elements.
:::

::: example ex:prmt-matrix (Matrix rings and the Weyl algebra)
Let $D$ be a division ring and $R = M_n(D)$. The columns $V = D^n$ form a simple left $R$-module (A6, @prop:ssm-matrix-simple). It is faithful, since $A e_j$ is column $j$ of $A$. By A6, @ex:ssm-end-column, $\operatorname{End}_R(V) \cong D^{\mathrm{op}}$, and the endomorphisms are the right products by elements of $D$. So the division ring of $V$ in the sense of @eq:prmt-right-action is $D$ itself, acting on columns from the right, and $\dim V_D = n$.

The Weyl algebra $A_1(\mathbb{Q})$ acts faithfully on $V = \mathbb{Q}[x]$, by its definition as a ring of operators. The module is simple. If $f \neq 0$ has degree $d$, then $\partial^d f$ is a nonzero constant $c$, and $g c^{-1} \partial^d$ sends $f$ to any $g$. So $A_1(\mathbb{Q})$ is left primitive. We find its division ring in @sec:prmt-examples.
:::

The ring $\mathbb{Z}$ is commutative and not a field, so it is not left primitive. Its primitive ideals are the ideals $P$ with $\mathbb{Z}/P$ a field, the ideals $p\mathbb{Z}$ for primes $p$.

::: check chk:prmt-primitive

1. Is $\mathbb{Z}/4$ left primitive? Which ideals of $\mathbb{Z}/12$ are primitive?
2. Let $R = M_2(\mathbb{Q})$ and $V = \mathbb{Q}^2$. Which maps of $V$ form the division ring $D$?
3. Show that $\operatorname{Ann}(V) \subseteq \operatorname{Ann}(v)$ for each $v$, and give $v \in \mathbb{Q}^2$ with $\operatorname{Ann}(v) \neq \operatorname{Ann}(\mathbb{Q}^2)$ over $M_2(\mathbb{Q})$.
:::
