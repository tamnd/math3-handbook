---
title: Which twists give the same group
---

A semidirect product $N \rtimes_\varphi H$ depends on the action $\varphi$, and different actions can give the same group. Take $N = \mathbb{Z}/7$ and $H = \mathbb{Z}/3$. An action is fixed by $\varphi_1 = \mu_a$, multiplication by a unit $a$, and it must satisfy $\mu_a^3 = \mu_{a^3} = \mu_1$. So $a^3 \equiv 1 \pmod 7$, which gives $a = 1$, $2$ or $4$. The unit $a = 1$ gives the direct product $\mathbb{Z}/7 \times \mathbb{Z}/3 \cong \mathbb{Z}/21$. The units 2 and 4 give two groups of order 21 that are not abelian. This section shows that these two are isomorphic, and classifies the groups of order $pq$.

## Changing the twist

::: proposition prop:sdp-isomorphic-twists (Isomorphic twists)
Let $\varphi, \psi \colon H \to \operatorname{Aut}(N)$ be homomorphisms. Suppose that there are automorphisms $\alpha$ of $H$ and $\beta$ of $N$ with
$$ \psi_{\alpha(h)} = \beta \circ \varphi_h \circ \beta^{-1} \quad \text{for all } h \in H . $$ {#eq:sdp-twist}
Then $F(n, h) = (\beta(n), \alpha(h))$ is an isomorphism from $N \rtimes_\varphi H$ to $N \rtimes_\psi H$.
:::

::: proof
The map $F$ is a bijection, since $\alpha$ and $\beta$ are. For two elements,
$$ F\big((n_1, h_1)(n_2, h_2)\big) = F(n_1 \varphi_{h_1}(n_2), h_1 h_2) = (\beta(n_1) \, \beta(\varphi_{h_1}(n_2)), \ \alpha(h_1) \alpha(h_2)) . $$
In $N \rtimes_\psi H$,
$$ F(n_1, h_1) F(n_2, h_2) = (\beta(n_1) \, \psi_{\alpha(h_1)}(\beta(n_2)), \ \alpha(h_1) \alpha(h_2)) . $$
By @eq:sdp-twist, $\psi_{\alpha(h_1)}(\beta(n_2)) = \beta(\varphi_{h_1}(n_2))$, so the two agree.
:::

::: lean prop:sdp-isomorphic-twists
:::

Two cases are used most. With $\beta$ the identity, $\psi = \varphi \circ \alpha^{-1}$: we rename the elements of $H$. With $\alpha$ the identity, each $\psi_h$ is the conjugate of $\varphi_h$ by $\beta$ in $\operatorname{Aut}(N)$: we rename the elements of $N$.

Let $H = \mathbb{Z}/m$. A homomorphism $\varphi \colon \mathbb{Z}/m \to \operatorname{Aut}(N)$ is fixed by the automorphism $a = \varphi_1$, which must satisfy $a^m = \mathrm{id}$, and then $\varphi_h = a^h$. Let $\psi_1 = a^k$ with $\gcd(k, m) = 1$, and let $l$ be an inverse of $k$ modulo $m$. The automorphism $\alpha(h) = lh$ of $\mathbb{Z}/m$ gives $\psi_{\alpha(1)} = a^{kl} = a = \varphi_1$. So @eq:sdp-twist holds with $\beta = \mathrm{id}$. In words: the generators $a$ and $a^k$ of the same cyclic subgroup of $\operatorname{Aut}(N)$ give isomorphic products. For $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ we have $4 = 2^2$ and $\gcd(2, 3) = 1$, so the units 2 and 4 give the same group.

## Groups of order pq

Chapter 5 proved that a group of order $pq$, with primes $p < q$ and $p \nmid q - 1$, is cyclic (@prop:syl-order-pq-cyclic). Semidirect products settle the other case.

::: proposition prop:sdp-order-pq (Groups of order pq)
Let $p < q$ be primes with $p \mid q - 1$. Up to isomorphism there are exactly two groups of order $pq$: the cyclic group $\mathbb{Z}/pq$, and a group $\mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ that is not abelian, with $\varphi_1 = \mu_b$ for any $b$ of order $p$ in $U(q)$.
:::

::: proof
Let $|G| = pq$. The number $n_q$ of Sylow $q$-subgroups divides $p$ and is $1$ modulo $q$, by the Sylow theorems of Chapter 5. Since $p < q$, $n_q = 1$, and the Sylow $q$-subgroup $Q$ is normal. Let $P$ be a Sylow $p$-subgroup. By Lagrange's theorem $P \cap Q = \{e\}$, and $|P| \cdot |Q| = pq$, so $P$ is a complement of $Q$. Both are cyclic of prime order (@cor:cos-prime-order). By @thm:sdp-internal-semidirect, $G \cong \mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ for some $\varphi$.

By @prop:hom-aut-cyclic, $\operatorname{Aut}(\mathbb{Z}/q) = \{\mu_a : a \in U(q)\} \cong U(q)$. So $\varphi_1 = \mu_a$ with $a^p = 1$ in $U(q)$. If $a = 1$, then $G \cong \mathbb{Z}/q \times \mathbb{Z}/p \cong \mathbb{Z}/pq$ by @thm:sdp-crt.

Let $a \neq 1$. The elements $x$ of $U(q)$ with $x^p = 1$ are roots of the polynomial $x^p - 1$ over the field $\mathbb{Z}/q$. A polynomial of degree $p$ over a field has at most $p$ roots, by the factor theorem, as over $\mathbb{R}$. Since $p$ divides $|U(q)| = q - 1$, Cauchy's theorem (@thm:act-cauchy) gives an element $b$ of order $p$ in $U(q)$. Its $p$ powers are roots, so the roots are exactly the elements of $\langle b \rangle$. Hence $a = b^k$ with $0 < k < p$, and $\gcd(k, p) = 1$. By the discussion after @prop:sdp-isomorphic-twists, $a$ and $b$ give isomorphic products. So $G$ is isomorphic to the product for $b$.

This product is not abelian: $(0, 1)(1, 0) = (b, 1)$, while $(1, 0)(0, 1) = (1, 1)$, and $b \neq 1$. So the two groups are not isomorphic, and both exist.
:::

::: example ex:sdp-order-pq (Small orders)
1. Order 6, with $p = 2$ and $q = 3$: the groups are $\mathbb{Z}/6$ and $\mathbb{Z}/3 \rtimes \mathbb{Z}/2 \cong S_3$.
2. Order $2q$ for an odd prime $q$: the element of order 2 in $U(q)$ is $-1$, so the groups are $\mathbb{Z}/2q$ and the dihedral group $D_q$, by @prop:sdp-dihedral.
3. Order 21: the groups are $\mathbb{Z}/21$ and $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ with $\varphi_1 = \mu_2$. The second has one element of order 1, six of order 7 and fourteen of order 3. It is the subgroup of the affine group of $\mathbb{Z}/7$ of the maps $x \mapsto ax + b$ with $a \in \{1, 2, 4\}$.
4. Order $39 = 3 \cdot 13$: here $3 \mid 12$, so there are two groups of order 39. Order $35 = 5 \cdot 7$: here $5 \nmid 6$, so every group of order 35 is cyclic.
:::

## Sixteen elements

The proposition does not say that different twists always give different groups, and it does not say that equal groups need twists related by @eq:sdp-twist. For small cases a computer can compare the groups. Let $N = \mathbb{Z}/8$ and $H = \mathbb{Z}/2$. Here $\operatorname{Aut}(\mathbb{Z}/8) \cong U(8) = \{1, 3, 5, 7\}$, and every element of $U(8)$ squares to 1. So each $a \in U(8)$ gives an action $\varphi_1 = \mu_a$, and there are four semidirect products $G_a = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$. The group $U(8)$ is abelian, so conjugation in $\operatorname{Aut}(N)$ changes nothing, and $\operatorname{Aut}(\mathbb{Z}/2)$ is trivial. So @prop:sdp-isomorphic-twists does not relate any two of them.

The package `products` builds the four groups and counts:

| $a$ | center | elements of order 2 | elements of order 8 | the group |
| --- | --- | --- | --- | --- |
| 1 | 16 | 3 | 8 | $\mathbb{Z}/8 \times \mathbb{Z}/2$ |
| 3 | 2 | 5 | 4 | not abelian |
| 5 | 4 | 3 | 8 | not abelian |
| 7 | 2 | 9 | 4 | $D_8$ |

Two groups with different counts are not isomorphic, since an isomorphism keeps centers and orders. So the four groups are pairwise not isomorphic (@exr:sdp-eight-by-two). The last row is the dihedral group of the octagon, by @prop:sdp-dihedral. The four products are four of the fourteen groups of order 16.

::: check chk:sdp-classify
1. List the $a \in U(13)$ with $a^3 = 1$, and say which of them give isomorphic products $\mathbb{Z}/13 \rtimes \mathbb{Z}/3$.
2. How many groups of order 15 are there? Of order 57?
3. In $G_7 = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$, compute $(1, 1)^2$ and $(0, 1)(1, 0)(0, 1)^{-1}$.
:::
