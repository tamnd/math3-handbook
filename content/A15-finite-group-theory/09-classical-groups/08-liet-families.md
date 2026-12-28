---
title: The families of Lie type
---

The classical groups are not a loose collection. In this section we compare them through their flags. Then we give the full list of the families to which they belong.

## Isotropic flags and frames

In Chapter 8 a complete flag of $\mathbb{F}_q^n$ is a chain with one subspace of each dimension $1, \dots, n - 1$. If there is a form, we use only totally isotropic subspaces. Let $V$ be a space of dimension $2m$ over $\mathbb{F}_q$ with a nondegenerate alternating form. A *complete isotropic flag* is a chain $T_1 \subset T_2 \subset \cdots \subset T_m$ of totally isotropic subspaces with $\dim T_i = i$.

Let $(e_1, f_1), \dots, (e_m, f_m)$ be pairwise orthogonal hyperbolic pairs. The set of the $2m$ points $\langle e_i \rangle, \langle f_i \rangle$ is an *isotropic frame*. A flag *belongs* to the frame if points of the frame span all its subspaces.

::: proposition prop:liet-flags (Flags of the symplectic group) {lean="none: not in Mathlib"}
Let $G = \mathrm{Sp}_{2m}(q)$, where $q$ is a power of the prime $p$.

1. $G$ is transitive on the complete isotropic flags, and their number is $\prod_{i=1}^m\dfrac{q^{2i} - 1}{q - 1}$.
2. The stabilizer of such a flag has order $q^{m^2}(q - 1)^m$. It has a normal subgroup of order $q^{m^2}$, which is a Sylow $p$-subgroup of $G$. Each $p$-subgroup of $G$ fixes a complete isotropic flag.
3. The setwise stabilizer of a frame permutes the $2m$ points of the frame as a group $W$ of order $2^mm!$. This group is regular on the flags that belong to the frame.
:::

::: proof
For 1, @cor:liet-witt moves $T_m$ to each other subspace of dimension $m$ that is totally isotropic, and its stabilizer induces $\mathrm{GL}(T_m)$, which is transitive on the complete flags of $T_m$. For the number, there are $(q^{2m} - 1)/(q - 1)$ points $T_1$. The other $T_i$ satisfy $T_1 \subset T_i \subset T_1^\perp$. They give a complete isotropic flag of $T_1^\perp/T_1$, a space of dimension $2m - 2$ with a nondegenerate alternating form. We use induction.

For 2, we divide $|G|$ from @thm:liet-orders by the number of flags. An element of the stabilizer acts on each $T_i/T_{i-1}$ as a scalar. This gives a homomorphism to $(\mathbb{F}_q^\times)^m$. It is onto, because of the maps $e_i \mapsto a_ie_i$, $f_i \mapsto a_i^{-1}f_i$ and the flag with $T_i = \langle e_1, \dots, e_i \rangle$. So the kernel has order $q^{m^2}$, the full power of $p$ in $|G|$. Each $p$-subgroup lies in a conjugate of the kernel by @thm:syl-second.

For 3, in the frame $\langle e_i \rangle$ and $\langle f_i \rangle$ are not collinear, and all other pairs are. So the $m$ pairs are permuted, and there are at most $2^mm!$ permutations. All of them occur: permute the indices, and use the maps with $e_i \mapsto f_i$, $f_i \mapsto -e_i$ that fix the other basis vectors. A flag of the frame is a sequence of $m$ points from different pairs. There are $2m(2m - 2) \cdots 2 = 2^mm!$ of them, and exactly one element of $W$ moves a given one to another one.
:::

::: figure fig:liet-frame {fig=a15-liet-frame width=0.55}
The frame of $\mathrm{Sp}_4(q)$. The full points are the four points of the frame, and the empty ones are its four totally isotropic planes. Each edge is a flag. The marked edge is the flag $\langle e_1 \rangle \subset \langle e_1, e_2 \rangle$. The dashed lines are the axes of the two reflections that move it to the edges beside it.
:::

::: example ex:liet-octagon (The octagon)
For $m = 2$ the frame has four points and four planes $\langle e_1, e_2 \rangle$, $\langle e_2, f_1 \rangle$, $\langle f_1, f_2 \rangle$, $\langle f_2, e_1 \rangle$. In @fig:liet-frame they are the eight corners of an octagon, and the eight flags are its edges. The group $W$ has order 8. It consists of the symmetries of the octagon that map points to points, so it is $D_4$. Two reflections generate it: the exchange of $e_1$ and $e_2$, together with $f_1$ and $f_2$, and the exchange of $\langle e_2 \rangle$ and $\langle f_2 \rangle$.
:::

