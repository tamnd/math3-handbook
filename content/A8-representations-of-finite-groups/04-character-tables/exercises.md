---
title: Exercises
---

::: exercise exr:ctab-klein {level=1}
Write the table of $C_2 \times C_2$ with @prop:ctab-direct-product. Check the row and column relations, and list the normal subgroups as intersections of kernels.
:::

::: exercise exr:ctab-centralizers {level=1}
Use @thm:ctab-column-orthogonality to find the orders of the centralizers and the class sizes of $D_5$ and of $A_4$ from the tables of @fig:ctab-dihedral and @fig:ctab-a4.
:::

::: exercise exr:ctab-s3-last-row {level=1}
The group $S_3$ has three classes and the linear characters $1$ and $\operatorname{sgn}$. Find the last row of its table with the method of Section 4.2, without a representation.
:::

::: exercise exr:ctab-a4-kernels {level=1}
From the table of $A_4$, find the kernel of each irreducible character, all normal subgroups of $A_4$, the derived subgroup and the center.
:::

::: exercise exr:ctab-column-proof {level=2}
Prove @thm:ctab-column-orthogonality a second way. Let $h \in G$ have the class $C$, and let $\delta_C$ be the function that is $1$ on $C$ and $0$ elsewhere.

1. Show that $\langle \delta_C, \chi \rangle = |C|\,\overline{\chi(h)}/|G|$.
2. Expand $\delta_C$ in the basis $\operatorname{Irr}(G)$ of the class functions (@thm:chor-basis), and evaluate at $g$.
:::

::: exercise exr:ctab-kernel-proof {level=2}
Let $\chi$ be the character of $\rho$, and let $Z(\chi) = \{g \in G : |\chi(g)| = \chi(1)\}$.

1. Show that $Z(\chi)$ is the set of the $g$ with $\rho(g)$ a scalar, and that it is a normal subgroup that contains $\ker\chi$.
2. Show that $Z(\chi)/\ker\chi$ is cyclic.
3. Find $Z(\psi)$ and $\ker\psi$ for the character $\psi$ of degree $2$ of $D_4$, and for $\psi$ of degree $3$ of $A_4$.
:::

::: exercise exr:ctab-direct-product-proof {level=2}
Prove @prop:ctab-direct-product without counting classes. Show that the $\chi \times \psi$ are orthonormal, and use @cor:chor-sum-squares to show that there are no other irreducible characters. Then give the degrees of the irreducible characters of $C_2 \times S_3$ and of $S_3 \times S_3$.
:::

::: exercise exr:ctab-d5 {level=2}
Use the table of $D_5$ in @fig:ctab-dihedral.

1. Check that $\psi_1$ and $\psi_2$ are orthonormal, using $\varphi^2 = \varphi + 1$.
2. Show that $\psi_1^2 = \chi_1 + \chi_2 + \psi_2$.
3. Find all normal subgroups of $D_5$ from the table.
:::

::: exercise exr:ctab-commuting-proof {level=2}
1. Prove @prop:ctab-commuting-pairs with Burnside's lemma (@thm:act-burnside) for the action of $G$ on itself by conjugation.
2. Let $G$ be a group that is not abelian. Show that $G/Z(G)$ is not cyclic, and that $k \le (|G| + |Z(G)|)/2$, where $k$ is the number of classes.
3. Deduce that two random elements of $G$ commute with the chance at most $5/8$, and that $D_4$ reaches it.
:::

::: exercise exr:ctab-s4-products {level=2}
In $S_4$, let $t$ be the class of transpositions.

1. Compute $z_tz_t$ with @thm:ctab-class-constants.
2. Check the result by counting products of two transpositions.
3. In how many ways is $(1\ 2\ 3\ 4)$ a product $xy$ of a transposition $x$ and a $3$-cycle $y$? Use the formula, and list the pairs.
:::

::: exercise exr:ctab-gl2f3-compute {level=2 compute=true}
Build $\mathrm{GL}_2(\mathbb{F}_3)$ as its $48$ matrices, or as permutations of the $8$ nonzero vectors of $\mathbb{F}_3^2$. Compute the classes with their orders and sizes, and run @alg:ctab-dixon and @alg:ctab-check. Find the rows that have $-I$ in their kernel, and match them with the table of $S_4$. Check that the table has $8$ classes and the degrees $1, 1, 2, 2, 2, 3, 3, 4$, and find where $i\sqrt{2}$ occurs.
:::

::: exercise exr:ctab-lean-commuting {level=2 lean=true}
Mathlib proves @prop:ctab-commuting-pairs as `card_comm_eq_card_conjClasses_mul_card`. Use it to prove the statement below. Here `Nat.card (ConjClasses G)` is the number $k$ of classes.

