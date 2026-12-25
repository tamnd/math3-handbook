---
title: Hom of modules
---

## Maps between modules

For left $R$-modules $M$ and $N$, $\operatorname{Hom}_R(M, N)$ is the set of homomorphisms $M \to N$ (@def:modh-homomorphism). With $(f + g)(m) = f(m) + g(m)$ it is an abelian group. Over a commutative ring it is also an $R$-module, with $(rf)(m) = rf(m)$ (@prop:modh-hom-module). Over a ring that is not commutative, $rf$ need not be $R$-linear, since $(rf)(sm) = rsf(m)$ and $s(rf)(m) = srf(m)$ can differ. @sec:hadj-adjunction gets a module structure from a bimodule instead.

Maps between modules act on these groups. A homomorphism $u: M' \to M$ gives $u^*: \operatorname{Hom}_R(M, N) \to \operatorname{Hom}_R(M', N)$, $h \mapsto hu$, and $v: N \to N'$ gives $v_*: \operatorname{Hom}_R(M, N) \to \operatorname{Hom}_R(M, N')$, $h \mapsto vh$. Both are additive. The rules $(uu')^* = u'^* u^*$, $(vv')_* = v_* v'_*$ and $v_* u^* = u^* v_*$ follow from the associative law: for example, both sides of the last rule send $h$ to $vhu$.

## Maps out of a cyclic module

A homomorphism out of $R/I$ is fixed by the image of $1 + I$, and this image must be killed by $I$. For a left ideal $I$ and a left $R$-module $N$, put
$$ N[I] = \{ n \in N : an = 0 \text{ for all } a \in I \} . $$

::: proposition prop:hadj-cyclic-hom (Maps out of a cyclic module)
1. Let $I$ be a left ideal of $R$ and $N$ a left $R$-module. The map $\operatorname{Hom}_R(R/I, N) \to N[I]$, $f \mapsto f(1 + I)$, is an isomorphism of abelian groups.
2. Let $R$ be a principal ideal domain, let $a, b \in R$ be nonzero and let $d = \gcd(a, b)$. Then $\operatorname{Hom}_R(R/(a), R/(b)) \cong R/(d)$ as $R$-modules. The homomorphisms are $x + (a) \mapsto c\tfrac{b}{d}x + (b)$ for $c \in R$, and $c$ and $c'$ give the same map exactly when $c \equiv c' \pmod d$.
:::

::: proof
1. Let $n = f(1 + I)$. For $a \in I$, $an = f(a + I) = f(0) = 0$, so $n \in N[I]$. Conversely, for $n \in N[I]$ put $f_n(r + I) = rn$. If $r + I = r' + I$, then $r - r' \in I$ and $(r - r')n = 0$, so $f_n$ is well defined, and it is $R$-linear. Since $f(r + I) = rf(1 + I)$, the maps $f \mapsto f(1 + I)$ and $n \mapsto f_n$ are inverse to each other. Both are additive.

2. Here $R$ is commutative, so $N[I]$ is a submodule and the map of part 1 is $R$-linear. Let $N = R/(b)$ and $I = (a)$. Write $a = da'$ and $b = db'$ with $a'$ and $b'$ coprime. For $x \in R$, $b \mid ax$ exactly when $b' \mid a'x$, that is, when $b' \mid x$. So $N[(a)]$ is the set of classes $cb' + (b)$. The map $c \mapsto cb' + (b)$ from $R$ onto $N[(a)]$ has kernel $\{c : db' \mid cb'\} = (d)$. By part 1 the homomorphism that sends $1 + (a)$ to $cb' + (b)$ is $x + (a) \mapsto cb'x + (b)$.
:::

::: lean prop:hadj-cyclic-hom
:::

For $R = \mathbb{Z}$, part 2 is @prop:modh-hom-cyclic. For $\mathbb{Z}/4 \to \mathbb{Z}/6$ we get $d = 2$ and $b/d = 3$, so the two homomorphisms are $x \mapsto 0$ and $x \mapsto 3x$. @fig:hadj-cyclic draws the second one. For $R = k[x]$, part 2 is the tool of @sec:hadj-commuting.

::: figure fig:hadj-cyclic {fig=a6-hadj-cyclic width=0.85}
The homomorphisms $\mathbb{Z}/4 \to \mathbb{Z}/6$. (a) The map $x \mapsto 3x$ on two clocks: $0$ and $2$ go to $0$, and $1$ and $3$ go to $3$. (b) The candidates for the image of $1$: an element $y$ of $\mathbb{Z}/6$ gives a homomorphism exactly when $4y = 0$, and only $y = 0$ and $y = 3$ pass.
:::

::: example ex:hadj-cyclic (Groups of homomorphisms over the integers)
1. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Z}) = 0$, since $\mathbb{Z}$ has no nonzero element killed by $n$.
2. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/n$. The elements of $\mathbb{Q}/\mathbb{Z}$ killed by $n$ are the classes of $0, \tfrac1n, \dots, \tfrac{n-1}{n}$.
3. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Z}) = 0$. Let $f: \mathbb{Q} \to \mathbb{Z}$ be additive. For each $n \geq 1$, $f(1) = nf(\tfrac1n)$, so every $n$ divides $f(1)$ and $f(1) = 0$. Then $bf(\tfrac ab) = f(a) = af(1) = 0$, so $f(\tfrac ab) = 0$.
4. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}, M) \cong M$ for each abelian group $M$ (@prop:modh-hom-from-r).
:::

