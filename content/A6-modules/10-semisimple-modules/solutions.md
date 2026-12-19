---
title: Solutions
---

## Check yourself

::: answer chk:ssm-simple
1. $\mathbb{Z}/6$ is not simple, since $(2)$ is a submodule. $\mathbb{Q}[x]/(x^2 - 2)$ is simple, since $x^2 - 2$ is irreducible over $\mathbb{Q}$. $\mathbb{C}[x]/(x^2 + 1)$ is not simple, since $x^2 + 1 = (x - i)(x + i)$ and $(x - i)/(x^2 + 1)$ is a proper submodule other than $0$.
2. No. An upper triangular matrix takes $e_1$ to a multiple of $e_1$, so the line $k e_1$ is a submodule.
3. $\operatorname{Ann}(e_2)$ is the set of matrices with second column $0$. The map $A \mapsto A e_2$ takes $M_2(k)$ onto the simple module $k^2$, so its kernel is a maximal left ideal.
:::

::: answer chk:ssm-schur
1. The image of a map $\mathbb{Z}/p \to \mathbb{Z}/q$ has order dividing $p$ and $q$, so the map is $0$. $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/p) \cong \mathbb{Z}/p$, a field.
2. The module is the field $\mathbb{Q}(\sqrt 2)$, and a $\mathbb{Q}[x]$-linear map commutes with $\sqrt 2$, the action of $x$. So it is a product by an element of $\mathbb{Q}(\sqrt 2)$, and the ring is $\mathbb{Q}(\sqrt 2)$.
3. $S \cong \mathbb{C}[x]/(p)$ with $p$ irreducible, so $p = x - \lambda$. Then $x$ acts on $S$ as $\lambda$.
:::

::: answer chk:ssm-semisimple
1. $\mathbb{Z}/30 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/5$ is semisimple. $\mathbb{Z}/12$ is not, since its submodule $(3) \cong \mathbb{Z}/4$ is not semisimple (@prop:ssm-sub-quotient).
2. $0 \oplus \mathbb{Z}/2$ and the diagonal $\{(0, 0), (1, 1)\}$.
3. No. A simple subgroup has prime order, and $\mathbb{Q}$ has no elements of finite order other than $0$. So $\mathbb{Q} \neq 0$ is not a sum of simple submodules.
:::

::: answer chk:ssm-operators
1. Yes. The eigenvalues $1$ and $2$ are distinct, so $m_A = (x - 1)(x - 2)$ has no square factor.
2. $m_N = x^m$ for some $m$, and $m \geq 2$ since $N \neq 0$. So $m_N$ has a square factor, and @thm:ssm-operator applies.
3. Yes. $m_A$ divides $x^2 + 1$, which is irreducible over $\mathbb{R}$. So $m_A = x^2 + 1$, with no square factor.
:::

::: answer chk:ssm-cyclic
1. $\mathbb{C}[C_3] \cong \mathbb{C}^3$ and $\mathbb{Q}[C_3] \cong \mathbb{Q} \times \mathbb{Q}(\omega)$, with $\omega$ a primitive cube root of $1$.
2. $\mathbb{F}_3[C_3]$ is not semisimple, since $3$ divides $3$. $\mathbb{F}_2[C_3] \cong \mathbb{F}_2 \times \mathbb{F}_4$ is semisimple.
3. The divisors of $8$ are $1, 2, 4, 8$, so the dimensions are $\varphi(d) = 1, 1, 2, 4$.
:::

::: answer chk:ssm-isotypic
1. The components are $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus 0$ and $0 \oplus 0 \oplus \mathbb{Z}/3$. The ring of endomorphisms is $M_2(\mathbb{F}_2) \times \mathbb{F}_3$.
2. $\operatorname{soc}(\mathbb{Z}/100) = (10)$, of order $10$. $\operatorname{soc}(\mathbb{Z}/4 \oplus \mathbb{Z}/2) = (2) \oplus \mathbb{Z}/2$, of order $4$.
3. $3^2 + 1^2 = 10$.
:::

