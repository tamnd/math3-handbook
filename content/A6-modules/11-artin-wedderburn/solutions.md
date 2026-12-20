---
title: Solutions
---

## Check yourself

::: answer chk:artw-matrix-rings
1. Six. By @prop:artw-left-ideals they match the subspaces of $\mathbb{F}_3^2$: $0$, the whole space and the $(9 - 1)/2 = 4$ lines.
2. The matrices whose rows all have third entry $0$, that is, whose third column is $0$.
3. $\mathbb{Z}/6$ is not simple, since $(2)$ is a proper ideal other than $0$. $\mathbb{Z}/7$ is a field, so it is simple.
:::

::: answer chk:artw-simple-rings
1. By @prop:artw-matrix-ideals it is $M_2(n\mathbb{Z})$ with $n$ the gcd of the entries, so it is $M_2(3\mathbb{Z})$.
2. $M_3(\mathbb{H})$ is simple by @thm:artw-matrix-simple. $M_2(\mathbb{Z}/4)$ is not, since $M_2(2\mathbb{Z}/4)$ is a proper ideal other than $0$.
3. It uses $m f_m \neq 0$ in $PX - XP$, and that the derivative of $f$ taken $\deg f$ times is a nonzero constant. In characteristic $p$ both fail: $\partial^p X - X \partial^p = p \partial^{p-1} = 0$, and $(x^p)' = 0$.
:::

::: answer chk:artw-wedderburn
1. $n = 3$ and $D \cong \mathbb{H}$. The minimal left ideal is the first column $\mathbb{H}^3$, and $E \cong \mathbb{H}^{\mathrm{op}}$, so $E^{\mathrm{op}} \cong \mathbb{H}$.
2. $R \cong M_n(D)$, and the simple module $D^n$ has $n \dim_k D = 6$. Then $36 = n^2 \dim_k D = 6n$, so $n = 6$ and $D = k$.
3. $E = \operatorname{End}_R(R) \cong R^{\mathrm{op}}$, and $M_2(\mathbb{Q})^{\mathrm{op}} \cong M_2(\mathbb{Q})$ by the transpose.
:::

::: answer chk:artw-artin-wedderburn
1. Three: $\mathbb{C}$ of dimension $1$, and the two column modules $\mathbb{C}^3$ of the two factors $M_3(\mathbb{C})$. The two copies of $\mathbb{C}^3$ are not isomorphic, since different factors kill them.
2. By @cor:artw-closed, $5 = \sum n_i^2$, so $5 = 1 + 1 + 1 + 1 + 1$ or $5 = 4 + 1$. It is $\mathbb{C}^5$ or $\mathbb{C} \times M_2(\mathbb{C})$.
3. The rings with $r = 1$ in @thm:artw-artin-wedderburn, that is, the rings $M_n(D)$, the simple Artinian rings.
:::

::: answer chk:artw-nilpotent
1. $(6) = \{0, 6\}$, since $6^2 = 36 \equiv 0$. $\mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$ is semisimple.
2. For $x \in L$, $xa = 3x$, since $x E_{12} = 0$ and $x E_{22} = x$. So $La = 3L = L$. Then $e = a/3 = \begin{bmatrix} 0 & 1/3 \\ 0 & 1 \end{bmatrix}$ lies in $L$ and $ea = 3e = a$.
3. No, since it is not Artinian: $(x) \supsetneq (x^2) \supsetneq \dots$. It is a domain, so it has no nilpotent ideal other than $0$.
:::

::: answer chk:artw-group-algebras
1. $x^8 - 1 = \Phi_1 \Phi_2 \Phi_4 \Phi_8$, so $\mathbb{Q}[C_8] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i) \times \mathbb{Q}(\zeta_8)$. Over $\mathbb{R}$ the real roots $\pm 1$ give $\mathbb{R}^2$, and the $6$ other roots form $3$ conjugate pairs, so $\mathbb{R}[C_8] \cong \mathbb{R}^2 \times \mathbb{C}^3$.
2. The number of classes is the number of factors, $4$. $G$ is not abelian, since $\mathbb{C}[G]$ is not commutative.
3. One class is $\{1\}$, so $\mathbb{C}[G]$ has a factor $\mathbb{C}$. Two classes would give $12 = 1 + n^2$, and $11$ is not a square.
:::

::: answer chk:artw-commutative
1. Over $\mathbb{Q}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ gives $\mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$. Over $\mathbb{C}$ it splits into four linear factors, which gives $\mathbb{C}^4$.
2. $x^2 + 1$ is irreducible over $\mathbb{F}_3$, since $-1$ is not a square mod $3$, so the ring is the field $\mathbb{F}_9$. Over $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, so $x + 1$ is a nonzero nilpotent and the ring is not semisimple.
3. Exactly when $n$ is squarefree. Then $\mathbb{Z}/n$ is a product of fields $\mathbb{F}_p$. If $p^2 \mid n$, then $n/p$ is a nonzero nilpotent.
:::

