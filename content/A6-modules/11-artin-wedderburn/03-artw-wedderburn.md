---
title: Wedderburn's theorem
---

## A simple Artinian ring is a matrix ring

The matrix rings $M_n(D)$ are simple and left Artinian. Wedderburn proved in 1908 that for algebras of finite dimension there are no others [@wedderburn1908], and Artin extended it in 1927 to rings with both chain conditions on left ideals [@artin1927]. Hopkins later showed that the descending chain condition is enough [@hopkins1939], as Chapter 12 explains. The proof below uses only that condition.

::: theorem thm:artw-wedderburn (Wedderburn's theorem)
Let $R$ be a simple ring that is left Artinian. Then $R \cong M_n(D)$ for a division ring $D$ and an integer $n \geq 1$. The integer $n$ is unique, and $D$ is unique up to isomorphism.
:::

::: lean thm:artw-wedderburn
:::

The proof has four steps (@fig:artw-wedderburn-plan). The ring $R$ has a minimal left ideal $L$. Then ${}_R R$ is a sum of copies of $L$. The endomorphisms of ${}_R R$ are the ring $R^{\mathrm{op}}$, and the endomorphisms of $L^n$ are matrices.

::: figure fig:artw-wedderburn-plan {fig=a6-artw-wedderburn-plan width=1.0}
The four steps of the proof of @thm:artw-wedderburn, with $E = \operatorname{End}_R(L)$. The Artinian condition gives $L$, @lem:artw-minimal-semisimple gives $R \cong L^n$, @thm:lmod-end-of-r gives $\operatorname{End}_R({}_R R) \cong R^{\mathrm{op}}$, and @thm:ssm-end-isotypic gives the matrices.
:::

::: proof
Step 1. Since $R \neq 0$ is left Artinian, the set of nonzero left ideals has a minimal element $L$ (@def:flen-artinian-module). It is a minimal left ideal.

Step 2. By @lem:artw-minimal-semisimple, ${}_R R \cong L^n$ for some $n \geq 1$.

Step 3. By @thm:lmod-end-of-r, $R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R)$.

Step 4. Let $E = \operatorname{End}_R(L)$, a division ring by Schur's lemma (@thm:ssm-schur). By @thm:ssm-end-isotypic with one type, $\operatorname{End}_R(L^n) \cong M_n(E)$. Together,
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong \operatorname{End}_R(L^n) \cong M_n(E) . $$
Take the opposite of both sides. The transpose $A \mapsto A^{\mathsf{T}}$ is an isomorphism $M_n(E)^{\mathrm{op}} \cong M_n(E^{\mathrm{op}})$, since $(AB)^{\mathsf{T}}$ computed in $E$ is $B^{\mathsf{T}} A^{\mathsf{T}}$ computed in $E^{\mathrm{op}}$. So $R \cong M_n(D)$ with $D = E^{\mathrm{op}}$, a division ring.

