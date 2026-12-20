---
title: Solutions
---

## Check yourself

::: answer chk:jrad-radical
1. The maximal ideals are $(2)$ and $(3)$, so $J(\mathbb{Z}/12) = (2) \cap (3) = (6) = \{0, 6\}$.
2. Put $x = -12$. Then $x^2 = 144 = 0$ in $\mathbb{Z}/72$, so $(1 - x)^{-1} = 1 + x = -11 = 61$. Check: $13 \cdot 61 = 793 = 11 \cdot 72 + 1$.
3. Take $r = 1$. Then $1 - r \cdot 3 = -2$ is not a unit of $\mathbb{Z}$.
:::

::: answer chk:jrad-examples
1. The maximal ideals are $(3)$ and $(5)$, so $J = (15)$. Then $15^2 = 225 = 5 \cdot 45$, so $J^2 = 0$ and $m = 2$.
2. $J$ is the strictly upper triangular matrices, of dimension $3$, and $J^2 = kE_{13}$, of dimension $1$.
3. Here $10 = 5 \cdot 2$, so $q = 5$, $m = 2$ and $J = (g^2 - 1)$. By @prop:jrad-group-algebra there are five layers $J^i/J^{i+1}$, each of dimension $2$, and $\dim J = 8$.
:::

::: answer chk:jrad-nakayama
1. Yes. $J(\mathbb{Z}/9) = (3)$, and modulo $3$ the images are $(0, 1)$ and $(1, 0)$, a basis of $\mathbb{F}_3^2$. By @cor:jrad-lift-generators they generate.
2. No. The ring is local with $\mathfrak{m} = 3\mathbb{Z}_{(3)}$, and $R/\mathfrak{m}R = \mathbb{F}_3$ has dimension $1$. So minimal generating sets have one element, for example $\{2\}$, since $2$ is a unit.
3. $x^3 = x \cdot x^2$, so the ideal is $(x^2)$, and $\{x^2\}$ is a minimal generating set.
:::

::: answer chk:jrad-artinian
1. $J = (6)$, $J^2 = (36)$ and $6^3 = 216 = 3 \cdot 72$, so $k = 3$. The simple modules are $\mathbb{Z}/2$ and $\mathbb{Z}/3$, one for each maximal ideal.
2. $J = (x)$ and $x^m \neq 0$ for each $m$. The ring is not Artinian, since $(x) \supsetneq (x^2) \supsetneq \cdots$ does not stop.
3. $L_1$ is the identity, with trace $3 = 0$. $L_g$ and $L_{g^2}$ permute the basis $1, g, g^2$ with no fixed point, so their traces are $0$. Thus each $\operatorname{tr}(L_{ax})$ is $0$, while $J$ has dimension $2$. Part 2 fails, as $\operatorname{char} k = 3$.
:::

::: answer chk:jrad-hopkins
1. $R/J = \mathbb{Z}/6$ has length $2$, $J/J^2 = (6)/(36)$ has $6$ elements and length $2$, and $J^2 = \{0, 36\}$ has length $1$. So $\ell = 5$, the number of prime factors of $72 = 2^3 \cdot 3^2$.
2. The layers have dimensions $2, 2, 2$, and the simple modules have dimension $1$, since $R/J \cong \mathbb{F}_3[C_2] \cong \mathbb{F}_3 \times \mathbb{F}_3$. So the length is $6$.
3. No. It is not Noetherian (@prop:flen-prufer), and a module of finite length is Noetherian.
:::

::: answer chk:jrad-idempotents
1. Here $n = 3^2 - 3 = 6$ and $n^2 = 0$ in $\mathbb{Z}/36$, so one step is enough: $3 \cdot 9 - 2 \cdot 27 = -27 = 9$. Check: $81 = 9$ and $9 \equiv 3 \pmod 6$.
2. $a^2 = E_{11} + E_{12}$, so $a$ is an idempotent. $T_2(k)a = k(E_{11} + E_{12})$, which is not $kE_{11} = T_2(k)E_{11}$. They are isomorphic: $y \mapsto ya$ and $z \mapsto zE_{11}$ are inverse maps, since $aE_{11} = E_{11}$ and $E_{11}a = a$.
3. They are $9\mathbb{Z}/72 \cong \mathbb{Z}/8$, with top $\mathbb{Z}/2$, and $64\mathbb{Z}/72 = 8\mathbb{Z}/72 \cong \mathbb{Z}/9$, with top $\mathbb{Z}/3$.
:::

