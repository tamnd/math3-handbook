---
title: The inverse problem
---

The sections so far started with a polynomial and found its group. The **inverse Galois problem** asks the reverse: given a finite group $G$, is there a Galois extension $L/\mathbb{Q}$ with $\operatorname{Gal}(L/\mathbb{Q}) \cong G$? Equivalently, is $G$ the group of some polynomial in $\mathbb{Q}[x]$? Nobody knows the answer for all finite groups. This section proves it for abelian groups and surveys the rest.

## Abelian groups

The cyclotomic fields have abelian groups, and their subfields give every abelian group.

::: theorem thm:cgal-abelian-inverse (Every finite abelian group occurs over Q) {lean="none: the proof needs primes in arithmetic progressions, which is left to a later pass"}
Let $A$ be a finite abelian group. Then there is a Galois extension $E/\mathbb{Q}$, inside a cyclotomic field, with $\operatorname{Gal}(E/\mathbb{Q}) \cong A$.
:::

::: proof
By @thm:fab-structure, $A \cong C_{n_1} \times \dots \times C_{n_r}$ for some $n_j \geq 2$. By @prop:cycl-primes-1-mod-n, part 2, there are infinitely many primes $p \equiv 1 \pmod{n_j}$ for each $j$. So we can choose distinct primes $p_1, \dots, p_r$ with $p_j \equiv 1 \pmod{n_j}$. Put $m = p_1 \cdots p_r$ and $G = \operatorname{Gal}(\mathbb{Q}(\zeta_m)/\mathbb{Q})$.

By @thm:cycl-galois-group, $G \cong (\mathbb{Z}/m\mathbb{Z})^\times$. The Chinese remainder theorem (@cor:rcrt-f1) gives a ring isomorphism $\mathbb{Z}/m \cong \prod_j \mathbb{Z}/p_j$, and the units of a product are the products of units (@prop:rcrt-units-product). So
$$ G \cong (\mathbb{Z}/p_1)^\times \times \dots \times (\mathbb{Z}/p_r)^\times \cong C_{p_1 - 1} \times \dots \times C_{p_r - 1} , $$
since each $(\mathbb{Z}/p_j)^\times$ is cyclic (@prop:fab-field-cyclic). Since $n_j$ divides $p_j - 1$, the map $g \mapsto g^{(p_j - 1)/n_j}$ sends $C_{p_j - 1}$ onto its subgroup of order $n_j$, which is $C_{n_j}$. Together these maps give a surjective homomorphism $G \to A$. Let $N$ be its kernel and $E$ the fixed field of $N$. The group $G$ is abelian, so $N$ is normal, and by @thm:ftgt-fundamental, part 3, $E/\mathbb{Q}$ is Galois with group $G/N \cong A$.
:::

::: example ex:cgal-abelian-small (Two small cases)
1. For $A = C_3$, take $p = 7$. The subgroup of order 2 in $(\mathbb{Z}/7)^\times$ is $\{\pm 1\}$, and its fixed field is the real subfield $\mathbb{Q}(\zeta_7 + \zeta_7^{-1})$. The minimal polynomial of $2\cos(2\pi/7)$ is $x^3 + x^2 - 2x - 1$, the cubic with $\Delta = 49$ of @ex:cgal-cubic-discriminants.
2. For $A = C_2 \times C_2$, take $p_1 = 3$ and $p_2 = 5$. Then $G \cong C_2 \times C_4$, and $E$ is the fixed field of the squares. It is $\mathbb{Q}(\sqrt{-3}, \sqrt 5)$, since $\sqrt{-3} \in \mathbb{Q}(\zeta_3)$ and $\sqrt 5 \in \mathbb{Q}(\zeta_5)$ by @prop:cycl-quadratic-subfield.
:::

The Kronecker-Weber theorem (@thm:cycl-kronecker-weber) adds the converse: every abelian extension of $\mathbb{Q}$ lies in a cyclotomic field. So every abelian extension of $\mathbb{Q}$ lies in some cyclotomic field, though not always in one of the fields $\mathbb{Q}(\zeta_m)$ with $m$ odd and squarefree that the proof uses; $\mathbb{Q}(i)$, for example, does not.

## Beyond abelian groups

For nonabelian groups there is no such uniform supply of fields. The main tool is a theorem of Hilbert. A polynomial $f \in \mathbb{Q}(t)[x]$ has a Galois group over the field $\mathbb{Q}(t)$ of rational functions. Hilbert showed that most values of $t$ keep it.

