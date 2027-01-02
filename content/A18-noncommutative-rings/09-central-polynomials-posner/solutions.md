---
title: Solutions
---

## Check yourself

::: answer chk:cpol-opening
1. $[x, y] = E_{11}(E_{12} + E_{21}) - (E_{12} + E_{21}) E_{11} = E_{12} - E_{21}$. Then $[x, y]^2 = -E_{12} E_{21} - E_{21} E_{12} = -I$. This agrees with @eq:cpol-square, since $\det(E_{12} - E_{21}) = 1$.
2. $[E_{12}, E_{21}] = E_{11} - E_{22}$, and its square is $E_{11} + E_{22}$. Its entry $(1, 1)$ is $1$ and its entry $(3, 3)$ is $0$, so it is not a scalar matrix.
3. Take $x = E_{12}$ and $y = E_{21}$. Then $[x, y] = E_{11} - E_{22}$, and $-1 = 1$ in $\mathbb{F}_2$, so $[x, y] = I$. This does not contradict the trace: $\operatorname{Tr}(I) = 2 = 0$ in $\mathbb{F}_2$.
:::

::: answer chk:cpol-central
1. The constant term of $2 x_1$ is $0$, and all values $2a$ lie in the center $k$. A value is not $0$ for some $a$ exactly when $2 \neq 0$ in $k$. So $2 x_1$ is a central polynomial of $k$ exactly when the characteristic of $k$ is not $2$.
2. The entry is $\sum_j \bigl( \xi^{(1)}_{1j} \xi^{(2)}_{j1} - \xi^{(2)}_{1j} \xi^{(1)}_{j1} \bigr)$. The terms with $j = 1$ cancel, so it is $\xi^{(1)}_{12} \xi^{(2)}_{21} - \xi^{(2)}_{12} \xi^{(1)}_{21}$.
3. Take $P = z^2 + z = z(z + 1)$. Then $P(0) = 0$ and $P(1) = 1 + 1 = 0$. The lemma needs an infinite field, and $\mathbb{F}_2$ is finite.
:::

::: answer chk:cpol-formanek
1. For $n = 3$, $p = (t_1 - t_2)(t_4 - t_2)(t_1 - t_3)(t_4 - t_3)(t_2 - t_3)^2$. It has $4 + 2 = 6 = n(n - 1)$ factors of degree $1$.
2. $[x, E_{12}] = (\lambda_1 - \lambda_2) E_{12}$ and $[x, E_{21}] = (\lambda_2 - \lambda_1) E_{21}$. So $[x, y_1][x, y_2] = -(\lambda_1 - \lambda_2)^2 E_{11}$ and $[x, y_2][x, y_1] = -(\lambda_1 - \lambda_2)^2 E_{22}$. Hence $G_2(x; y_1, y_2) = (\lambda_1 - \lambda_2)^2 I = \Delta I$.
3. No. Here $a_1 = 1$, $a_2 = 2$ and $a_3 = 1$, so $(a_1, a_2, a_3)$ is not a permutation. The conditions $b_1 = a_2$ and $b_2 = a_3$ hold, but the factor $t_1 - t_3$ of $p$ becomes $\lambda_1 - \lambda_1 = 0$. So the value of $g_p$ is $0$.
:::

::: answer chk:cpol-amitsur
1. The field $k$ has no nil ideal other than $0$. So $J(k[t]) = 0$ by part 2 of @thm:cpol-amitsur.
2. Here $d = 2$, and the lemma needs at least $d + 2 = 4$ elements. The field $\mathbb{F}_2$ has $2$. Its only nonzero element is $1$, and $\theta_1$ is the identity, so it cannot separate the three parts.
3. $(1 - at)(1 + at + a^2 t^2) = 1 + at + a^2 t^2 - at - a^2 t^2 - a^3 t^3 = 1 - a^3 t^3 = 1$.
:::

::: answer chk:cpol-rowen
1. $[E_{11}, E_{12}] = E_{12}$ and $[E_{11}, E_{21}] = -E_{21}$. So $G_2(E_{11}; E_{12}, E_{21}) = -(-E_{12} E_{21} - E_{21} E_{12}) = I$, a nonzero element of $I \cap Z(R) = kI$.
2. The center of $S$ is found by testing $vs - sv$ against every primitive ideal, since only the intersection of all of them is $0$. For $P$ with $I[t] \subseteq P$ we know nothing about $n_P$. But $v \in I[t] \subseteq P$, so $vs - sv \in P$ anyway.
3. The ring $k\langle x \rangle$ is the polynomial ring $k[x]$. It is commutative, so its center is all of $k\langle x \rangle$. The argument needs a second variable $y$ to show that $w$ cannot end in $x$.
:::