::: answer chk:ssm-rings
1. $\mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$ is semisimple. $\mathbb{Z}/12$ is not, since its ideals are its subgroups, and $\mathbb{Z}/12$ is not a semisimple $\mathbb{Z}$-module.
2. Two: $\mathbb{C}^2$, on which the factor $\mathbb{C}$ acts as $0$, and $\mathbb{C}$, on which $M_2(\mathbb{C})$ acts as $0$.
3. For a line $W \subseteq k^2$, the matrices whose rows lie in $W$ form a left ideal $L_W \cong k^2$, which is simple. These are the simple left ideals. Then $M_2(k) = L_{k(1,0)} \oplus L_{k(0,1)} = L_{k(1,0)} \oplus L_{k(1,1)}$.
:::

## Exercises

::: solution exr:ssm-z12
1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$. The group $\mathbb{Z}/4$ has a unique minimal subgroup, $(2)$. Two summands other than $0$ would both contain it, so they would not meet in $0$.
2. It is not semisimple, since $\mathbb{Z}/4$ is not. The socle is $(2)$, by @prop:ssm-socle-zn. A complement of $(6)$ has order $6$, and the only subgroup of order $6$ is $(2)$, which contains $(6)$.
3. They are $\mathbb{Z}/12$ modulo its maximal ideals $(2)$ and $(3)$ (@prop:ssm-simple-cyclic), so $\mathbb{Z}/2$ and $\mathbb{Z}/3$.
:::

::: solution exr:ssm-char2
When $\operatorname{char} k \neq 2$, the factors $x - 1$ and $x + 1$ are distinct, and @thm:rcrt-crt gives $M \cong k[x]/(x - 1) \oplus k[x]/(x + 1)$. The summands are the lines of $x + 1$ and $x - 1$ in $M$. When $\operatorname{char} k = 2$, $x^2 - 1 = (x + 1)^2$ has a square factor, so $M$ is not semisimple by @thm:ssm-operator.
:::

::: solution exr:ssm-z36
$\operatorname{soc}(\mathbb{Z}/36) = (6) = (18) \oplus (12)$, with components of orders $2$ and $3$. $\operatorname{soc}(\mathbb{Z}/6 \oplus \mathbb{Z}/36) = \mathbb{Z}/6 \oplus (6)$. Its components are $(3) \oplus (18) \cong (\mathbb{Z}/2)^2$ and $(2) \oplus (12) \cong (\mathbb{Z}/3)^2$.
:::

::: solution exr:ssm-which-simple
1. $\mathbb{Q}$ over $\mathbb{Z}$ is not simple, since $\mathbb{Z} \subset \mathbb{Q}$. Over $\mathbb{Q}$ it is simple, with ring of endomorphisms $\mathbb{Q}$.
2. Over $k(t)$ it is simple, with ring of endomorphisms $k(t)$. Over $k[t]$ it is not, since $k[t] \subset k(t)$.
3. $x$ satisfies $x^2 - x + 1 = 0$, which has no real root. So the module is $\mathbb{R}[x]/(x^2 - x + 1) \cong \mathbb{C}$, which is simple, with ring of endomorphisms $\mathbb{C}$.
:::

::: solution exr:ssm-quaternion-matrix
1. $\mathbb{H}^2$ is simple by @prop:ssm-matrix-simple, and its real dimension is $8$.
2. By @ex:ssm-end-column, the endomorphisms are the right products by elements of $\mathbb{H}$, so the ring is $\mathbb{H}^{\mathrm{op}}$. The map $q \mapsto \bar q$ reverses products, so $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$.
3. $\dim_{\mathbb{R}} R = 16$, and ${}_R R = C_1 \oplus C_2$ with $C_j \cong \mathbb{H}^2$. So there are $2$ copies.
:::

::: solution exr:ssm-q-c4
1. $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, so $\mathbb{Q}[C_4] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$, with dimensions $1, 1, 2$.
2. $x^2 + 1$ has no root mod $3$, so $\mathbb{F}_3[C_4] \cong \mathbb{F}_3^2 \times \mathbb{F}_9$. Mod $5$, $x^4 - 1$ has the four roots $1, 2, 3, 4$, so $\mathbb{F}_5[C_4] \cong \mathbb{F}_5^4$.
3. In characteristic $2$, $x^4 - 1 = (x + 1)^4$. By @prop:ssm-socle-zn the socle is the line of $(x + 1)^3$.
:::