## Sums and products

A map out of a direct sum is a family of maps, one on each summand. A map into a product is a family of coordinate maps. Let $\iota_i: M_i \to \bigoplus_i M_i$ be the inclusions and $\pi_j: \prod_j N_j \to N_j$ the projections.

::: proposition prop:hadj-sums-products (Hom, sums and products)
Let $(M_i)_{i \in I}$ and $(N_j)_{j \in J}$ be families of left $R$-modules, and let $M$ and $N$ be left $R$-modules.

1. $\operatorname{Hom}_R\bigl(\bigoplus_i M_i, N\bigr) \cong \prod_i \operatorname{Hom}_R(M_i, N)$, $f \mapsto (f\iota_i)_i$.
2. $\operatorname{Hom}_R\bigl(M, \prod_j N_j\bigr) \cong \prod_j \operatorname{Hom}_R(M, N_j)$, $f \mapsto (\pi_j f)_j$.
3. If $I$ and $J$ are finite, $\operatorname{Hom}_R\bigl(\bigoplus_i M_i, \bigoplus_j N_j\bigr)$ is the group of matrices $[f_{ji}]$ with $f_{ji} \in \operatorname{Hom}_R(M_i, N_j)$, and composition is the product of matrices.
:::

::: proof
1. Each element of $\bigoplus_i M_i$ is a finite sum $\sum_i \iota_i(m_i)$, so $f$ is fixed by the maps $f\iota_i$. Conversely, for maps $f_i: M_i \to N$, the map $f\bigl((m_i)_i\bigr) = \sum_i f_i(m_i)$ is a finite sum, it is $R$-linear, and $f\iota_i = f_i$. The bijection is additive.

2. A map $f$ into the product is fixed by its coordinates $\pi_j f$. Conversely, for maps $f_j: M \to N_j$, the map $m \mapsto (f_j(m))_j$ is $R$-linear with coordinates $f_j$.

3. For finite $J$ the direct sum and the product are the same module. By parts 1 and 2, $f$ is fixed by the maps $f_{ji} = \pi_j f \iota_i$. For $g$ out of $\bigoplus_j N_j$, the rule $\sum_j \iota_j \pi_j = 1$ gives $\pi_k g f \iota_i = \sum_j (\pi_k g \iota_j)(\pi_j f \iota_i)$.
:::