::: answer chk:cpol-posner
1. $Z = k[s]$, and $Q = F = k(s)$. So $\dim_F Q = 1$, and the PI-degree is $1$.
2. $E_{11} = s^{-1} (s E_{11})$, and $s E_{11} \in B$.
3. The least degree is $2n = 6$, by part 4 of @thm:cpol-posner. So $R$ does not satisfy $s_4$, which has degree $4 < 6$.
:::

::: answer chk:cpol-generic-matrices
1. The equation holds by @eq:plyi-two-by-two, applied over $k[\xi]$. But $\operatorname{Tr}(X_1)$ and $\det(X_1)$ lie in $k[\xi]$ and not in $k$, so the left side is not $f(X_1)$ for an $f \in k\langle x_1 \rangle$. In fact $f(X_1) \neq 0$ for every nonzero $f$: the map $\Phi$ of @prop:cpol-generic with $a_1 = z E_{11}$ over $k[z]$ sends $f(X_1)$ to a matrix with the entry $f(z)$ at $(1, 1)$.
2. $P = E_{21} + E_{32} + E_{13}$. On the standard basis $P e_1 = e_2$, $P e_2 = e_3$ and $P e_3 = e_1$. So $P^3 e_j = e_j$ for each $j$, and $P^3 = I$.
3. $E_{11} E_{22} = 0$, and both factors are not $0$.
:::

::: answer chk:cpol-next
1. At $s = 0$ the matrices of $B$ become $a I + c E_{21}$ with $a, c \in k$. Send this matrix to $a + c \varepsilon$. The map keeps sums, and $E_{21}^2 = 0$ gives $(aI + cE_{21})(a'I + c'E_{21}) = aa' I + (ac' + ca') E_{21}$. So the map keeps products, and it is a bijection onto $k[\varepsilon]$.
2. Let $K$ be an ideal of $M_2(k)$ with a commutative quotient. Then $[E_{12}, E_{21}] = E_{11} - E_{22} \in K$, and $E_{12} = (E_{11} - E_{22}) E_{12} \in K$. So $K \neq 0$, and $K = M_2(k)$ since $M_2(k)$ is simple. The quotient is $0$.
3. The algebra $A \otimes_k A'$ has dimension $36 < 37$, so it satisfies $s_{37}$ by @prop:plyi-standard, part 2. It is central simple of dimension $6^2$ (A6, @thm:csa-tensor), and a simple ring is left primitive (@prop:prmt-basic, part 1). So @cor:plyi-kaplansky-standard gives the better identity $s_{12}$.
:::

## Exercises

::: solution exr:cpol-square-values
1. Take $x = E_{11}$ and $y = -\gamma E_{12} + E_{21}$. Then $[x, y] = -\gamma E_{12} - E_{21}$, and $[x, y]^2 = \gamma E_{12} E_{21} + \gamma E_{21} E_{12} = \gamma I$.
2. For $x, y \in T_2(C)$ the diagonal of $xy$ and of $yx$ is $(x_{11} y_{11}, x_{22} y_{22})$. So $[x, y] = \beta E_{12}$ for some $\beta \in C$, and $[x, y]^2 = \beta^2 E_{12}^2 = 0$. In $M_1(C) = C$ every commutator is $0$.
:::

::: solution exr:cpol-center-matrices
The matrix $E_{ij} z$ has row $j$ of $z$ as its row $i$, and $0$ elsewhere. The matrix $z E_{ij}$ has column $i$ of $z$ as its column $j$, and $0$ elsewhere. Let them agree. For $l \neq j$, the entry $(i, l)$ gives $z_{jl} = 0$. The entry $(i, j)$ gives $z_{jj} = z_{ii}$. So $z$ is diagonal with equal diagonal entries, and $z = \gamma I$. Conversely $\gamma I$ commutes with every matrix. A central $z$ commutes with every $E_{ij}$, so the center is $CI$.
:::

::: solution exr:cpol-three-values
The sum in @eq:cpol-diagonal-formula runs over the permutations $a$ with $(y_1)_{a_1 a_2} (y_2)_{a_2 a_3} (y_3)_{a_3 a_1} \neq 0$.

