---
title: Solutions
---

## Check yourself

::: answer chk:prmt-opening
1. The formula for $m = 1$ with $g_0 = 1$ and $g_1 = 0$ gives $a = 1 - x \partial$. Test: $a(1) = 1$ and $a(x) = x - x = 0$.
2. Every operator is $\mathbb{Q}$-linear, so $a(2) = 2 a(1) = 2 \neq 0$.
3. @eq:prmt-triangular gives $p_0 = 0$, $p_1 = 0$ and $p_2 = \frac12$. So $a = \frac12 \partial^2$, and $a(x^2) = 1$.
:::

::: answer chk:prmt-primitive
1. No. The ring $\mathbb{Z}/4$ is commutative and not a field, since $2 \cdot 2 = 0$, so @prop:prmt-basic, part 3, rules it out. A primitive ideal $P$ of a commutative ring has the field $R/P$ as quotient, by the same part, so $P$ is maximal; and a maximal ideal is primitive by part 4. So the primitive ideals of $\mathbb{Z}/12$ are $2\mathbb{Z}/12$ and $3\mathbb{Z}/12$.
2. The maps of $\mathbb{Q}^2$ that commute with every matrix are the products by scalars, so $D = \mathbb{Q}$. A map $\varphi$ that commutes with $E_{11}$ and $E_{22}$ is diagonal, and a diagonal map that commutes with $E_{12}$ has equal diagonal entries.
3. If $rV = 0$, then $rv = 0$. For $v = e_1$ the set $\operatorname{Ann}(e_1)$ is the set of matrices with first column $0$. It contains $E_{12} \neq 0$, while $\operatorname{Ann}(\mathbb{Q}^2) = 0$.
:::

::: answer chk:prmt-density
1. $r = \frac12 \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$. Then $r v_1 = 0$ and $r v_2 = \frac12 (2, 0)^{\mathsf{T}} = e_1$.
2. The case $n = 1$: a nonzero $v$ is independent over $D$, so for each $w \in V$ some $r$ has $rv = w$.
3. The $\mathbb{H}$-linear maps of $\mathbb{H}$ are the right multiplications $v \mapsto vq$, so $D = \mathbb{H}$, acting by right multiplication. The vectors $1$ and $i$ are dependent over $D$, since $i = 1 \cdot i$, so the theorem does not apply. In fact $r \cdot 1 = 1$ forces $r = 1$, and then $r \cdot i = i \neq j$. So no such $r$ exists.
:::

::: answer chk:prmt-structure
1. A finite ring is left Artinian, since it has finitely many left ideals. By @prop:prmt-artinian, $R \cong M_n(D)$ for a division ring $D$, and $D$ is finite. By Wedderburn's little theorem (A6, @thm:csa-little-wedderburn), $D$ is a finite field $\mathbb{F}_q$.
2. $R_W$ is the set of matrices whose entries at $(3, 1)$ and $(3, 2)$ are $0$, since the first two columns must lie in $W$. $\operatorname{Ann}(W)$ is the set of matrices whose first two columns are $0$. The quotient is $M_2(\mathbb{Q})$, the upper left corner.
3. The Weyl algebra $A_1(\mathbb{Q})$ (@ex:prmt-matrix, @prop:weya-not-artinian), or $\operatorname{End}_k(V)$ for a space of countable dimension (@ex:prmt-end-countable).
:::

::: answer chk:prmt-semiprimitive
1. As in @chk:prmt-primitive, the primitive ideals are $2\mathbb{Z}/12$ and $3\mathbb{Z}/12$. Their intersection is $J(\mathbb{Z}/12) = 6\mathbb{Z}/12$.
2. Yes. The ideals $(t - a)$ for $a \in \mathbb{Q}$ are maximal, so primitive. A polynomial in all of them has infinitely many roots, so it is $0$. So $J(\mathbb{Q}[t]) = 0$.
3. No. The field $\mathbb{Q}$ is semiprimitive. Its subring $\mathbb{Z}_{(p)}$ is a local ring, and its radical is the maximal ideal $p\mathbb{Z}_{(p)} \neq 0$.
:::