```lean
import Mathlib

example (G : Type*) [Group G] [Finite G] :
    Nat.card {p : G × G // Commute p.1 p.2} = Nat.card (ConjClasses G) * Nat.card G := by
  sorry
```
:::

::: lean exr:ctab-lean-commuting
:::

::: exercise exr:ctab-normal-proof {level=3}
Let $N$ be a normal subgroup of $G$, and let $\operatorname{Irr}(G \mid N)$ be the set of the $\chi \in \operatorname{Irr}(G)$ with $N \subseteq \ker\chi$.

1. Show that $\sum_{\chi \in \operatorname{Irr}(G \mid N)}\chi(1)^2 = |G : N|$.
2. Show that $\theta_N = \sum_{\chi \in \operatorname{Irr}(G \mid N)}\chi(1)\chi$ takes the value $|G : N|$ on $N$ and $0$ off $N$.
3. Deduce again that $N = \bigcap_{\chi \in \operatorname{Irr}(G \mid N)}\ker\chi$.
:::

::: exercise exr:ctab-class-constants-proof {level=3}
Let $C_1, \dots, C_m$ be classes, not necessarily different, with $h_t \in C_t$, and let $g \in G$. Let $N(g)$ be the number of tuples $(x_1, \dots, x_m)$ with $x_t \in C_t$ and $x_1x_2\cdots x_m = g$.

1. Show that
$$ N(g) = \frac{|C_1|\cdots|C_m|}{|G|}\sum_{\chi \in \operatorname{Irr}(G)}\frac{\chi(h_1)\cdots\chi(h_m)\overline{\chi(g)}}{\chi(1)^{m-1}} . $$
2. Check that the case $m = 1$ is @thm:ctab-column-orthogonality.
3. In $A_5$, count the triples $(x, y, w)$ with $x$ of order $2$, $y$ of order $3$, $w$ in the class of $(1\ 2\ 3\ 4\ 5)$, and $xyw = 1$.
:::

::: exercise exr:ctab-sl2f3 {level=3}
Let $G = \mathrm{SL}_2(\mathbb{F}_3)$.

1. Show that $|G| = 24$, that $-I$ is the only element of order $2$, and that $G/\{\pm I\} \cong A_4$, through the action on the four lines of $\mathbb{F}_3^2$.
2. Let $a = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $b = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Show that $aba^{-1}b^{-1} = -I$.
3. Assume that $G$ has $7$ classes. Show that the degrees of its irreducible characters are $1, 1, 1, 2, 2, 2, 3$.
:::

::: exercise exr:ctab-three-classes {level=3}
Let $G$ be a finite group with exactly three classes.

1. Let $c_2$ and $c_3$ be the orders of the centralizers of the two classes other than $\{1\}$. Show that $1 = 1/|G| + 1/c_2 + 1/c_3$.
2. Find all solutions with $c_2, c_3 \le |G|$.
3. Deduce that $G$ is $C_3$ or $S_3$.
:::

::: exercise exr:ctab-burnside-method {level=4 source=burnside1911}
Burnside computed tables over $\mathbb{C}$ from the class matrices. Let $G = D_4$, with the classes $1$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2s\}$ and $\{rs, r^3s\}$.

1. Compute the class matrices $M_r$ and $M_s$ of the classes of $r$ and $s$.
2. Show that $M_r$ has the eigenvalues $2, 2, -2, -2, 0$, so it does not split $\mathbb{C}^5$ into lines.
3. Split its eigenspaces with $M_s$, and recover the table of $D_4$.
4. Show for every group that a combination $\sum_i c_iM_i$ with suitable complex $c_i$ has $r$ different eigenvalues.
:::

::: exercise exr:ctab-dixon-mod-p {level=4 source=dixon1967}
Run @alg:ctab-dixon by hand for $A_4$. Number its classes $1$, $a$, $b$, $a'$, with $g = (1\ 2\ 3) \in a$, $(1\ 2)(3\ 4) \in b$ and $g^{-1} \in a'$.

1. Show that $e = 6$, and that $p = 7$ is the least prime with $p \equiv 1 \pmod 6$ and $p^2 > 48$.
2. Show that $M_a$ has the rows $(0, 1, 0, 0)$, $(0, 0, 0, 4)$, $(0, 3, 0, 0)$, $(4, 0, 4, 0)$.
3. Find the eigenvalues and the eigenvectors of $M_a$ modulo $7$.
4. Recover the degrees, and the values modulo $7$, with $z = 3$ as the element of order $6$.
5. Recover the value of a linear character at $g$ as an element of $\mathbb{Z}[\zeta_6]$ from the formula for $m_t$.
:::