1. Only $a = (1, 2, 3)$ gives a nonzero product, equal to $1$. So the value is $\Delta I$, with $\Delta = (\lambda_1 - \lambda_2)^2 (\lambda_1 - \lambda_3)^2 (\lambda_2 - \lambda_3)^2$.
2. Only $a = (1, 3, 2)$ gives a nonzero product. The value is again $\Delta I$.
3. A nonzero product needs $a_1 = 1$, $a_2 = 2$ and $a_3 = 1$, which is not a permutation. So the value is $0$.
:::

::: solution exr:cpol-char-two
1. By @ex:cpol-formanek-small, $G_2(x; y, y) = -([x, y][x, y] + [x, y][x, y]) = -2 [x, y]^2$.
2. In characteristic $2$ the coefficient $-2$ is $0$ in $k$. So every value of $G_2(x; y, y)$ on $M_2(k)$ is $0$. By @ex:cpol-first-central with $C = k$, the polynomial $[x, y]^2$ is a central polynomial of $M_2(k)$. So setting $y_1 = y_2$ in $G_2$ loses the central values in characteristic $2$.
:::

::: solution exr:cpol-commutative-degree
Let $ab = 0$ in $R$. Then $aRb = Rab = 0$, so $a = 0$ or $b = 0$ since $R$ is prime. So $R$ is a domain, and $R$ satisfies $s_2$ by @prop:plyi-standard, part 3. The center is $Z = R$. So $F = Q$ is the field of fractions of $R$, and $\dim_F Q = 1 = 1^2$. The PI-degree is $1$.
:::

::: solution exr:cpol-b-generators
We have $uv = s E_{12} E_{21} = s E_{11}$ and $vu = s E_{22}$, so $(uv)^i = s^i E_{11}$ and $(vu)^i = s^i E_{22}$ for $i \geq 1$. For $i = 0$ the last two formulas say $u = s E_{12}$ and $v = E_{21}$. For $i \geq 1$, $(uv)^i u = s^i E_{11} \cdot s E_{12} = s^{i+1} E_{12}$ and $v (uv)^i = E_{21} \cdot s^i E_{11} = s^i E_{21}$.

By @ex:cpol-posner-b an element of $B$ is $d I + e \, s E_{11} + b_1 \, s E_{12} + c \, E_{21}$ with $d, e, b_1, c \in k[s]$. Also $s I = uv + vu$, so $s^j I = (uv)^j + (vu)^j$ for $j \geq 1$. So $dI$ lies in the algebra generated by $u$ and $v$. The products $s^j \cdot s E_{11} = s^{j+1} E_{11}$, $s^j \cdot s E_{12}$ and $s^j E_{21}$ are words in $u$ and $v$ by the formulas above. So $B$ is generated by $u$ and $v$.
:::