::: lean prop:hadj-sums-products
:::

Part 3 needs $J$ finite. For infinite $J$, a map into $\bigoplus_j N_j$ can have infinitely many nonzero coordinates $\pi_j f$, so $\operatorname{Hom}(M, \bigoplus_j N_j)$ can be larger than $\bigoplus_j \operatorname{Hom}(M, N_j)$. Let $M = \bigoplus_{n \geq 1} \mathbb{Z}$ and $J = \{1, 2, \dots\}$. The identity map of $M$ is in $\operatorname{Hom}(M, \bigoplus_j \mathbb{Z})$, but all its coordinates are nonzero, so it is not in $\bigoplus_j \operatorname{Hom}(M, \mathbb{Z})$. In the same way, part 1 gives a product and not a sum: $\operatorname{Hom}_{\mathbb{Z}}\bigl(\bigoplus_{n \geq 1} \mathbb{Z}, \mathbb{Z}\bigr) \cong \prod_{n \geq 1} \mathbb{Z}$, which is not countable.

## Finite abelian groups

Let $A = \bigoplus_i \mathbb{Z}/a_i$ and $B = \bigoplus_j \mathbb{Z}/b_j$. By @prop:hadj-sums-products and @prop:hadj-cyclic-hom,
$$ \operatorname{Hom}_{\mathbb{Z}}(A, B) \cong \bigoplus_{i, j} \mathbb{Z}/\gcd(a_i, b_j) . $$ {#eq:hadj-hom-groups}
This is the same list of cyclic groups as for $A \otimes B$ in @eq:tnsm-groups. So $\operatorname{Hom}(A, B) \cong A \otimes B$ for finite abelian groups, with the invariant factors of @alg:tnsm-groups. The isomorphism depends on the chosen decompositions of $A$ and $B$.

::: algorithm alg:hadj-hom-groups (Hom between finite abelian groups) {lean="none: the proof needs the second part of the result on Hom between cyclic groups, which is not in Lean yet"}
Input: the invariant factors $a_1 \mid \dots \mid a_s$ of $A$, with generators $u_i$, and $b_1 \mid \dots \mid b_t$ of $B$, with generators $w_j$. Output: the invariant factors of $\operatorname{Hom}(A, B)$, and a generator of each cyclic summand of @eq:hadj-hom-groups.

1. for each pair $(i, j)$: $g_{ij} \gets \gcd(a_i, b_j)$
2. $\varphi_{ij} \gets$ the map with $u_i \mapsto (b_j/g_{ij})\, w_j$ and $u_k \mapsto 0$ for $k \neq i$
3. $d_1 \mid \dots \mid d_u \gets$ the invariant factors of $\bigoplus_{i, j} \mathbb{Z}/g_{ij}$, by steps 2 to 7 of @alg:tnsm-groups
4. return $d_1, \dots, d_u$ and the maps $\varphi_{ij}$

The map $\varphi_{ij}$ has order $g_{ij}$, and the order of $\operatorname{Hom}(A, B)$ is $\prod_{i, j} g_{ij}$.
:::

For $A = B = \mathbb{Z}/2 \oplus \mathbb{Z}/4$ the gcds are $2, 2, 2, 4$. So the ring $\operatorname{End}(A)$ has $32$ elements, and as a group it is $(\mathbb{Z}/2)^3 \oplus \mathbb{Z}/4$. The function `HomGroups` in `examples/A6/hom` follows this algorithm, and the test `TestHomGroups` checks these numbers.

::: check chk:hadj-hom
1. Find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Z}/9)$ and list its maps.
2. Find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/4 \oplus \mathbb{Z}, \mathbb{Q}/\mathbb{Z})$.
3. Show that $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z}, \mathbb{Z}) = 0$.
4. Find the order of $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/3 \oplus \mathbb{Z}/9)$.
:::