## Exercises

::: solution exr:jrad-z360
1. $360 = 2^3 \cdot 3^2 \cdot 5$, so the maximal ideals are $(2)$, $(3)$, $(5)$ and $J = (30)$, with $360/30 = 12$ elements. $J^2 = (900) = (180) \neq 0$, as $\gcd(900, 360) = 180$. $30^3 = 27000 = 75 \cdot 360$, so $J^3 = 0$ and $m = 3$.
2. $R/J \cong \mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$, by @thm:rcrt-crt.
:::

::: solution exr:jrad-kx3
1. The only maximal ideal is $(x)$, so $J = (x)$, $J^2 = (x^2)$ and $J^3 = 0$.
2. $x^3 - x = x(x - 1)(x + 1)$. If $\operatorname{char} k \neq 2$, the three roots differ, so $R \cong k^3$ by @thm:rcrt-crt and $J = 0$. If $\operatorname{char} k = 2$, then $x^3 - x = x(x + 1)^2$, the maximal ideals are $(x)$ and $(x + 1)$, and $J = (x^2 + x)$. Then $J^2 = (x^2(x + 1)^2) = 0$, and $R/J \cong k \times k$.
:::

::: solution exr:jrad-one-minus
1. $x^2 = 3E_{13}$ and $x^3 = 0$, so
$$ (1 - x)^{-1} = 1 + x + x^2 = \begin{bmatrix} 1 & 1 & 5 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix} . $$
The first row of $(1 - x)(1 + x + x^2)$ is $(1, 1 - 1, 5 - 3 - 2) = (1, 0, 0)$, the second is $(0, 1, 3 - 3) = (0, 1, 0)$, and the third is $(0, 0, 1)$.
2. $u + x = u(1 + u^{-1}x)$. Since $u^{-1}$ and $x$ commute, $(u^{-1}x)^m = u^{-m}x^m = 0$ for large $m$. By @prop:jrad-unit-criterion, $1 + u^{-1}x$ is a unit, and so is $u + x$.
3. $u + x = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ has determinant $0$. Here $ux = -E_{22}$ and $xu = -E_{11}$, so $u$ and $x$ do not commute.
:::

::: solution exr:jrad-which
For $\mathbb{Q}[x]$: if $f \in J$, then $1 + xf$ is a unit by condition 4 of @thm:jrad-characterizations with $r = -x$. The units are the nonzero constants, so $xf$ is constant and $f = 0$. The same argument works in $\mathbb{Z}[x]$, whose units are $\pm 1$. So both radicals are $0$. In $k[[x]] \times k$ the maximal ideals are $(x) \times k$ and $k[[x]] \times 0$, so $J = (x) \times 0$. $M_2(\mathbb{F}_2)$ is simple by @thm:artw-matrix-simple, and $J \neq R$, so $J = 0$.
:::

::: solution exr:jrad-product
1. A simple module over $R \times S$ is killed by $0 \times S$ or by $R \times 0$, since $(1, 0)$ and $(0, 1)$ are central idempotents with sum $1$. So the simple modules are the simple $R$-modules and the simple $S$-modules, and by condition 2 of @thm:jrad-characterizations, $J(R \times S) = J(R) \times J(S)$.
2. $J(\mathbb{Z}/8) = (2)$ and $J(\mathbb{Z}/9) = (3)$. The pairs in $(2) \times (3)$ match the classes modulo $72$ divisible by $2$ and by $3$, so $J(\mathbb{Z}/72) = (6)$.
:::

::: solution exr:jrad-matrix
1. Let $A \in M_n(J(R))$. The corner entry $1 - a_{11}$ of $1 - A$ is a unit, so row and column operations turn $1 - A$ into a block matrix with corner $1 - a_{11}$ and lower block $1 - A'$. The entries of $A'$ are $a_{ij} + a_{i1}(1 - a_{11})^{-1}a_{1j}$, in $J(R)$. By induction $1 - A$ is a unit. For each $Y$, $YA \in M_n(J(R))$, so $1 - YA$ is a unit and $A \in J(M_n(R))$. Conversely, let $X \in J(M_n(R))$, and let $x = x_{ij}$ be one of its entries. Then $xE_{11} = E_{1i}XE_{j1}$ lies in the ideal $J(M_n(R))$. For $r \in R$, $1 - (rE_{11})(xE_{11}) = \operatorname{diag}(1 - rx, 1, \dots, 1)$ is a unit. Its inverse has corner entry $v$ with $v(1 - rx) = (1 - rx)v = 1$. So $x \in J(R)$.
2. $J(M_2(\mathbb{Z}/4)) = M_2(2\mathbb{Z}/4)$ and $J(M_2(k[[x]])) = M_2(xk[[x]])$.
:::