::: answer chk:prmt-commutativity
1. $E_{12} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Here $E_{12}^n = 0 \neq E_{12}$ for all $n \geq 2$.
2. Write $x = (u, v)$. Always $u^2 = u$. If $v \in \{0, 1\}$, then $v^2 = v$ and $n(x) = 2$. If $v \notin \mathbb{F}_2$, then $v^2 \neq v$ and $v^3 = 1 \neq v$, while $v^4 = v$, so $n(x) = 4$. So four elements have $n(x) = 2$ and four have $n(x) = 4$.
3. The element $a$ is a root of $t^{n(a)} - t$, so $F$ is spanned by $1, a, \dots, a^{n(a) - 1}$ and has at most $p^{n(a)}$ elements. In $\mathbb{F}_p[t]$ the powers of $t$ are independent.
:::

::: answer chk:prmt-amitsur
1. A zero polynomial kills every element, so $p(a) = 0$ would say nothing about $a$. A term with $\lambda_i = 0$ gives no point $t = 1/\lambda_i$ at which to evaluate, so the proof works with an index $i$ for which $\lambda_i \neq 0$ and $c_i \neq 0$.
2. $R$ is local with maximal ideal $(t)$, so $J(R) = (t)$. Since $(1 - \lambda t)(1 + \lambda t) = 1 - \lambda^2 t^2 = 1$, we get $u_\lambda = 1 + \lambda t$. Then $u_0 - 2 u_1 + u_2 = 1 - 2 - 2t + 1 + 2t = 0$.
3. The field $\mathbb{R}$ is not algebraically closed. Here $\dim_{\mathbb{R}} R = 2 < \lvert \mathbb{R} \rvert$, but $\operatorname{End}_{\mathbb{C}}(\mathbb{C})$ is the set of products by complex numbers, which is $\mathbb{C} \neq \mathbb{R}$.
:::

::: answer chk:prmt-examples
1. $x^2 y e_2 = x^2 e_5 = e_3$. The word $x y^2$ sends $e_1$ to $e_2$, then to $e_5$, then to $e_4$.
2. $p_{yx} = q \circ s$, so $p_{yx}(i) = (i - 1)^2 + 1 = i^2 - 2i + 2$. Directly, $yx e_3 = y e_2 = e_5$, and $p_{yx}(3) = 5$.
3. For $g(S) = S - 1$ the lowest power is $S^0$ with coefficient $-1 \neq 0$, so $S - 1$ has infinite rank, by the argument of @ex:prmt-shift. Let $P$ be the set of $f + (S - 1) h(S)$ with $f \in F$ and $h(S) \in k[S, S^{-1}]$. It is the inverse image of the ideal $(t - 1)$ under $R \to R/F \cong k[t, t^{-1}]$, so it is an ideal. It contains $F$, and it is not $F$, since $S - 1 \in P$ and $S - 1 \notin F$.
:::

::: answer chk:prmt-next
1. Part 3, which rests on part 2. If $\dim V_D$ is infinite, then every $M_m(D)$ is a quotient of a subring of $R$, and an identity of $R$ holds in subrings and quotients. So every $M_m(D)$ would satisfy the identity.
2. First, a potent ring has $J(R) = 0$, so it is a subdirect product of left primitive rings (@prop:prmt-radical). Second, a potent left primitive ring is a division ring, by @thm:prmt-structure.
:::

## Exercises

::: solution exr:prmt-integers
Both rings are commutative and not fields: $2$ has no inverse in $\mathbb{Z}$, and $(1, 0)(0, 1) = 0$ in $\mathbb{Q} \times \mathbb{Q}$. By @prop:prmt-basic, part 3, neither is left primitive. The module $\mathbb{Z}/p$ is simple over $\mathbb{Z}$, with annihilator $p\mathbb{Z}$. The module $\mathbb{Q}$ with $(a, b) \cdot c = ac$ is simple over $\mathbb{Q} \times \mathbb{Q}$, with annihilator $0 \times \mathbb{Q}$.
:::