::: solution exr:cpol-domain-division
If $Q$ is a division ring, its subring $R$ is a domain. Let $R$ be a domain. Then $Q$ is a domain, since $(s^{-1} r)(s'^{-1} r') = (ss')^{-1} r r'$ with central $s^{-1}$, $s'^{-1}$. Let $q \neq 0$ in $Q$. Left multiplication by $q$ is an $F$-linear map of $Q$ that is one to one. Since $\dim_F Q$ is finite, it is onto, and $qq' = 1$ for some $q'$. In the same way $q' q'' = 1$ for some $q''$. Then $q = q q' q'' = q''$, so $q' q = 1$, and $Q$ is a division ring.
:::

::: solution exr:cpol-radical-examples
1. The ideal $I = k E_{12}$ has $I^2 = 0$. So $I[t] = k[t] E_{12}$ is an ideal of $S = R[t]$ with square $0$, and $I[t] \subseteq J(S)$ by A6, @prop:jrad-nil-in-radical. Hence $I \subseteq N$. The map $R \to k \times k$ that keeps the diagonal is an onto homomorphism with kernel $I$. The image of $N$ is a nil ideal of $k \times k$, which has no nilpotent element other than $0$. So $N \subseteq I$, and $N = I$. By @thm:cpol-amitsur, $J(S) = k[t] E_{12}$.
2. The ideal $I = \varepsilon M_2(k[\varepsilon]) = M_2(k \varepsilon)$ has $I^2 = 0$. As in part 1, $I \subseteq N$. The map $\varepsilon \mapsto 0$ gives an onto homomorphism $M_2(k[\varepsilon]) \to M_2(k)$ with kernel $I$. The image of $N$ is a nil ideal of the simple ring $M_2(k)$. It does not contain $1$, so it is $0$, and $N = I$. So $J(S) = M_2(\varepsilon k[t])$, the matrices with all entries in $\varepsilon k[t]$.
:::

::: solution exr:cpol-power-series
1. Write $a = a_0 (1 - w)$ with $w \in xR$. The series $v = \sum_{i \geq 0} w^i$ is defined, since $w^i$ has no terms of degree less than $i$. Then $(1 - w) v = v (1 - w) = 1$. So $a$ is a unit.
2. Let $y \in xR$ and $r \in R$. The constant term of $1 - ry$ is $1$, so $1 - ry$ is a unit by part 1. By condition 4 of A6, @thm:jrad-characterizations, $y \in J(R)$. Conversely an element outside $xR$ is a unit by part 1, and a unit does not lie in $J(R) \neq R$. So $J(R) = xR$.
3. $R$ is a domain, so its only nilpotent element is $0$. The nil ideal $N$ of @thm:cpol-amitsur is $0$, and $J(R[t]) = N[t] = 0$.
:::

::: solution exr:cpol-semiprime-field
1. Let $I \neq 0$ be an ideal of $R$. By @thm:cpol-rowen there is a nonzero $z \in I \cap Z$. It is a unit, since $Z$ is a field, so $1 = z^{-1} z \in I$ and $I = R$. Also $R \neq 0$, since $1 \neq 0$ in the field $Z$. So $R$ is simple.
2. $R$ is left primitive by @prop:prmt-basic, part 1. By @thm:plyi-kaplansky, $\dim_Z R = n^2$ with $2n \leq d$.
:::

::: solution exr:cpol-quaternion
1. By A6, @prop:csa-quaternion-simple, $(a, b)_k$ is a simple ring with center $k$. It is prime by @prop:prsr-first-examples, part 2. It is free over $k$ with the basis $1, i, j, ij$. So by @prop:cpol-free-over-center, $4 = n^2$ and the PI-degree is $2$. Let $\varphi : (a, b)_k \to Q$ be the map of @def:oreq-left-fractions. Each nonzero $s \in Z = k$ is a unit of $(a, b)_k$, so $\varphi(s)^{-1} \varphi(r) = \varphi(s^{-1} r)$. Hence $\varphi$ is onto. It is one to one by the proof of @thm:cpol-posner, so $Q \cong (a, b)_k$.
2. Since $1 + 1 \neq 0$, the element $q = -1$ has order $2$. By @ex:cpol-posner-quantum, $Q$ is a division algebra of dimension $4$ over $F$, and the proof of @prop:cpol-free-over-center shows that $1, x, y, xy$ are a basis of $Q$ over $F$. The elements $x^2$ and $y^2$ lie in the center $k[x^2, y^2] \subseteq F$, and they are not $0$. Also $yx = -xy$. By A6, @lem:csa-quaternion-maps, over the field $F$, there is a homomorphism $\psi : (x^2, y^2)_F \to Q$ with $\psi(i) = x$ and $\psi(j) = y$. It is one to one, since $(x^2, y^2)_F$ is simple and $\psi(1) = 1$. Both sides have dimension $4$ over $F$, so $\psi$ is an isomorphism.
:::

::: solution exr:cpol-minimal-left
The left ideal $L$ is a simple left $R$-module, since its submodules are left ideals inside $L$. Let $A = \{ r \in R : rL = 0 \}$. It is an ideal of $R$. The ideal $LR$ contains $L \neq 0$, and $A \cdot LR = 0$. Since $R$ is prime, $A = 0$. So $L$ is a faithful simple module, and $R$ is left primitive. By @thm:plyi-kaplansky, $R$ is simple, its center $F$ is a field, and $\dim_F R = n^2$.
:::

::: solution exr:cpol-b-not-matrix
1. Let $w, w' \in B$ with entries $a, b, c, d$ and $a', b', c', d'$. The entry $(1, 1)$ of $ww'$ is $aa' + bc'$, with the value $a(0) a'(0)$ at $s = 0$, since $b(0) = 0$. The entry $(2, 1)$ is $ca' + dc'$, with the value $c(0) a'(0) + a(0) c'(0)$, since $d(0) = a(0)$. This is the product $(a(0) + c(0) \varepsilon)(a'(0) + c'(0) \varepsilon)$. So $\rho$ keeps products. It also keeps sums and scalars, and $\rho(I) = 1$. It is onto: $\rho(\alpha I + \beta E_{21}) = \alpha + \beta \varepsilon$.
2. Let $\theta : M_2(C) \to T$ be a ring homomorphism to a commutative ring $T$, with kernel $K$. Then $[E_{12}, E_{21}] = E_{11} - E_{22} \in K$. So $E_{12} = (E_{11} - E_{22}) E_{12} \in K$ and $E_{21} = -(E_{11} - E_{22}) E_{21} \in K$. Hence $I = E_{12} E_{21} + E_{21} E_{12} \in K$, and $\theta(1) = 0$.
3. Let $\sigma : M_2(C) \to B$ be a ring isomorphism. Then $\rho \circ \sigma$ maps $M_2(C)$ onto the commutative ring $k[\varepsilon]$, and it sends $1$ to $1 \neq 0$. This contradicts part 2.
:::

::: solution exr:cpol-degree-four
1. Put $x = x_1 + x_2$, so that $[x, y] = [x_1, y] + [x_2, y]$. Then $[x, y_1][x, y_2]$ is the sum of the four products $[x_u, y_1][x_v, y_2]$ with $u, v \in \{1, 2\}$. The terms with $u = v$ cancel against $G_2(x_u; y_1, y_2)$, and the same holds for $[x, y_2][x, y_1]$. What remains is the formula. Each word contains each variable once.
2. $[E_{11}, E_{12}] = E_{12}$, $[E_{21}, E_{11}] = E_{21}$, $[E_{21}, E_{12}] = E_{22} - E_{11}$ and $[E_{11}, E_{11}] = 0$. So $H = -(E_{12} E_{21} + 0 + 0 + E_{21} E_{12}) = -I$. This holds over every ring, since the computation uses only the integers $0$, $1$ and $-1$. By part 1 of @thm:cpol-formanek, $H$ is a difference of scalar matrices on $M_2(C)$, so its values are central. Its constant term is $0$, and the value $-I$ is not $0$ when $C \neq 0$.
3. A multilinear polynomial of degree $1$ is $\alpha x_1$. Its value at $E_{12}$ is $\alpha E_{12}$, which is central only if $\alpha = 0$. Then $\alpha x_1$ is $0$, and condition 3 fails. Let $f = \alpha x_1 x_2 + \beta x_2 x_1$. Then $f(E_{11}, E_{11}) = (\alpha + \beta) E_{11}$, so a central $f$ has $\beta = -\alpha$. Then $f(E_{11}, E_{12}) = \alpha E_{12}$ gives $\alpha = 0$, and again $f = 0$.
:::

::: solution exr:cpol-compute
1. The counts are $6$ and $8$ of $16$ for $n = 2$ over $\mathbb{F}_2$ and $\mathbb{F}_3$. They are $162$, $99$ and $243$ of $729$ for $n = 3$ over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$. The test `TestCompanionCounts` checks them.
2. The test `TestDiagonal` runs over all $(n^2)^n$ lists of $n$ matrix units for $n \leq 4$. Exactly the $n!$ cycle tuples give $g_p \neq 0$, with the value $\Delta E_{a_1 a_1}$. For $n \leq 3$ it also checks $G_n = \Delta I$ on the cycle tuples and $G_n = 0$ on the other lists, which is @eq:cpol-diagonal-formula for matrix units.
3. The proof of part 3 of @thm:cpol-formanek shows that $G_n(c; y_1, \dots, y_n) \neq 0$ for some list of matrix units over $\mathbb{F}_p$. So each count is at least $1$. For $n = 3$ and $p = 2$, a diagonal $x$ gives the count $0$, since $\Delta = 0$.
:::

::: solution exr:cpol-lean
```lean
example {R : Type*} [CommRing R] (x y : Matrix (Fin 2) (Fin 2) R) :
    (x * y - y * x) ^ 2 = -(x * y - y * x).det • (1 : Matrix (Fin 2) (Fin 2) R) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two, Matrix.det_fin_two] <;> ring
```

The tactic `ext i j` reduces the equation of matrices to the four entries. The tactic `fin_cases` splits $i$ and $j$ into the values $0$ and $1$. Then `simp` writes each entry of both sides with `Matrix.mul_apply`, `Fin.sum_univ_two` and the formula `Matrix.det_fin_two` for the determinant. What remains is an equation in the commutative ring $R$, and `ring` proves it.
:::

::: solution exr:cpol-essential
1. Let $L$ be essential. By part 3 of @thm:cpol-posner, $R$ is left Goldie, and it is semiprime since it is prime. By @thm:gold-regular-element, $L$ contains a regular element $c$. By part 3 of @thm:cpol-posner, $c$ is a unit of $Q$, and $c^{-1} = s^{-1} r$ with $s \in Z \setminus \{0\}$ and $r \in R$. Then $rc = s$, and $rc \in L$. So $s \in L \cap Z$ and $s \neq 0$. Conversely let $z \in L \cap Z$ with $z \neq 0$, and let $L' \neq 0$ be a left ideal with $r \in L'$, $r \neq 0$. Then $zr \in L'$, and $zr = rz \in L$. Also $zr \neq 0$ by part 1 of @thm:cpol-posner. So $L \cap L' \neq 0$, and $L$ is essential.
2. The left ideal $R E_{11}$ is the set of matrices whose second column is $0$. Its intersection with $kI$ is $0$, so it is not essential by part 1. The left ideal $L' = R E_{22}$, the matrices whose first column is $0$, meets $R E_{11}$ in $0$.
:::

::: solution exr:cpol-prime-central
1. By @thm:cpol-posner, $Q$ is a simple $k$-algebra with $1$, with center the field $F$ and $\dim_F Q = n^2$. By part 1 of @prop:cpol-formanek-simple, $G_n$ is a central polynomial of $Q$. A value $v$ of $G_n$ on $R$ lies in $R$ and is central in $Q$, so it commutes with $R$, and $v \in Z$. We find a nonzero value on $R$. There are $q_0, \dots, q_n \in Q$ with $G_n(q_0; q_1, \dots, q_n) \neq 0$. Write $q_l = s_l^{-1} r_l$ and put $s = s_0 \cdots s_n$. Then $q_l = s^{-1} r_l'$ with $r_l' = (s / s_l) r_l \in R$, where $s / s_l$ is the product of the other $s_i$. The polynomial $G_n$ has degree $n(n - 1)$ in $x$ and degree $1$ in each $y_j$, and $s^{-1}$ is central. So
$$ G_n(q_0; q_1, \dots, q_n) = s^{-n^2} \, G_n(r_0'; r_1', \dots, r_n') . $$
Hence $G_n(r_0'; r_1', \dots, r_n') \neq 0$. The constant term of $G_n$ is $0$, so $G_n$ is a central polynomial of $R$.
2. By @thm:cpol-rowen there is a nonzero $z \in I \cap Z$. Take $r_l'$ as in part 1 and $a_l = z r_l' \in I$. As above, $G_n(a_0; a_1, \dots, a_n) = z^{n^2} G_n(r_0'; \dots, r_n')$. This is not $0$ by part 1 of @thm:cpol-posner, used $n^2$ times.
3. By part 2 of @prop:cpol-formanek-simple, $G_m$ is $0$ on $Q$ for $m > n$, so it is $0$ on $R \subseteq Q$. By part 1, $G_n$ is not an identity of $R$.
:::

::: solution exr:cpol-goldie-rank
1. By part 3 of @thm:cpol-posner, $R$ is a prime left Goldie ring, and $Q \cong \mathcal{C}^{-1} R = Q(R)$. The proof of @thm:cpol-posner shows that $Q$ is left primitive and satisfies an identity. By @thm:plyi-kaplansky, $Q \cong M_m(D)$ for a division ring $D$ with $\dim D = d^2$ over its center, and $n = md$. The left ideals $M_m(D) E_{jj}$, for $j = 1, \dots, m$, are isomorphic to the simple column module $D^m$ (A6, @thm:artw-matrix-simple), and $M_m(D)$ is their direct sum. So $Q$ has length $m$ as a left $Q$-module. By part 1 of @prop:gold-rank, $\operatorname{u.dim} R = m$, so $r = m$ and $n = rd$.
2. For $M_2(k[s])$ and for $B$, $Q = M_2(k(s))$ and $D = k(s)$, so $r = 2$ and $d = 1$. For the quantum plane with $q$ of order $l$, $Q$ is a division ring of dimension $l^2$ over its center, so $r = 1$ and $d = l$.
:::