::: solution exr:jrad-odd-denominators
1. $a/b$ is a unit exactly when $\gcd(a, 6) = 1$. So the non-units are $2R \cup 3R$. Let $I$ be an ideal with $a \in I \setminus 2R$ and $a' \in I \setminus 3R$. If $I$ is proper, then $a \in 3R$ and $a' \in 2R$. Over a common odd denominator, $a + a'$ then has a numerator prime to $6$, so $a + a' \in I$ is a unit. Hence a proper ideal lies in $2R$ or in $3R$. These are maximal, as $R/2R \cong \mathbb{Z}/2$ and $R/3R \cong \mathbb{Z}/3$. Hence $J(R) = 2R \cap 3R = 6R$. The map $\mathbb{Z} \to R/6R$ is onto, as $b$ is invertible modulo $6$, with kernel $6\mathbb{Z}$, so $R/J(R) \cong \mathbb{Z}/6$.
2. $2$ and $3$ are not units, while $2 + 3 = 5$ is. So the non-units do not form an ideal. $J(\mathbb{Z}) = 0$, while $J(R) \cap \mathbb{Z} = 6\mathbb{Z}$, so the radical of a subring need not be $J(R) \cap \mathbb{Z}$.
:::

::: solution exr:jrad-kxy
1. $\mathfrak{m}/\mathfrak{m}^2$ has the basis $x$, $y$ over $k$, so by @prop:jrad-minimal-generators every minimal generating set has $2$ elements. A principal ideal would have one generator.
2. $x + y^2 \equiv x$ and $y + x^3 \equiv y$ modulo $\mathfrak{m}^2$, so their images form a basis. By @cor:jrad-lift-generators they generate $\mathfrak{m}$.
3. It is not minimal, since $x$ and $y$ already generate. Each two of $x$, $y$, $x + y$ have independent images in $\mathfrak{m}/\mathfrak{m}^2$, so all three subsets with two elements generate $\mathfrak{m}$.
:::

::: solution exr:jrad-nakayama-fails
1. For $b/s \in \mathbb{Z}_{(p)}$ with $p \nmid s$, the class of $s$ is invertible modulo $p^k$, so $b/s$ acts on $\mathbb{Z}/p^k \subset \mathbb{Z}(p^\infty)$. Here $J(R) = pR$, and $pM = M$, as each element $a/p^k$ is $p \cdot a/p^{k+1}$. The module is not finitely generated, so the theorem does not apply.
2. Let $\mathfrak{m}$ be a maximal left ideal, and $M = R/\mathfrak{m}$, simple and generated by one element. $IM$ is a submodule, so it is $0$ or $M$. It is not $M$, since $M \neq 0$. So $I \subseteq \operatorname{Ann}(M) \subseteq \mathfrak{m}$. As $\mathfrak{m}$ is arbitrary, $I \subseteq J(R)$.
:::

::: solution exr:jrad-lift-z
1. For $5$: $n = 20$ and $n^2 = 0$ in $\mathbb{Z}/100$, so one step gives $3 \cdot 25 - 2 \cdot 125 = -175 = 25$. For $6$: $3 \cdot 36 - 2 \cdot 216 = -324 = 76$. Then $25 \cdot 76 = 1900 = 0$ and $25 + 76 = 1$. As $25 \equiv 1 \pmod 4$ and $25 \equiv 0 \pmod{25}$, the lift $25$ is the identity of $\mathbb{Z}/4$, and $76$ is the identity of $\mathbb{Z}/25$.
2. $n = 20$, $n^2 = 400 \neq 0$ and $n^4 = 0$ in $\mathbb{Z}/1000$, so at most two steps. They are $5 \mapsto -175 = 825$ and $825 \mapsto 3 \cdot 625 - 2 \cdot 625 = 625$, as $825^2 = 825^3 = 625$. The first step is not enough: $825^2 - 825 = 800$.
:::