## Exercises

::: solution exr:artw-q-m2q
1. The simple modules are $\mathbb{Q}$, on which $M_2(\mathbb{Q})$ acts as $0$, and $\mathbb{Q}^2$, on which $\mathbb{Q}$ acts as $0$. Both have endomorphism ring $\mathbb{Q}$.
2. ${}_R R = \mathbb{Q} \oplus C_1 \oplus C_2$ with $C_j$ the columns of $M_2(\mathbb{Q})$, each isomorphic to $\mathbb{Q}^2$. The dimensions give $1 + 2 + 2 = 5$.
:::

::: solution exr:artw-m3h
$\dim_{\mathbb{R}} R = 9 \cdot 4 = 36$. The simple module is $S = \mathbb{H}^3$, the columns, with $\dim_{\mathbb{R}} S = 12$. By @thm:artw-matrix-simple, $\operatorname{End}_R(S) \cong \mathbb{H}^{\mathrm{op}}$, and $q \mapsto \bar q$ gives $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$. There are $36 / 12 = 3$ copies, one for each column.
:::

::: solution exr:artw-c-c4
$\mathbb{C}[C_4] \cong \mathbb{C}[x]/(x^4 - 1)$, and $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$ has distinct roots, so @thm:artw-commutative gives $\mathbb{C}^4$. The idempotent is $e = \frac{1}{4}(1 - ix - x^2 + ix^3)$. Then $xe = \frac{1}{4}(i + x - ix^2 - x^3) = ie$, so $x^k e = i^k e$. Hence $e \cdot e = \frac{1}{4}(1 - i \cdot i - i^2 + i \cdot i^3) e = \frac{1}{4}(1 + 1 + 1 + 1) e = e$.
:::

::: solution exr:artw-which-simple
$M_3(\mathbb{F}_5)$ and $\mathbb{H}$ are simple and semisimple (@thm:artw-matrix-simple). $\mathbb{Z}/7 \times \mathbb{Z}/7$ is semisimple, and not simple because of the ideal $\mathbb{Z}/7 \times 0$. $T_2(\mathbb{Q})$ is neither, since $\mathbb{Q} E_{12}$ is a nilpotent two-sided ideal (@thm:artw-no-nilpotent). $A_1(\mathbb{Q})$ is simple and not semisimple, since it is not Artinian (@prop:artw-weyl-simple). $\mathbb{Z}$ is neither.
:::

::: solution exr:artw-m2z-ideals
1. The gcd of $4, 6, 10$ is $2$, so @prop:artw-matrix-ideals gives $M_2(2\mathbb{Z})$.
2. The rows of $BA$ are integer combinations of the rows of $A$, so $L$ is a left ideal. For $A = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix} \in L$, $A E_{21} = \begin{bmatrix} 2 & 0 \\ 0 & 0 \end{bmatrix}$ has the row $(2, 0) \notin \mathbb{Z}(1, 2)$.
3. Reduction mod $n$ of each entry is a ring map $M_2(\mathbb{Z}) \to M_2(\mathbb{Z}/n)$ onto, with kernel $M_2(n\mathbb{Z})$. Its ideals are $M_2(m\mathbb{Z})/M_2(n\mathbb{Z})$ with $m \mid n$, so it is simple exactly when $n$ is prime.
:::

::: solution exr:artw-r-c3
$\mathbb{R}[C_3] \cong \mathbb{R}[x]/(x^3 - 1)$, and $x^3 - 1 = (x - 1)(x^2 + x + 1)$ with the second factor irreducible over $\mathbb{R}$. So @thm:artw-commutative gives $\mathbb{R} \times \mathbb{C}$. With $e = \frac{1}{3}(1 + x + x^2)$, $xe = e$ and $e^2 = \frac{1}{3}(1 + x + x^2) e = e$. The other idempotent is $1 - e = \frac{1}{3}(2 - x - x^2)$. Over $\mathbb{C}$ the three roots are distinct, so $\mathbb{C}[C_3] \cong \mathbb{C}^3$, and $\mathbb{Q}[C_3] \cong \mathbb{Q} \times \mathbb{Q}(\zeta_3)$.
:::