::: solution exr:ssm-f2-dim3
A semisimple module is a sum of $\mathbb{F}_2[x]/(p)$ with $p$ irreducible, and the summands are unique up to isomorphism (@thm:flen-krull-schmidt). The irreducible $p$ of degree at most $3$ are $x$, $x + 1$, $x^2 + x + 1$, $x^3 + x + 1$ and $x^3 + x^2 + 1$. There are $3$ patterns of degrees, $1 + 1 + 1$, $1 + 2$ and $3$, and they give $4 + 2 + 2 = 8$ choices of polynomials:

1. three of degree $1$: $\operatorname{diag}(0,0,0)$, $\operatorname{diag}(0,0,1)$, $\operatorname{diag}(0,1,1)$, $\operatorname{diag}(1,1,1)$;
2. one of degree $1$ and one of degree $2$: $\operatorname{diag}(0, C)$ and $\operatorname{diag}(1, C)$, with $C$ the companion matrix of $x^2 + x + 1$;
3. one of degree $3$: the companion matrices of $x^3 + x + 1$ and $x^3 + x^2 + 1$.
:::

::: solution exr:ssm-no-nilpotent-ideal
1. Let $x \in I$. Then $x = xe + xf$, with $x - xe \in I$ and $xf \in J$. So $xf \in I \cap J = 0$, and $x = xe$. For $x = e$ this gives $e^2 = e$, and $I = Ie \subseteq Re \subseteq I$.
2. If $I = Re$ and $I^n = 0$, then $e = e^n \in I^n = 0$, so $I = 0$.
3. In $T_2(k)$, the line $kE_{12}$ is a left ideal with square $0$. In $\mathbb{Z}/8$, the ideal $(2)$ has cube $0$.
:::

::: solution exr:ssm-submodules-count
1. The submodules are the subspaces over $\mathbb{F}_p$: $0$, the whole module, and $(p^2 - 1)/(p - 1) = p + 1$ lines.
2. $\mathbb{Q}[C_6] \cong S_1 \oplus S_2 \oplus S_3 \oplus S_4$ with four simple summands, no two isomorphic, since their annihilators $(\Phi_d)$ differ. A submodule $N$ is semisimple by @prop:ssm-sub-quotient. By @prop:ssm-isotypic, $N$ is the sum of its isotypic components, and each $N_S$ lies in the $S$-component of $\mathbb{Q}[C_6]$, which is one $S_i$. Since $S_i$ is simple, $N_S$ is $0$ or $S_i$. So $N$ is the sum of a set of the $S_i$, which gives $2^4 = 16$. The ring is commutative, so each submodule is an ideal.
:::

::: solution exr:ssm-multiplicities
$M \cong (\mathbb{Z}/2)^2 \oplus (\mathbb{Z}/3)^2 \oplus (\mathbb{Z}/5)^2$, since $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ and so on. The isotypic components are the subgroups of elements of order dividing $2$, $3$ and $5$, each of multiplicity $2$. The $v$ with $2v = 0$ are $(3a, 5b, 0)$, four elements, which is $(\mathbb{Z}/2)^2$, of dimension $2$ over $\mathbb{F}_2$. By @thm:ssm-end-isotypic, $\operatorname{End}(M) \cong M_2(\mathbb{F}_2) \times M_2(\mathbb{F}_3) \times M_2(\mathbb{F}_5)$, of order $2^4 \cdot 3^4 \cdot 5^4 = 810000$.
:::

::: solution exr:ssm-real-blocks
1. $A = \operatorname{diag}(J, J, 1)$ with $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
2. $S_1$ and $S_2$ are simple and not isomorphic, $\operatorname{End}(S_1) \cong \mathbb{C}$ by @sec:ssm-schur, and $\operatorname{End}(S_2) = \mathbb{R}$. So @thm:ssm-end-isotypic gives $M_2(\mathbb{C}) \times \mathbb{R}$, of real dimension $8 + 1 = 9$. The matrices that commute with $A$ are the $\mathbb{R}[x]$-linear maps of $M$, so they form a space of dimension $9$.
3. They are $\operatorname{diag}(B, c)$ with $c \in \mathbb{R}$ and $B$ a $4 \times 4$ matrix of four $2 \times 2$ blocks $aI + bJ$.
:::