::: solution exr:jrad-klein
1. $R' \cong \mathbb{F}_2[a, b]/(a^2, b^2)$, as $a^2 = 1 + g^2 = 0$ and $b^2 = 0$. Let $\mathfrak{m}$ be the span of $a$, $b$, $ab$. Then $\mathfrak{m}^2 = \mathbb{F}_2 ab$ and $\mathfrak{m}^3 = 0$, so $\mathfrak{m} \subseteq J(R')$ by @prop:jrad-nil-in-radical. Also $R'/\mathfrak{m} \cong \mathbb{F}_2$ is a field, so $\mathfrak{m}$ is maximal, $J(R') = \mathfrak{m}$, and $R'$ is local.
2. $R \cong \mathbb{F}_2[s]/(s^4)$ with $s = g + 1$, and its ideals are the $(s^i)$ for $0 \leq i \leq 4$. That is $5$ ideals. In $R'$, a nonzero $x = \alpha a + \beta b + \gamma ab$ has $ax = \beta ab$ and $bx = \alpha ab$, so each nonzero ideal contains $ab$. The ideals are $0$, $\mathbb{F}_2 ab$, the three ideals $\mathbb{F}_2 v + \mathbb{F}_2 ab$ for the lines $\mathbb{F}_2 v$ of $\mathfrak{m}/\mathfrak{m}^2 \cong \mathbb{F}_2^2$, then $\mathfrak{m}$ and $R'$. That is $7$ ideals, so $R \not\cong R'$.
:::

::: solution exr:jrad-commutative-artinian
1. $J = J(R)$ is nilpotent (@thm:jrad-artinian-nilpotent), and $R/J \cong k_1 \times \dots \times k_r$ with fields $k_i$ (@thm:jrad-semisimple-quotient, @thm:artw-commutative). By @prop:jrad-lift-orthogonal the identities of the $k_i$ lift to complete orthogonal idempotents $e_i$, and $R \cong Re_1 \times \dots \times Re_r$. A maximal ideal of $Re_i$ is prime, so it contains the nilpotent ideal $Je_i$. As $Re_i/Je_i \cong k_i$ is a field, $Je_i$ is the only maximal ideal, and $Re_i$ is local.
2. The maximal ideals are $(x)$ and $(x - 1)$, so $J = (x^2 - x)$ and $x$ is an idempotent modulo $J$. Here $n = x^2 - x$ has $n^2 = x^2(x - 1)^2 = 0$, so one step is enough. As $x^3 = x^2$ in $R$, the step gives $e = 3x^2 - 2x^3 = x^2$. Then $e \equiv 0 \pmod{x^2}$ and $e \equiv 1 \pmod{x - 1}$, so $R \cong R(1 - e) \times Re \cong k[x]/(x^2) \times k$.
:::

::: solution exr:jrad-lift-conjugate
1. Let $d = e - f$. Then $d^2 = e - 2ef + f$ and $d^3 = d^2 d = e - f = d$. So $d(1 - d^2) = 0$. As $d \in N$ is nilpotent, $1 - d^2$ is a unit, and $d = 0$.
2. $u = 1 - bE_{12}$ has the inverse $1 + bE_{12}$, and $uE_{11}u^{-1} = E_{11}(1 + bE_{12}) = E_{11} + bE_{12}$, since $E_{12}E_{11} = 0$.
3. $eu = ef = uf$, since $e(1 - e) = 0$ and $(1 - f)f = 0$. Modulo $J(R)$, $u \equiv e^2 + (1 - e)^2 = 1$, so $u$ is a unit by @prop:jrad-unit-criterion. Then $y \mapsto yu$ maps $Re$ to $Rf$, as $yeu = yuf$, with the inverse $z \mapsto zu^{-1}$, as $fu^{-1} = u^{-1}e$.
:::

::: solution exr:jrad-triangular-ring
1. Let $I$ be the set in question, and $\pi : T_2(R) \to R \times R$ the map to the diagonal, a ring map. Then $I = \pi^{-1}(J(R) \times J(R))$ is an ideal. For $X \in I$, $1 - X$ is upper triangular with unit diagonal entries $u$, $v$, so it is a unit, with inverse $\begin{bmatrix} u^{-1} & -u^{-1}wv^{-1} \\ 0 & v^{-1} \end{bmatrix}$, where $w$ is the corner entry of $1 - X$. So $I \subseteq J(T_2(R))$. Conversely $\pi$ is onto, so it maps $J(T_2(R))$ into $J(R \times R) = J(R) \times J(R)$, by condition 3 of @thm:jrad-characterizations and @exr:jrad-product.
2. $J(T_2(\mathbb{Z})) = \mathbb{Z}E_{12}$, as $J(\mathbb{Z}) = 0$. $J(T_2(\mathbb{Z}/4))$ is the set of matrices with diagonal in $2\mathbb{Z}/4$. The product of $\begin{bmatrix} 2a & b \\ 0 & 2c \end{bmatrix}$ and $\begin{bmatrix} 2a' & b' \\ 0 & 2c' \end{bmatrix}$ is $2(ab' + bc')E_{12}$, so $J^2 = (2\mathbb{Z}/4)E_{12} \neq 0$. Then $J^3 = J^2 J = 0$, so $m = 3$.
:::