Uniqueness. Let $R \cong M_n(D) \cong M_m(D')$. By @thm:artw-matrix-simple, $R$ has one simple module $S$ up to isomorphism, and $S \cong D^n$. Its endomorphism ring is $D^{\mathrm{op}}$, and also $D'^{\mathrm{op}}$, so $D \cong D'$. The columns give ${}_R R \cong S^n$ and ${}_R R \cong S^m$. By the Jordan-Hölder theorem (@thm:flen-jordan-holder) the length of ${}_R R$ is unique, so $n = m$.
:::

For $R = M_2(\mathbb{Q})$ the proof gives back what we know. The first column $L = C_1$ is a minimal left ideal, ${}_R R = C_1 \oplus C_2 \cong L^2$, and $E = \operatorname{End}_R(L) \cong \mathbb{Q}$. So $R \cong M_2(\mathbb{Q})$ with $n = 2$.

Chapter 9 noted after @def:flen-left-artinian that the left and the right chain conditions can differ (@prop:flen-left-not-right). For simple rings they agree: a simple left Artinian ring is right Artinian too, since $M_n(D)$ is. A simple ring that is not Artinian, such as the Weyl algebra, is not a matrix ring over a division ring (@prop:artw-weyl-simple).

::: pitfall pit:artw-artinian-needed
The Artinian condition cannot be dropped, and neither can simplicity. The Weyl algebra is simple and not Artinian. The ring $\mathbb{Z}/4$ is Artinian and not simple, and it is not of the form $M_n(D)$. It is commutative, a commutative $M_n(D)$ is a field, and $\mathbb{Z}/4$ has the nonzero nilpotent $2$. Also $2\mathbb{Z}/4$ is a nonzero nilpotent ideal (@sec:artw-nilpotent). Note that the theorem uses the left Artinian condition, not the condition on two-sided ideals: a simple ring has only two two-sided ideals, so that condition holds for each simple ring.
:::

## Quaternions over other rings

Wedderburn's theorem also tells a matrix ring from a division ring by counting. Let $R$ be a simple ring that contains a field $k$ inside its center, with $\dim_k R = 4$. Its left ideals are subspaces, so $R$ is left Artinian, and $R \cong M_n(D)$ by @thm:artw-wedderburn. The isomorphism is $k$-linear, because $k$ is central and goes to the scalar matrices of $Z(D)$. So $4 = n^2 \dim_k D$, and $R$ is a division ring ($n = 1$), or $R \cong M_2(k)$. A nonzero zero divisor rules out the first case.

Let $\mathbb{H}_{\mathbb{Z}} = \{ a + bi + cj + dk : a, b, c, d \in \mathbb{Z} \}$, a subring of $\mathbb{H}$, and let $\mathbb{H}_m = \mathbb{H}_{\mathbb{Z}} / m \mathbb{H}_{\mathbb{Z}}$. For an odd prime $p$ the ring $\mathbb{H}_p$ is simple. Let $J \neq 0$ be an ideal and $x = a + bi + cj + dk \in J$, $x \neq 0$. Conjugation by $i$ fixes $1$ and $i$ and changes the signs of $j$ and $k$. So $x + ixi^{-1} = 2(a + bi)$ lies in $J$, and conjugation by $j$ then gives $4a, 4bi \in J$. In the same way $4cj, 4dk \in J$. One coefficient is nonzero, and $4$, $i$, $j$, $k$ are units, so $J$ contains a unit.

For $p = 3$ the ring $\mathbb{H}_3$ is simple of dimension $4$ over $\mathbb{F}_3$, and $\mathbb{F}_3$ lies in its center. It has a zero divisor:
$$ (1 + i + j)(1 - i - j) = 1 - (i + j)^2 = 1 - (i^2 + ij + ji + j^2) = 1 + 2 = 3 = 0 . $$
So $\mathbb{H}_3 \cong M_2(\mathbb{F}_3)$. The same holds for each odd prime $p$, since a finite division ring is commutative (@exr:rng-wedderburn) and $ij \neq ji$ in $\mathbb{H}_p$. Over $\mathbb{Q}$ the rational quaternions are a division ring, since $(a + bi + cj + dk)(a - bi - cj - dk) = a^2 + b^2 + c^2 + d^2$.

## Rieffel's proof

Rieffel gave in 1965 a proof on one page that does not use semisimple modules [@rieffel1965]. Let $L$ be a nonzero left ideal of a ring $R$, and let $E = \operatorname{End}_R(L)$. Then $L$ is a left $E$-module by $f \cdot x = f(x)$. Each $r \in R$ gives the map $\lambda(r) : L \to L$, $x \mapsto rx$. It commutes with each $f \in E$, so $\lambda(r) \in \operatorname{End}_E(L)$, and $\lambda : R \to \operatorname{End}_E(L)$ is a ring homomorphism.

::: proposition prop:artw-rieffel (Rieffel's theorem) {lean="none: Rieffel's proof needs a chain of steps with a two-sided ideal, a long argument that is not in Lean yet"}
Let $R$ be a simple ring, $L$ a nonzero left ideal, and $E = \operatorname{End}_R(L)$. Then $\lambda : R \to \operatorname{End}_E(L)$ is an isomorphism of rings.
:::

::: proof
The kernel of $\lambda$ is a two-sided ideal. It does not contain $1$, since $\lambda(1)$ is the identity of $L \neq 0$. So the kernel is $0$, and $\lambda$ is injective.

For $x \in L$, right multiplication $\rho_x : L \to L$, $y \mapsto yx$, is a map of left $R$-modules, so $\rho_x \in E$. Let $\varphi \in \operatorname{End}_E(L)$ and $l \in L$. Since $\varphi$ commutes with $\rho_x$, we get $\varphi(lx) = \varphi(l)x$ for all $x \in L$, that is,
$$ \varphi \circ \lambda(l) = \lambda(\varphi(l)) . $$ {#eq:artw-rieffel}
So $\lambda(L)$ is a left ideal of $\operatorname{End}_E(L)$. Now $LR$ is a nonzero two-sided ideal of $R$, so $LR = R$, and $1 = \sum_i l_i r_i$ with $l_i \in L$, $r_i \in R$. By @eq:artw-rieffel,
$$ \varphi = \varphi \circ \lambda(1) = \sum_i \varphi \circ \lambda(l_i) \circ \lambda(r_i) = \lambda\Bigl( \sum_i \varphi(l_i) r_i \Bigr) . $$
So $\lambda$ is onto.
:::

Rieffel's theorem gives a second proof of @thm:artw-wedderburn. Take $L$ minimal. Then $E$ is a division ring by Schur's lemma, and $L$ is a vector space over $E$. Suppose $x_1, x_2, \dots$ are linearly independent over $E$. Let $I_m$ be the set of $r \in R$ with $r x_1 = \dots = r x_m = 0$. These left ideals descend. Extend $x_1, \dots, x_{m+1}$ to a basis of $L$. The $E$-linear map that kills $x_1, \dots, x_m$ and fixes the other basis vectors does not kill $x_{m+1}$. By Rieffel's theorem it is $\lambda(r)$ for some $r$, so $r \in I_m$ and $r \notin I_{m+1}$. This contradicts the Artinian condition. So $L \cong E^n$ for some $n$, and by @thm:lmod-end-free
$$ R \cong \operatorname{End}_E(E^n) \cong M_n(E^{\mathrm{op}}) . $$

::: check chk:artw-wedderburn
1. For $R = M_3(\mathbb{H})$, what are $n$ and $D$ in @thm:artw-wedderburn?
2. Let $R$ be simple and left Artinian, with a simple module of dimension $6$ over a field $k$ inside the center. If $\dim_k R = 36$, find $n$ and $\dim_k D$, where $R \cong M_n(D)$.
3. In Rieffel's theorem for $R = M_2(\mathbb{Q})$ and $L = R$, what is $E$?
:::