::: solution exr:artw-d4-q8
1. $r^2$ is central, so $e_\pm = \frac{1}{2}(1 \pm r^2)$ are central idempotents. In $\mathbb{R}[D_4] e_+$, $r^2 = 1$, and this is $\mathbb{R}[C_2 \times C_2] \cong \mathbb{R}^4$. The matrices $\rho(r)$ and $\rho(s)$ satisfy $\rho(r)^4 = \rho(s)^2 = I$ and $\rho(s)\rho(r)\rho(s)^{-1} = \rho(r)^{-1}$, and $\rho(r)^2 = -I$. So $\rho$ is defined on $\mathbb{R}[D_4] e_-$. Since $e_- r^2 = -e_-$, this ring is spanned by $e_-$, $e_- r$, $e_- s$, $e_- rs$, so its dimension is at most $4$. Its image contains $I$, $\rho(r)$, $\rho(s)$ and $\rho(rs) = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, a basis of $M_2(\mathbb{R})$. So $\mathbb{R}[D_4] e_- \cong M_2(\mathbb{R})$.
2. As in the proof of @thm:artw-sum-of-squares, the class sums form a basis of the center. The classes are $\{1\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, sr^2\}$ and $\{sr, sr^3\}$, so the basis is $1$, $r^2$, $r + r^3$, $s + sr^2$, $sr + sr^3$. The center of $\mathbb{R}^4 \times M_2(\mathbb{R})$ is $\mathbb{R}^4 \times \mathbb{R} I$, also of dimension $5$.
:::

