---
title: Isotypic components and the socle
---

## Grouping the simple summands

A semisimple module can be a direct sum of simple modules in many ways. In $k^2$ over a field $k$, each pair of distinct lines gives one. What does not depend on the choice is the number of summands of each type. We group the summands by their isomorphism class.

::: definition def:ssm-isotypic (Isotypic component)
Let $M$ be a left $R$-module and $S$ a simple left $R$-module. The **isotypic component** $M_S$ of $M$ of type $S$ is the sum of all submodules of $M$ that are isomorphic to $S$.
:::

::: lean def:ssm-isotypic
:::

::: proposition prop:ssm-isotypic (The isotypic decomposition)
Let $M = \bigoplus_{i \in I} S_i$ with simple submodules $S_i$, and let $S$ be simple. Then
$$ M_S = \bigoplus_{i \,:\, S_i \cong S} S_i , $$ {#eq:ssm-isotypic}
and $M = \bigoplus_S M_S$, with one $S$ from each isomorphism class.
:::

::: proof
Let $T \subseteq M$ be a submodule with $T \cong S$, and let $\pi_i : M \to S_i$ be the projections of the direct sum. By @thm:ssm-schur, $\pi_i$ restricted to $T$ is $0$ unless $S_i \cong T \cong S$. Each $t \in T$ is the sum of its components $\pi_i(t)$, so $T \subseteq \bigoplus_{S_i \cong S} S_i$. This gives one inclusion of @eq:ssm-isotypic, and the other is clear. Each $S_i$ lies in exactly one $M_S$, so $M = \bigoplus_S M_S$.
:::

::: lean prop:ssm-isotypic
:::

So the isotypic components do not depend on the decomposition. When $M$ is a finite direct sum, the number $n_S$ of indices $i$ with $S_i \cong S$ does not depend on it either. A direct sum $S_1 \oplus \dots \oplus S_r$ of simple modules has the composition series $S_1 \oplus \dots \oplus S_r \supset S_2 \oplus \dots \oplus S_r \supset \dots \supset 0$, with the factors $S_1, \dots, S_r$. By the Jordan-Hölder theorem (@thm:flen-jordan-holder), $n_S$ is the number of composition factors of $M$ isomorphic to $S$. It is the *multiplicity* of $S$ in $M$, and $M_S \cong S^{n_S}$.

The multiplicity can be found without a decomposition. Let $D = \operatorname{End}_R(S)$. The maps $S \to M$ form a right vector space $\operatorname{Hom}_R(S, M)$ over $D$, with $\varphi \cdot d = \varphi \circ d$.

::: proposition prop:ssm-multiplicity (Multiplicity as a dimension) {lean="none: the proof needs Hom out of a direct sum and Schur's lemma over a division ring, a long argument that is not in Lean yet"}
Let $M = S_1 \oplus \dots \oplus S_r$ with simple $S_i$, and $S$ simple with $D = \operatorname{End}_R(S)$. Then $n_S = \dim_D \operatorname{Hom}_R(S, M)$.
:::

::: proof
A map into a finite direct sum is the family of its components, so $\operatorname{Hom}_R(S, M) \cong \bigoplus_i \operatorname{Hom}_R(S, S_i)$ as right $D$-spaces. By @thm:ssm-schur, $\operatorname{Hom}_R(S, S_i) = 0$ when $S_i \not\cong S$. When $\alpha : S \to S_i$ is an isomorphism, each map $S \to S_i$ is $\alpha \circ d$ for one $d \in D$. So that summand has dimension $1$, and the dimensions add up to $n_S$.
:::

For an operator $A$ on $V$ and $S = k[x]/(x - \lambda)$, a map $S \to V_A$ is fixed by the image $v$ of $1$, and $v$ can be any vector with $Av = \lambda v$. So $\operatorname{Hom}(S, V_A)$ is the eigenspace of $\lambda$, and for a diagonalizable $A$ the multiplicity is its dimension. For $M = \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$ and $S = \mathbb{Z}/2$, the maps $S \to M$ are given by the elements $v$ with $2v = 0$. They form $(\mathbb{Z}/2)^2$, so $n_S = 2$.

For an operator $A$ on $\mathbb{C}^n$ that is diagonalizable, the simple summands of $V_A$ are lines $\mathbb{C}[x]/(x - \lambda)$, one type for each eigenvalue $\lambda$. The isotypic components are the eigenspaces, and the multiplicities are their dimensions. For $\mathbb{Q}[C_6]$ as a module over itself, the four summands of @eq:ssm-x6 have four types, so each isotypic component is one summand, with multiplicity $1$.

## The endomorphisms

::: theorem thm:ssm-end-isotypic (Endomorphisms of a semisimple module)
Let $S_1, \dots, S_r$ be simple left $R$-modules, no two isomorphic, with $D_i = \operatorname{End}_R(S_i)$, and let $M = S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$. Then
$$ \operatorname{End}_R(M) \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) . $$ {#eq:ssm-end-isotypic}
:::

::: proof
Write $M = T_1 \oplus \dots \oplus T_N$ with $N = n_1 + \dots + n_r$, where each $T_a$ is a copy of some $S_i$. Let $\iota_a : T_a \to M$ and $\pi_a : M \to T_a$ be the inclusions and the projections, so that $\sum_a \iota_a \pi_a = \mathrm{id}_M$. An endomorphism $f$ gives the matrix of maps $f_{ab} = \pi_a f \iota_b : T_b \to T_a$, and $f = \sum_{a, b} \iota_a f_{ab} \pi_b$. Then
$$ (fg)_{ac} = \pi_a f \Bigl(\sum_b \iota_b \pi_b\Bigr) g \iota_c = \sum_b f_{ab} \, g_{bc} , $$
so composition is the product of matrices. So $f \mapsto (f_{ab})$ is an isomorphism of rings from $\operatorname{End}_R(M)$ onto the matrices with $f_{ab} \in \operatorname{Hom}_R(T_b, T_a)$.

By @thm:ssm-schur, $f_{ab} = 0$ when $T_a$ and $T_b$ are copies of different $S_i$. So the matrix has diagonal blocks, one for each $i$, as in @fig:ssm-isotypic. The block of $S_i$ is an $n_i \times n_i$ matrix with entries in $\operatorname{Hom}_R(S_i, S_i) = D_i$, and the product of blocks is the product of matrices over $D_i$. This gives @eq:ssm-end-isotypic.
:::

::: lean thm:ssm-end-isotypic
:::

::: figure fig:ssm-isotypic {fig=a6-ssm-isotypic width=0.85}
The module $M = S_1^2 \oplus S_2$, with $S_1 \not\cong S_2$, and the matrix of an endomorphism. The entries between the two copies of $S_1$ lie in $D_1 = \operatorname{End}(S_1)$, the entry of $S_2$ lies in $D_2$, and the entries between $S_1$ and $S_2$ are $0$ by Schur's lemma. So $\operatorname{End}(M) \cong M_2(D_1) \times D_2$.
:::

@fig:ssm-isotypic shows the shape of the matrices. For example, let $A = \operatorname{diag}(2, 2, 3)$ over $\mathbb{Q}$. Then $V_A \cong S_1^2 \oplus S_2$ with $S_1 = \mathbb{Q}[x]/(x - 2)$ and $S_2 = \mathbb{Q}[x]/(x - 3)$, and $D_1 = D_2 = \mathbb{Q}$. The theorem says that the matrices that commute with $A$ form $M_2(\mathbb{Q}) \times \mathbb{Q}$, of dimension $5$. These are the block diagonal matrices with an arbitrary $2 \times 2$ block and a $1 \times 1$ block, as a direct computation confirms.

## The socle

A module that is not semisimple still has a largest semisimple submodule.

::: definition def:ssm-socle (Socle)
The **socle** $\operatorname{soc}(M)$ of a left $R$-module $M$ is the sum of all simple submodules of $M$, and $0$ when there are none.
:::

::: lean def:ssm-socle
:::

The socle is semisimple by its definition, and each semisimple submodule lies in it. So $M$ is semisimple exactly when $\operatorname{soc}(M) = M$. An $R$-linear map $f : M \to N$ sends each simple submodule to $0$ or to a simple submodule, so $f(\operatorname{soc} M) \subseteq \operatorname{soc} N$.

::: proposition prop:ssm-socle-zn (The socle of a cyclic group) {lean="none: the proof needs the simple subgroups of a finite cyclic group, a long argument that is not in Lean yet"}
Let $n \geq 2$, and let $r$ be the product of the distinct primes that divide $n$. Then $\operatorname{soc}(\mathbb{Z}/n)$ is the subgroup generated by $n/r$, and it is cyclic of order $r$. So $\mathbb{Z}/n$ is semisimple exactly when $n$ has no square factor. In the same way, for a field $k$ and $f \in k[x]$ nonconstant, $\operatorname{soc}(k[x]/(f)) = (f/r)/(f)$, where $r$ is the product of the distinct monic irreducible factors of $f$.
:::

::: proof
A simple submodule of $\mathbb{Z}/n$ is a subgroup of prime order $p$, with $p \mid n$. The cyclic group $\mathbb{Z}/n$ has one subgroup of each order that divides $n$, and the one of order $p$ is generated by $n/p$. So the socle is the subgroup generated by the $n/p$ with $p \mid n$, which is generated by their gcd. If $q^e$ is the exact power of the prime $q$ in $n$, then $q^{e-1}$ is the least power of $q$ among the $n/p$. So the gcd is $n/r$, and the subgroup it generates has order $r$. It is all of $\mathbb{Z}/n$ exactly when $r = n$. The proof for $k[x]/(f)$ is the same, with the submodules $(g)/(f)$ for the monic divisors $g$ of $f$, and $\dim k[x]/(h) = \deg h$ for a monic irreducible $h$ in place of the order.
:::

For $n = 72 = 2^3 \cdot 3^2$ we get $r = 6$, and $\operatorname{soc}(\mathbb{Z}/72)$ is the subgroup generated by $12$, of order $6$ (@fig:ssm-socle). Its two simple submodules are generated by $36$ and by $24$, of orders $2$ and $3$. For $f = x^n$ we get $r = x$, and the socle of $k[x]/(x^n)$ is the line spanned by $x^{n-1}$. In the language of operators, it is the kernel of the nilpotent Jordan block, a line, while the module has dimension $n$.

::: figure fig:ssm-socle {fig=a6-ssm-socle width=0.9}
The twelve subgroups of $\mathbb{Z}/72$, with $(d)$ the subgroup generated by $d$, ordered by inclusion. The two simple subgroups $(36)$ and $(24)$, of orders $2$ and $3$, are in the accent colour, with their sum, the socle $(12)$ of order $6$.
:::

::: check chk:ssm-isotypic
1. Find the isotypic components of $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$ and its ring of endomorphisms.
2. Find $\operatorname{soc}(\mathbb{Z}/100)$ and $\operatorname{soc}(\mathbb{Z}/4 \oplus \mathbb{Z}/2)$.
3. What is the dimension of the matrices that commute with $\operatorname{diag}(1, 1, 1, 2)$?
:::