::: solution exr:ssm-c2xc2
1. In $\mathbb{F}_3$, $2$ is a unit. For $s = \pm 1$, $u_s = (1 + sa)/2$ has $u_s^2 = u_s$, $u_1 + u_{-1} = 1$ and $u_1 u_{-1} = 0$. The same holds for $v_t = (1 + tb)/2$. So the four products $u_s v_t = (1 + sa)(1 + tb)/4$ are idempotents with sum $1$ and products $0$. Each $u_s v_t$ spans a line on which $a$ acts as $s$ and $b$ as $t$. So $\mathbb{F}_3[G] \cong \mathbb{F}_3^4$.
2. Let $S$ be a simple submodule. Since $(1 + a)^2 = 0$, the kernel of $1 + a$ on $S$ is a submodule other than $0$, so it is $S$. The same holds for $1 + b$. So $S$ lies in the fixed vectors of $G$, which form the line of $1 + a + b + ab = (1 + a)(1 + b)$. This line is the socle. It is not all of $\mathbb{F}_2[G]$, so $\mathbb{F}_2[G]$ is not semisimple.
:::

::: solution exr:ssm-socle-essential
The submodule $N \neq 0$ has finite length, so a submodule of $N$ other than $0$ of least length is simple. It lies in $N \cap \operatorname{soc}(M)$. If $f$ is injective on the socle and $\ker f \neq 0$, then $\ker f$ meets the socle in a submodule other than $0$, which is a contradiction. The $\mathbb{Z}$-module $\mathbb{Z}$ has socle $0$, since each subgroup $n\mathbb{Z} \neq 0$ contains $2n\mathbb{Z}$.
:::

::: solution exr:ssm-tensor-split
By @prop:tnsm-cc, $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$. A product of two fields is the sum of two simple ideals, so it is semisimple. Its simple modules are $\mathbb{C}$ with the first factor acting and $\mathbb{C}$ with the second factor acting. The algebra $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}[x]/(x^2)$ is $\mathbb{C}[x]/(x^2)$, since $1, x$ is a basis. Its only proper ideal other than $0$ is $(x)$, which has no complement. So it is not semisimple.
:::

::: solution exr:ssm-schur1905
1. $\rho(h) \bar X \rho(h)^{-1} = \sum_g \rho(hg) X \rho(hg)^{-1} = \bar X$, since $hg$ runs over $G$.
2. So $\bar X$ is $\mathbb{C}[G]$-linear on the simple module $\mathbb{C}^n$, and @prop:ssm-schur-closed gives $\bar X = cI$. Each term has trace $\operatorname{tr} X$, so $cn = |G| \operatorname{tr} X$.
3. Here $n = 1$ and each term is $X$, so $\bar X = 4X = (4 \operatorname{tr} X / 1) I$.
:::

::: solution exr:ssm-maschke1899
1. For $h \in G$, $h \bar\pi h^{-1} = \frac{1}{|G|} \sum_g (hg) \pi (hg)^{-1} = \bar\pi$, so $\bar\pi$ is $k[G]$-linear. Each term takes $V$ into $gW = W$. For $w \in W$, $g^{-1} w \in W$, so $g \pi g^{-1} w = w$, and $\bar\pi w = w$.
2. So $\bar\pi^2 = \bar\pi$ with image $W$. Then $V = W \oplus \ker \bar\pi$, and the kernel is a submodule. Each submodule has a complement, and @thm:ssm-equivalent applies.
3. Here $1/|G| = 1/2$ does not exist. The sum $\pi + g \pi g^{-1}$ takes $1 + g$ to $2(1 + g) = 0$, so it is not a projection onto $W$.
:::

::: solution exr:ssm-compute
1. The dimensions are $\varphi(d)$ for the divisors $d$ of $n$, one for each divisor. For example $n = 12$ gives $1, 1, 2, 2, 2, 4$.
2. For $n = 1, 3, 5, \dots, 21$ the numbers are $1, 2, 2, 3, 3, 2, 2, 5, 3, 2, 6$. The number is $2$ for $n = 3, 5, 11, 13, 19$. These are the primes $n$ for which $2$ has order $n - 1$ mod $n$.
3. Twelve of the sixteen matrices give a semisimple $V_A$. The four exceptions are $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $\begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$.
:::

::: solution exr:ssm-lean
This is `LinearMap.bijective_of_ne_zero` in Mathlib.

```lean
example {R M N : Type*} [Ring R] [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    [IsSimpleModule R M] [IsSimpleModule R N] (f : M →ₗ[R] N) (h : f ≠ 0) :
    Function.Bijective f :=
  LinearMap.bijective_of_ne_zero h
```
:::