::: solution exr:prmt-matrix-ring
Let $v \in D^n$ with $v_j \neq 0$, and let $w \in D^n$. Let $A$ be the matrix whose column $j$ is $w v_j^{-1}$ and whose other columns are $0$. Then $A v = w v_j^{-1} v_j = w$. So $M_n(D) v = D^n$ for every $v \neq 0$, and $D^n$ is simple. If $A$ kills every column, then $A e_j = 0$ is column $j$ of $A$, so $A = 0$, and the module is faithful.

For $d \in D$ the entries of $A(vd)$ are $\sum_l a_{il} v_l d = (Av)_i d$. So $v \mapsto vd$ is $M_n(D)$-linear. These are the maps of @eq:prmt-right-action.
:::

::: solution exr:prmt-weyl-square
Write $a = \sum_i p_i \partial^i$. Then $a(1) = p_0$ and $a(x) = p_0 x + p_1$. So the conditions say $p_0 = 0$ and $p_1 = x^2$, and
$$ a = x^2 \partial + \sum_{i \geq 2} p_i \partial^i = x^2 \partial + \Bigl( \sum_{i \geq 2} p_i \partial^{i-2} \Bigr) \partial^2 . $$
Conversely, $\partial^2$ kills $1$ and $x$, so every $x^2 \partial + c \partial^2$ with $c \in A_1(\mathbb{Q})$ works. For $c \neq 0$ the element $c \partial^2$ has order at least $2$ in the basis of @prop:weya-basis. So $x^2 \partial$ is the only solution of order at most $1$. No solution has order $0$, since $p_1 = x^2 \neq 0$.
:::

::: solution exr:prmt-boolean
From $(x + x)^2 = x + x$ we get $4x = 2x$, so $2x = 0$ for all $x$, and $2 = 2 \cdot 1 = 0$. From $(x + y)^2 = x + y$ we get $x + xy + yx + y = x + y$, so $xy = -yx$. As $2yx = 0$, we get $-yx = yx$, and $xy = yx$.
:::

::: solution exr:prmt-minimal-left
The submodules of $L$ are the left ideals inside $L$, so $L$ is a simple left $R$-module. Let $I = \operatorname{Ann}(L)$, an ideal of $R$. Fix $b \in L$ with $b \neq 0$. For $a \in I$ we have $Rb \subseteq L$, so $aRb \subseteq aL = 0$. As $R$ is prime, @prop:prsr-elements gives $a = 0$. So $L$ is faithful.
:::

::: solution exr:prmt-corner
Let $V$ be a faithful simple $R$-module. Then $eV \neq 0$, since $e \notin \operatorname{Ann}(V) = 0$. For $r \in R$ and $v \in V$ we have $(ere)(ev) = e(rev) \in eV$, and $e$ acts as the identity on $eV$. So $eV$ is a module over $eRe$, whose unit element is $e$.

Let $ev \neq 0$. Since $V$ is simple, $R(ev) = V$. So $(eRe)(ev) = \{ e r e e v \} = e R (ev) = eV$. So every nonzero submodule of $eV$ is $eV$, and $eV$ is simple. If $ere$ kills $eV$, then $ere \, v = ere (ev) = 0$ for all $v \in V$, so $ere = 0$ by faithfulness. So $eV$ is faithful.
:::

::: solution exr:prmt-matrices
Let $V$ be a faithful simple $R$-module. The matrices act on the columns $V^n$ by $(Au)_i = \sum_j a_{ij} u_j$, and this makes $V^n$ a left $M_n(R)$-module. Let $u \neq 0$ with $u_j \neq 0$, and let $w \in V^n$. As $R u_j = V$, there are $r_i$ with $r_i u_j = w_i$. The matrix $A$ whose column $j$ is $(r_1, \dots, r_n)^{\mathsf{T}}$ and whose other columns are $0$ has $Au = w$. So $V^n$ is simple. If $A$ kills $V^n$, apply it to the column with $v$ in place $j$ and $0$ elsewhere: we get $a_{ij} v = 0$ for all $v$, so $a_{ij} = 0$.