::: solution exr:artw-center-mnd
Let $A$ be central. From $A E_{ij} = E_{ij} A$ for all $i, j$, the entries of $A$ outside the diagonal are $0$ and the diagonal entries are equal, so $A = cI$. From $A (dI) = (dI) A$, $c$ commutes with each $d \in D$. Conversely such $cI$ is central. For fields, an isomorphism $M_n(D) \cong M_m(D')$ maps the center $D$ onto the center $D'$, so $D \cong D'$. Comparing dimensions over the center gives $n^2 = m^2$.
:::

::: solution exr:artw-q-c3c3
By @alg:artw-blocks, $C_3 \times C_3$ has $8$ elements of order $3$, so $a_3 = 8/2 = 4$. $C_9$ has $2$ elements of order $3$ and $6$ of order $9$, so $a_3 = 1$ and $a_9 = 6/6 = 1$. The first ring has $5$ simple factors and the second has $3$, so they differ by the uniqueness in @thm:artw-artin-wedderburn. Over $\mathbb{C}$ both groups are abelian of order $9$, so both algebras are $\mathbb{C}^9$.
:::

::: solution exr:artw-brauer-fails
1. For $A \in R$, $A E_{11} = a_{11} E_{11}$ and $A E_{13} = a_{11} E_{13}$, since $A$ is upper triangular. So both lines are left ideals, and they are minimal since they have dimension $1$.
2. $\mathbb{Q} E_{11} = R E_{11}$ with $E_{11}^2 = E_{11}$, and $R(1 - E_{11})$ is a complement. For $L = \mathbb{Q} E_{13}$, $L^2 = 0$. By the argument at the start of @sec:artw-nilpotent, a left ideal with a complement is $Re$ with $e^2 = e \in L$, so $e = e^2 = 0$. So $L$ has no complement. The first line satisfies $L^2 \neq 0$, as @lem:artw-brauer needs, and the second shows that this condition cannot be dropped.
:::

::: solution exr:artw-weyl-char-p
By induction $\partial X^m - X^m \partial = m X^{m-1}$. For $m = p$ this is $0$, so $X^p$ commutes with $\partial$ and with $X$, and it is central. On $k[x]$, $X^p$ is the product by $x^p$, which is not $0$, so $X^p \neq 0$ in $A$. On $k[x]/(x^p)$ the operators are defined, since $\frac{d}{dx}(x^p g) = x^p g'$, and $X^p$ acts as $0$. So the two-sided ideal $A X^p$ acts as $0$ there, while $1$ does not. Thus $A X^p \neq A$.
:::

::: solution exr:artw-central-idempotents
Let $I$ be a two-sided ideal and $e_i$ the identity of $R_i$. Then $e_i I \subseteq I \cap R_i$, a two-sided ideal of $R_i$, so it is $0$ or $R_i$. Since $x = \sum e_i x$, $I = \prod_{i \in S} R_i$ with $S = \{i : e_i I \neq 0\}$. A central idempotent $e$ has components $e e_i$ central and idempotent in the simple ring $R_i$, so $R_i e e_i$ is $0$ or $R_i$. In the second case $e_i = r e e_i$ for some $r$, and $e e_i = e_i (e e_i) = r (e e_i)^2 = r e e_i = e_i$, since $R_i$ has identity $e_i$. So $e e_i$ is $0$ or $e_i$. So $e = \sum_{i \in S} e_i$, and it is not a sum of two orthogonal nonzero central idempotents exactly when $|S| = 1$.
:::

::: solution exr:artw-dim8
1. By @cor:artw-closed, $8 = \sum n_i^2$ with $n_i \leq 2$. This gives $\mathbb{C}^8$, $\mathbb{C}^4 \times M_2(\mathbb{C})$ and $M_2(\mathbb{C})^2$.
2. The trivial module gives a factor $\mathbb{C}$ of $\mathbb{C}[G]$, and $M_2(\mathbb{C})^2$ has none. An abelian $G$ gives a commutative $\mathbb{C}[G]$, so it is $\mathbb{C}^8$, which occurs for $C_8$, $C_4 \times C_2$ and $C_2^3$.
:::

::: solution exr:artw-end-infinite
The rank of $gf$ and of $fg$ is at most the rank of $f$, and the rank of a sum is at most the sum of the ranks, so $I$ is a two-sided ideal. It contains the projection onto $\langle v_1 \rangle$, and it does not contain the identity. Let $J_m = \{f : f(W_m) = 0\}$, a left ideal since $(gf)(W_m) = 0$. The map that kills $W_m$ and is the identity on the other $v_j$ lies in $J_m$ and not in $J_{m+1}$. So $J_0 \supsetneq J_1 \supsetneq \dots$ does not stop.
:::

::: solution exr:artw-wedderburn1908
1. Let $I^a = 0$ and $J^b = 0$. A product of $a + b - 1$ elements of $I \cup J$ has at least $a$ factors in $I$ or at least $b$ in $J$. As $I$ and $J$ are two-sided, it lies in $I^a$ or $J^b$, so $(I + J)^{a + b - 1} = 0$. A nilpotent ideal $N$ of largest dimension then contains every nilpotent ideal.
2. If $(I/N)^m = 0$, then $I^m \subseteq N$ and $I^{mt} = 0$ for $N^t = 0$, so $I \subseteq N$. By the remark after @thm:artw-no-nilpotent, $A/N$ then has no nilpotent left ideal other than $0$. As $A/N$ has finite dimension, it is Artinian, and @thm:artw-no-nilpotent applies.
3. $N = k E_{12}$ is a two-sided ideal with $N^2 = 0$. Each element of a nilpotent ideal is nilpotent, and a nilpotent upper triangular matrix has diagonal $0$, so it lies in $k E_{12}$. Hence $N$ is the largest nilpotent ideal, and $A/N \cong k \times k$, the diagonal.
:::

::: solution exr:artw-artin1927
1. The chain stops, so $Ra^m = Ra^{m+1}$ and $a^m = ra^{m+1}$ for some $r$. Then $(1 - ra)a^m = 0$, and $a^m \neq 0$, so $ra = 1$. Also $r \neq 0$ has a left inverse $s$, so $s = s(ra) = a$, and $a$ is a unit.
2. A nilpotent left ideal consists of nilpotent elements, so it is $0$. By @thm:artw-no-nilpotent and @thm:artw-artin-wedderburn, $R \cong \prod M_{n_i}(D_i)$. Each $n_i = 1$, since $E_{12}$ is a nonzero nilpotent in $M_n(D)$ for $n \geq 2$.
3. $\mathbb{Z}$ is not Artinian, since $(2) \supsetneq (4) \supsetneq \dots$.
:::

::: solution exr:artw-compute
1. For example $n = 8$ gives $1, 1, 2, 4$ and $(2, 3)$, $n = 12$ gives $1, 1, 2, 2, 2, 4$ and $(2, 5)$, and $n = 24$ gives $1, 1, 2, 2, 2, 4, 4, 8$ and $(2, 11)$. Here $a$ is $1$ or $2$, the number of real roots of $x^n - 1$.
2. Over $\mathbb{Q}$ there are $d(n)$ factors, the number of divisors, and over $\mathbb{R}$ there are $a + (n - a)/2$. They agree only for $n = 1, 2, 3, 4, 6$, the $n$ with $\varphi(d) \leq 2$ for each $d \mid n$.
3. The numbers $a_d$ for $d = 1, 2, 4, 8, 16$ are $(1, 1, 1, 1, 1)$ for $C_{16}$, $(1, 3, 2, 2, 0)$ for $C_8 \times C_2$, $(1, 3, 6, 0, 0)$ for $C_4 \times C_4$, $(1, 7, 4, 0, 0)$ for $C_4 \times C_2^2$ and $(1, 15, 0, 0, 0)$ for $C_2^4$. They are all different, so the uniqueness in @thm:artw-artin-wedderburn separates the rings.
:::

::: solution exr:artw-lean
The instance `IsSimpleRing.matrix` gives the result over each simple ring, and a field is simple.

```lean
example : IsSimpleRing (Matrix (Fin 2) (Fin 2) ℚ) := inferInstance
```
:::