::: proposition prop:cgal-hilbert-irreducibility (Hilbert's irreducibility theorem) {lean="none: Hilbert's irreducibility theorem is not in Mathlib, and its proof is beyond this volume"}
Let $f \in \mathbb{Q}[t_1, \dots, t_k][x]$ be irreducible and separable over the field $\mathbb{Q}(t_1, \dots, t_k)$, with group $G$. Then there are infinitely many $c \in \mathbb{Q}^k$ for which $f(c, x)$ is irreducible over $\mathbb{Q}$ with group $G$.
:::

We do not prove it, and the notes of the chapter point to proofs. Apply it to the general polynomial
$$ f = x^n - t_1x^{n-1} + t_2x^{n-2} - \dots + (-1)^nt_n , $$
whose coefficients are new variables. Its roots $y_1, \dots, y_n$ satisfy $t_k = e_k(y_1, \dots, y_n)$, and they are independent variables. So its splitting field is $\mathbb{Q}(y_1, \dots, y_n)$. Every permutation of the $y_i$ is an automorphism over $\mathbb{Q}(t)$, and the group is $S_n$. By Hilbert's theorem, $S_n$ is the group of a polynomial in $\mathbb{Q}[x]$ for every $n$. Hilbert obtained $A_n$ in the same paper.

The other results need more tools. Shafarevich proved that every finite solvable group occurs over $\mathbb{Q}$. Noether asked when the field of invariants of a group acting on $\mathbb{Q}(y_1, \dots, y_n)$ is itself a field of rational functions. When it is, Hilbert's theorem gives the group over $\mathbb{Q}$, but for some groups the answer is no. Rigidity methods realize most finite simple groups. All sporadic simple groups but one, the Mathieu group $M_{23}$, are known to occur over $\mathbb{Q}$ [@malle1999].

## The groups of order at most 8

Every group of order at most 8 occurs as the group of a polynomial in this volume. The table gives one polynomial for each.

| order | group | polynomial | where |
| --- | --- | --- | --- |
| 1 | $1$ | $x$ | |
| 2 | $C_2$ | $x^2 + 1$ | |
| 3 | $C_3$ | $x^3 - 3x + 1$ | @ex:cgal-cubic-groups |
| 4 | $C_4$ | $x^4 - 4x^2 + 2$ | @ex:cgal-quartic-groups |
| 4 | $V_4$ | $x^4 + 1$ | @ex:cgal-quartic-groups |
| 5 | $C_5$ | $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$ | @ex:cgal-sextic-four |
| 6 | $C_6$ | $\Phi_7$ | @thm:cycl-galois-group |
| 6 | $S_3$ | $x^3 - 2$ | @ex:cgal-cubic-groups |
| 7 | $C_7$ | $x^7 + x^6 - 12x^5 - 7x^4 + 28x^3 + 14x^2 - 9x + 1$ | a Gauss period of $\zeta_{29}$ |
| 8 | $C_8$ | $x^8 + x^7 - 7x^6 - 6x^5 + 15x^4 + 10x^3 - 10x^2 - 4x + 1$ | $2\cos(2\pi/17)$ |
| 8 | $C_4 \times C_2$ | $\Phi_{15}$ | @thm:cycl-galois-group |
| 8 | $C_2^3$ | $x^8 - 40x^6 + 352x^4 - 960x^2 + 576$ | $\sqrt 2 + \sqrt 3 + \sqrt 5$ |
| 8 | $D_4$ | $x^4 - 2$ | @prop:ftgt-d4 |
| 8 | $Q_8$ (@def:cos-quaternion) | $x^8 - 24x^6 + 144x^4 - 288x^2 + 144$ | $\sqrt{(2 + \sqrt 2)(3 + \sqrt 3)}$ |

The $C_7$ row is the minimal polynomial of the Gauss period $\zeta + \zeta^{12} + \zeta^{17} + \zeta^{28}$ for $\zeta = \zeta_{29}$, the sum over the subgroup of order 4 of $(\mathbb{Z}/29)^\times$ (@def:cycl-gauss-period). Its field is the fixed field of that subgroup, cyclic of degree 7. The $C_8$ row is the real subfield of $\mathbb{Q}(\zeta_{17})$. The $Q_8$ row is the hardest. The field $\mathbb{Q}(\sqrt{(2 + \sqrt 2)(3 + \sqrt 3)})$ is a classical example: it is Galois over $\mathbb{Q}$, of degree 8, and its group is the quaternion group (@exr:cgal-q8).

::: check chk:cgal-inverse
1. Follow the proof of @thm:cgal-abelian-inverse for $A = C_5$. Which prime and which cyclotomic field does it use?
2. Why can the proof not use the same prime $p$ twice, for $A = C_2 \times C_2$?
3. Is $x^4 + 1$ a specialization of the general quartic with group $S_4$? Does this contradict Hilbert's theorem?
:::