Conversely, let $M_n(R)$ be left primitive. Then $M_n(R) \neq 0$, so $R \neq 0$ and $e = E_{11} \neq 0$. The ring $e M_n(R) e$ is the set of matrices $r E_{11}$, and $r \mapsto r E_{11}$ is an isomorphism from $R$ onto it. By @exr:prmt-corner, $R$ is left primitive.
:::

::: solution exr:prmt-finite-rank
The image of $ST$ is $S(TV)$, and the image of $TS$ lies in $TV$. So both have rank at most $\operatorname{rank} T$. The image of $S + T$ lies in $SV + TV$. So $F$ is an ideal. The facts on dimension that we use hold over $D$, as in @sec:prmt-structure.

Let $f : V \to D$ be additive with $f(ud) = f(u) d$, and let $x \in V$. Then $u \mapsto x f(u)$ lies in $\operatorname{End}(V_D)$. Every $G \in F$ is a finite sum of such maps: take a basis $x_1, \dots, x_r$ of $GV$, and write $Gu = \sum_i x_i f_i(u)$. The coefficients $f_i(u)$ are unique, so each $f_i$ has the property of $f$.

Let $I \neq 0$ be an ideal, $T \in I$ and $v$ with $w = Tv \neq 0$. Let $B u = v f(u)$. Then $T B u = w f(u)$. Extend $\{w\}$ to a basis of $V$ (A2, @thm:fld-basis-exists; the proof with Zorn's lemma holds over $D$). Let $A w = x$ and let $A$ kill the other vectors of the basis. Then $A T B u = x f(u)$. So every map $u \mapsto x f(u)$ lies in $I$, and $F \subseteq I$.
:::

::: solution exr:prmt-cube
1. For $x = 2 = 1 + 1$ we get $8 = 2$, so $6 = 0$. Then $e^2 = 9 = 3 + 6 = 3 = e$.
2. The element $e = 3 \cdot 1$ is central. The map $r \mapsto (er, (1 - e)r)$ is a ring homomorphism from $R$ to $eR \times (1 - e)R$, where $eR$ has unit element $e$ and $(1 - e)R$ has unit element $1 - e$. It is injective, since $r = er + (1 - e)r$, and $ea + (1 - e)b$ maps to $(ea, (1 - e)b)$, so it is onto. In $eR$ we have $2e = 6 = 0$. In $(1 - e)R$ we have $3(1 - e) = 3 - 9 = -6 = 0$. Both factors are images of $R$, so they satisfy $x^3 = x$.
3. Let $2 = 0$. Since $1$ commutes with $x$, $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$. This equals $x + 1$, so $3x^2 + 3x = 0$. As $3 = 1$, we get $x^2 = -x = x$. So the ring is Boolean, and it is commutative by @exr:prmt-boolean.
4. Let $3 = 0$. If $t^2 = 0$, then $t = t^3 = 0$. Let $f^2 = f$ and $r \in R$. For $t = fr - frf$ we get $t^2 = frfr - frfrf - frfr + frfrf = 0$, so $fr = frf$. For $s = rf - frf$ we get $s^2 = rfrf - rfrf - frfrf + frfrf = 0$, so $rf = frf$. So $fr = rf$, and every idempotent is central. Next, $(x^2)^2 = x^3 x = x^2$, so every $x^2$ is central. Then $(x + 1)^2 = x^2 + 2x + 1$ is central, so $2x$ is central. Finally $x = 3x - 2x = -2x$ is central.

So both factors of step 2 are commutative, and $R$ is commutative.
:::

::: solution exr:prmt-center
Let $V$ be a faithful simple module and $E = \operatorname{End}_R(V)$. For $z$ in the center $Z(R)$ the map $\lambda_z(v) = zv$ is $R$-linear, since $r z v = z r v$. The map $z \mapsto \lambda_z$ is a ring homomorphism $Z(R) \to E$, and it is injective, since $V$ is faithful. Its image is a commutative subring of the division ring $E$ (@thm:ssm-schur), so it has no zero divisors, and $1 \neq 0$ in it. So $Z(R)$ is a commutative domain.

If $\dim V_D = n$ is finite, then $R \cong M_n(D)$ by @thm:prmt-structure. A matrix that commutes with every $E_{ij}$ is a scalar matrix $cI$, and $cI$ commutes with every $dI$ only when $c \in Z(D)$. So the center is $Z(D)$. It is a field: if $c \in Z(D)$ and $c \neq 0$, then $c^{-1} d = c^{-1} d c c^{-1} = c^{-1} c d c^{-1} = d c^{-1}$ for all $d$.

A second proof of the first part: a left primitive ring is prime by @prop:prmt-basic, and the center of a prime ring is a commutative domain by @exr:prsr-centre.
:::

::: solution exr:prmt-countable-nil
The field $\mathbb{C}$ is uncountable, so $\dim_{\mathbb{C}} R \leq \aleph_0 < \lvert \mathbb{C} \rvert$, and @thm:prmt-amitsur-nil applies.

The ring $\mathbb{C}[t]_{(t)}$ of fractions $f/g$ with $g(0) \neq 0$ is local, with maximal ideal $t \mathbb{C}[t]_{(t)}$. So this ideal is its Jacobson radical, and it contains $t$, which is not nilpotent. The hypothesis $\dim < \lvert k \rvert$ fails. For $c \neq 0$ the fraction $1/(t - c)$ lies in the ring. These fractions are independent: if $\sum_i a_i / (t - c_i) = 0$ for distinct $c_i$, multiply by $\prod_j (t - c_j)$ and put $t = c_i$. This gives $a_i \prod_{j \neq i} (c_i - c_j) = 0$, so $a_i = 0$. So the dimension is at least $\lvert \mathbb{C} \setminus \{0\} \rvert = \lvert \mathbb{C} \rvert$.
:::

::: solution exr:prmt-compute
`Prescribe` gives these operators, and `TestComputeExercise` checks them.

1. $a = 1 + \partial$, since $(1 + \partial)(x^j) = x^j + j x^{j-1}$. Order $0$ fails: $a = g_0 = 1$ gives $a(x) = x$.
2. $a = \partial^2$, since $\partial^2 x^j = j(j-1) x^{j-2}$. Order at most $1$ fails: $a(1) = 0$ and $a(x) = 0$ give $a = 0$.
3. $a = 1 + \frac{1}{24} \partial^4$, since $\partial^4$ kills $x^j$ for $j < 4$ and sends $x^4$ to $24$.

In each case @eq:prmt-triangular has one solution of order at most $4$. An operator of order at most $4$ is fixed by its values on $1, \dots, x^4$ (@sec:prmt-opening). So each answer is the only operator of its order or less with these values.
:::

::: solution exr:prmt-square-central
Let $c(x) = x^2 - x$. Then $c(x + y) - c(x) - c(y) = xy + yx$, so $xy + yx$ is central for all $x$ and $y$. So $x$ commutes with $xy + yx$:
$$ x^2 y + xyx = x(xy + yx) = (xy + yx)x = xyx + y x^2 . $$
So $x^2 y = y x^2$, and $x^2$ is central. Then $x = x^2 - c(x)$ is central, and $R$ is commutative.
:::

::: solution exr:prmt-two-modules
Let $x = (v_1, \dots, v_n)$ and $y = (u_1, \dots, u_m)$, so $z = (x, y)$, and let $N = Rz$. By @thm:prmt-density, $Rx = V_1^n$ and $Ry = V_2^m$. So the projections of $N$ onto $V_1^n$ and $V_2^m$ are onto.

Let $K_1$ be the set of $a \in V_1^n$ with $(a, 0) \in N$, and $K_2$ the set of $b \in V_2^m$ with $(0, b) \in N$. For $a \in V_1^n$ choose $b$ with $(a, b) \in N$, and let $\psi(a) = b + K_2$. If also $(a, b') \in N$, then $(0, b - b') \in N$, so $\psi$ is well defined. It is $R$-linear and onto, and its kernel is $K_1$. So $Q = V_1^n / K_1 \cong V_2^m / K_2$.

Suppose $Q \neq 0$. The module $Q$ is generated by the images of $(v_1, 0, \dots, 0), \dots, (0, \dots, 0, v_n)$, since $R v_i = V_1$. By Zorn's lemma, as in the proof of @prop:prmt-basic, part 1, $Q$ has a maximal submodule $Q_0$, and $S = Q / Q_0$ is simple. The map $V_1^n \to S$ is onto, so its restriction to some copy of $V_1$ is not zero. By @thm:ssm-schur it is an isomorphism, so $S \cong V_1$. In the same way the map $V_2^m \to V_2^m / K_2 \cong Q \to S$ gives $S \cong V_2$. This contradicts $V_1 \not\cong V_2$. So $Q = 0$, and $K_1 = V_1^n$. In the same way $K_2 = V_2^m$. So $N$ contains $V_1^n \oplus 0$ and $0 \oplus V_2^m$, and $N = M$. An $r$ with $rz = (w_1, \dots, w_n, y_1, \dots, y_m)$ does what we want.
:::

::: solution exr:prmt-end-quotient
1. Let $V_j$ be the span of $e_1, \dots, e_j$. A subspace $U$ of $V$ has a countable basis: extend a basis of $U \cap V_j$ to one of $U \cap V_{j+1}$ for $j = 1, 2, \dots$, and take the union. Let $T$ have infinite rank, and let $w_1, w_2, \dots$ be a basis of $TV$. Choose $u_i$ with $T u_i = w_i$, and let $B e_i = u_i$. Extend the $w_i$ to a basis of $V$ (A2, @thm:fld-basis-exists), and let $A w_i = e_i$ and let $A$ kill the other vectors of the basis. Then $A T B e_i = A w_i = e_i$, so $A T B = 1$. So an ideal that contains a map of infinite rank is $R$. A nonzero ideal inside $F$ is $F$, by @exr:prmt-finite-rank. So the ideals are $0$, $F$ and $R$, and they are distinct, since $F$ contains the rank one maps and not the identity.
2. The ideals of $R/F$ are the images of the ideals of $R$ that contain $F$, so they are $0$ and $R/F$, and $R/F \neq 0$. So $R/F$ is simple, and it is left primitive by @prop:prmt-basic, part 1.
3. For $j \geq 1$ let $N_j$ be the set of $2^{j-1}(2l - 1)$ with $l \geq 1$. These sets are infinite, and they partition the positive integers. Let $E_j$ be the map that fixes $e_i$ for $i \in N_{j+1} \cup N_{j+2} \cup \dots$ and kills the other $e_i$, with $E_0 = 1$. Then $E_{j+1} E_j = E_{j+1}$, so the left ideals $L_j = (R E_j + F)/F$ of $R/F$ satisfy $L_{j+1} \subseteq L_j$. Suppose $E_j = S E_{j+1} + G$ with $S \in R$ and $G \in F$. For $i \in N_{j+1}$ we have $E_{j+1} e_i = 0$ and $E_j e_i = e_i$, so $G e_i = e_i$ for infinitely many $i$, and $G$ has infinite rank. This is false, so $L_{j+1} \neq L_j$. The chain $L_0 \supsetneq L_1 \supsetneq \cdots$ does not stop, and $R/F$ is not left Artinian.

By @prop:prmt-artinian, a simple ring that is not left Artinian is not a matrix ring over a division ring. So $R/F$ is a left primitive ring whose faithful simple modules all have infinite dimension over their division rings.
:::

::: solution exr:prmt-lean
```lean
example {R M : Type*} [Ring R] [AddCommGroup M] [Module R M] [IsSemisimpleModule R M]
    (f : Module.End (Module.End R M) M) (m₁ m₂ : M) :
    ∃ r : R, f m₁ = r • m₁ ∧ f m₂ = r • m₂ := by
  classical
  obtain ⟨r, hr⟩ := jacobson_density f {m₁, m₂}
  exact ⟨r, hr m₁ (by simp), hr m₂ (by simp)⟩
```

The set $\{m_1, m_2\}$ is a `Finset M`, which needs decidable equality on $M$; the line `classical` gives it. The two goals `m₁ ∈ {m₁, m₂}` and `m₂ ∈ {m₁, m₂}` close by `simp`.
:::