For $\mathrm{SL}_n(q)$ the same things are in Chapter 8. A frame has $n$ points, $W$ is $S_n$, and the number of complete flags is $\prod_{i=1}^n(q^i - 1)/(q - 1)$. Compare the two products. In each case the factors are $(q^d - 1)/(q - 1) = 1 + q + \cdots + q^{d-1}$. The numbers $d$ are $2, \dots, n$ for $\mathrm{SL}_n(q)$ and $2, 4, \dots, 2m$ for $\mathrm{Sp}_{2m}(q)$. If we put $q = 1$ into the polynomials, we get $n!$ and $2^mm!$, the order of $W$. So the numbers $d$ belong to the finite group $W$, and $q$ only comes in through the powers.

This is the pattern of all groups of Lie type. The group $W$ is called the Weyl group in A9, where it comes from a Lie algebra. The theory of these groups in general uses four more names. The stabilizer of a complete flag is a Borel subgroup, the stabilizers of the smaller flags are the parabolic subgroups, a BN-pair describes how the group is put together from a Borel subgroup and $W$, and the building is the geometry of all flags. G19, A26 and G25 develop this.

## The list

Chevalley found in 1955 one construction for all types of simple Lie algebras over the complex numbers [@chevalley1955c]. For each type and each finite field it gives a group. The types are $A_m, B_m, C_m, D_m$, which lead to classical groups, and $E_6, E_7, E_8, F_4, G_2$. The unitary groups are not of this kind, but there is a second construction. Let $\sigma$ be the automorphism $g \mapsto (\bar g^{T})^{-1}$ of $\mathrm{SL}_n(q^2)$. The elements with $\sigma(g) = g$ are the matrices of $\mathrm{SU}_n(q)$ in an orthonormal basis. Steinberg took the elements that such a *twisted* automorphism fixes in other groups [@steinberg1959a]. A twisted type has a number in front that gives the order of the symmetry, for example ${}^2A_m$. Suzuki [@suzuki1960] and Ree [@ree1961; @ree1961a] found the last families, ${}^2B_2$, ${}^2G_2$ and ${}^2F_4$. They exist only for odd powers of 2 or 3.

::: theorem thm:liet-table (The simple groups of Lie type) {lean="none: stated without proof, and not in Mathlib"}
Let $q$ be a power of a prime. The groups in the table are nonabelian simple groups of the given order, except for the eight groups in the list below it. Here $\mathrm{P}\Omega$ is the derived group of the orthogonal group modulo its scalars.

| type | group | order times $c$ | $c$ |
| --- | --- | --- | --- |
| $A_m$, $m \ge 1$ | $\mathrm{PSL}_{m+1}(q)$ | $q^{m(m+1)/2}\prod_{i=2}^{m+1}(q^i - 1)$ | $\gcd(m + 1, q - 1)$ |
| ${}^2A_m$, $m \ge 2$ | $\mathrm{PSU}_{m+1}(q)$ | $q^{m(m+1)/2}\prod_{i=2}^{m+1}(q^i - (-1)^i)$ | $\gcd(m + 1, q + 1)$ |
| $B_m$, $m \ge 3$, $q$ odd | $\mathrm{P}\Omega_{2m+1}(q)$ | $q^{m^2}\prod_{i=1}^m(q^{2i} - 1)$ | $2$ |
| $C_m$, $m \ge 2$ | $\mathrm{PSp}_{2m}(q)$ | $q^{m^2}\prod_{i=1}^m(q^{2i} - 1)$ | $\gcd(2, q - 1)$ |
| $D_m$, $m \ge 4$ | $\mathrm{P}\Omega_{2m}^+(q)$ | $q^{m(m-1)}(q^m - 1)\prod_{i=1}^{m-1}(q^{2i} - 1)$ | $\gcd(4, q^m - 1)$ |
| ${}^2D_m$, $m \ge 4$ | $\mathrm{P}\Omega_{2m}^-(q)$ | $q^{m(m-1)}(q^m + 1)\prod_{i=1}^{m-1}(q^{2i} - 1)$ | $\gcd(4, q^m + 1)$ |
| ${}^3D_4$ | | $q^{12}(q^8 + q^4 + 1)(q^6 - 1)(q^2 - 1)$ | $1$ |
| $G_2$ | | $q^6(q^6 - 1)(q^2 - 1)$ | $1$ |
| $F_4$ | | $q^{24}(q^{12} - 1)(q^8 - 1)(q^6 - 1)(q^2 - 1)$ | $1$ |
| $E_6$ | | $q^{36}(q^{12} - 1)(q^9 - 1)(q^8 - 1)(q^6 - 1)(q^5 - 1)(q^2 - 1)$ | $\gcd(3, q - 1)$ |
| ${}^2E_6$ | | $q^{36}(q^{12} - 1)(q^9 + 1)(q^8 - 1)(q^6 - 1)(q^5 + 1)(q^2 - 1)$ | $\gcd(3, q + 1)$ |
| $E_7$ | | $q^{63}\prod(q^d - 1)$, $d = 2, 6, 8, 10, 12, 14, 18$ | $\gcd(2, q - 1)$ |
| $E_8$ | | $q^{120}\prod(q^d - 1)$, $d = 2, 8, 12, 14, 18, 20, 24, 30$ | $1$ |
| ${}^2B_2$, $q = 2^{2k+1}$ | $\mathrm{Sz}(q)$ | $q^2(q^2 + 1)(q - 1)$ | $1$ |
| ${}^2G_2$, $q = 3^{2k+1}$ | | $q^3(q^3 + 1)(q - 1)$ | $1$ |
| ${}^2F_4$, $q = 2^{2k+1}$ | | $q^{12}(q^6 + 1)(q^4 - 1)(q^3 + 1)(q - 1)$ | $1$ |