::: solution exr:jrad-jacobson1945
1. Both $(x \circ y) \circ z$ and $x \circ (y \circ z)$ equal $x + y + z - xy - xz - yz + xyz$, and $x \circ 0 = 0 \circ x = x$. Also $(1 - x)(1 - y) = 1 - x - y + xy = 1 - x \circ y$.
2. $y \circ x = 0$ exactly when $(1 - y)(1 - x) = 1$. So $x$ is left quasi-regular exactly when $1 - x$ has a left inverse, which is then $1 - y$. By condition 3 of @thm:jrad-characterizations, $J(R)$ is a left ideal of left quasi-regular elements. If $L$ is such a left ideal and $x \in L$, then each $rx \in L$, so $1 - rx$ has a left inverse, and $x \in J(R)$.
3. $y \circ x = 0$ means $y(x - 1) = x$. As $\gcd(x, x - 1) = 1$, this needs $x - 1 = \pm 1$, so $x \in \{0, 2\}$, with $y = x$. A nonzero ideal of $2\mathbb{Z}$ is a group $2m\mathbb{Z}$, which is infinite, so the largest ideal inside $\{0, 2\}$ is $0$.
:::

::: solution exr:jrad-hopkins1939
1. Every product is $0$, so each subgroup is a left ideal. By @prop:flen-prufer the left ideals satisfy the descending chain condition and not the ascending one. If $e$ were a $1$, then $a = ea = 0$ for each $a$.
2. $R'$ is associative, as both products of three elements have the form $(mnl, \ \dots)$ with second entry $mnc + mlb + nla$. The identity is $(1, 0)$. $N = 0 \times \mathbb{Z}(p^\infty)$ has $(m, a)(0, b) = (0, mb)$ and $N^2 = 0$. Each subgroup of $\mathbb{Z}(p^\infty)$ is closed under multiples, so $0 \times H_0 \subset 0 \times H_1 \subset \cdots$ is a chain of left ideals that does not stop. The left ideals $2^j\mathbb{Z} \times \mathbb{Z}(p^\infty)$ form a chain that goes down without end.
3. By @thm:jrad-hopkins-levitzki, $R$ is left Noetherian. If each subgroup of $I$ were a left ideal, the groups $H_k$ in $I$ would give an ascending chain of left ideals that does not stop.
:::

::: solution exr:jrad-compute
1. Over $\mathbb{F}_2$, for $n = 1, \dots, 12$: $[1]$, $[1, 1]$, $[3]$, $[1, 1, 1, 1]$, $[5]$, $[3, 3]$, $[7]$, eight $1$s, $[9]$, $[5, 5]$, $[11]$, $[3, 3, 3, 3]$. Over $\mathbb{F}_3$, for $n = 1, \dots, 7$: $[1]$, $[2]$, $[1, 1, 1]$, $[4]$, $[5]$, $[2, 2, 2]$, $[7]$. Over $\mathbb{F}_5$, for $n = 1, \dots, 5$: $[1]$, $[2]$, $[3]$, $[4]$, five $1$s. Each list has $q$ entries equal to $m$, as @prop:jrad-group-algebra says.
2. Two layers means $q = 2$, so $n \equiv 2 \pmod 4$: $n = 2, 6, 10$.
3. $[1, 2, 1]$ for $\mathbb{F}_2[C_2 \times C_2]$, $[4]$ for $\mathbb{F}_3[C_2 \times C_2]$, $[5, 1]$ for $\mathbb{F}_2[S_3]$ and $[2, 2, 2]$ for $\mathbb{F}_3[S_3]$. The list $[4]$ means $J = 0$, as $3$ does not divide $4$.
:::

::: solution exr:jrad-lean
Mathlib has the result as `IsNilpotent.isUnit_one_sub`, for any ring.

```lean
example {R : Type*} [Ring R] {x : R} (hx : IsNilpotent x) : IsUnit (1 - x) :=
  hx.isUnit_one_sub
```
:::