The exceptions are as follows.

- $\mathrm{PSL}_2(2)$, $\mathrm{PSL}_2(3)$, $\mathrm{PSU}_3(2)$ and ${}^2B_2(2)$ are solvable.
- $\mathrm{PSp}_4(2)$, $G_2(2)$ and ${}^2F_4(2)$ have simple derived groups of index 2.
- ${}^2G_2(3)$ has a simple derived group of index 3.
:::

We proved the theorem for $A_m$ in Chapter 8, and Sections 9.5 and 9.6 prove it for $C_m$ and ${}^2A_m$. The rest we only state. The lecture notes of Steinberg [@steinberg2016] contain a proof for all families together, and [@malletesterman2011] derives the orders from the theory of algebraic groups. No proof in this book uses the statement.

The simple derived group of ${}^2F_4(2)$ has order $17971200$ and is called the *Tits group* [@tits1964]. It is in no family. The derived group of $G_2(2)$ is $\mathrm{PSU}_3(3)$, and the one of ${}^2G_2(3)$ is $\mathrm{PSL}_2(8)$ [@steinberg2016]. So their orders are $12096/2 = 6048$ and $1512/3 = 504$.

We also know that some small groups occur twice in lists: $\mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5) \cong A_5$ and $\mathrm{PSL}_2(9) \cong A_6$ (@thm:pslq-isomorphisms), $\mathrm{PSL}_2(7) \cong \mathrm{PSL}_3(2)$ (@thm:pslq-168), and $\mathrm{PSL}_4(2) \cong A_8$, $\mathrm{PSp}_4(2)' \cong A_6$ from Section 9.7. The conditions on $m$ in the table avoid others: $\mathrm{P}\Omega_5(q)$ and $\mathrm{P}\Omega_6^\pm(q)$ are groups of type $C_2$, $A_3$ and ${}^2A_3$. One more is $\mathrm{PSp}_4(3) \cong \mathrm{PSU}_4(2)$, see [@wilson2009]. The two groups have the same order by @ex:liet-small-orders. For odd $q$ and $m \ge 3$ the groups of type $B_m$ and $C_m$ have the same order too, but they are not isomorphic [@steinberg2016].

::: figure fig:liet-families {fig=a15-liet-families width=0.95}
The families of simple groups of Lie type. Upper row: the types of Chevalley's paper of 1955. Lower row: the twisted types, each below the type from which it comes, with the year of the paper.
:::

Together with the cyclic groups of prime order and the groups $A_n$, these families contain all finite simple groups except 26. That is the classification of the finite simple groups, the subject of Chapter 11 and of A24.

::: check chk:liet-families
1. How many complete isotropic flags has the space of $\mathrm{Sp}_4(2)$? Compare with the picture of Section 9.1.
2. What is the order of ${}^2B_2(8)$? Is it divisible by 3?
3. Which numbers $d$ belong to $G_2$, and which order do you expect for its group $W$?
:::
