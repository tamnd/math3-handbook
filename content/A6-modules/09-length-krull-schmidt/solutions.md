---
title: Solutions
---

## Check yourself

::: answer chk:flen-chains
1. It is Noetherian, by @cor:flen-finitely-generated. It is not Artinian, since $2^k\mathbb{Z} \oplus 0$ goes down for ever.
2. The chain $0 \oplus 2^k\mathbb{Z}$ goes down for ever, and the chain $H_k \oplus 0$ of @prop:flen-prufer goes up for ever.
3. Choose distinct basis vectors $e_1, e_2, \dots$. The spans $V_k$ of $e_1, \dots, e_k$ go up. The spans $W_k$ of all basis vectors except $e_1, \dots, e_k$ go down.
:::

::: answer chk:flen-rings
1. The matrices with $a = c = 0$ and $b \in B$ form a right ideal, since the right factor multiplies $b$ by $c' \in \mathbb{Z}$. So $R'$ is not right Noetherian. The map $\begin{bmatrix} a & b \\ 0 & c \end{bmatrix} \mapsto \begin{bmatrix} c & b \\ 0 & a \end{bmatrix}$ reverses products and takes $R'$ onto the ring $R$ of @prop:flen-left-not-right. So the left ideals of $R'$ are the right ideals of $R$, and $R'$ is left Noetherian.
2. A left ideal is a subgroup of $\mathbb{Z}^4$, so $M_2(\mathbb{Z})$ is left Noetherian. The ideals $M_2(2^k\mathbb{Z})$ go down for ever, so it is not left Artinian.
3. There are four: $kE_{12}$, $kE_{11} + kE_{12}$ (second row $0$), $kE_{12} + kE_{22}$ (first column $0$) and $T_2(k)$. If $L \ni E_{12}$ has an element $aE_{11} + dE_{22}$ with $a, d \neq 0$, then $E_{11}$ and $E_{22}$ are in $L$, and $L = T_2(k)$.
:::

::: answer chk:flen-jordan-holder
1. The series follow the orders of the prime factors $2, 2, 3$: $\mathbb{Z}/12 \supset (2) \supset (4) \supset 0$, $\mathbb{Z}/12 \supset (2) \supset (6) \supset 0$ and $\mathbb{Z}/12 \supset (3) \supset (6) \supset 0$. There are three.
2. $\mathbb{Z}/2 \oplus \mathbb{Z}/4 \supset \mathbb{Z}/2 \oplus (2) \supset 0 \oplus (2) \supset 0$, with the factors $\mathbb{Z}/2$, $\mathbb{Z}/2$ and $\mathbb{Z}/2$.
3. Each series is $0 \subset L \subset V$ with a line $L$. There are infinitely many lines, so there are infinitely many series.
:::

::: answer chk:flen-length
1. $72 = 2^3 \cdot 3^2$, so $\ell = 5$, with the factors $\mathbb{Z}/2$ three times and $\mathbb{Z}/3$ twice.
2. $x^4 + x = x(x + 1)(x^2 + x + 1)$, and $x^2 + x + 1$ has no root in $\mathbb{F}_2$. So the length is $3$.
3. $\ell(B) = \ell(\mathbb{Z}/4) + \ell(\mathbb{Z}/6) = 4$, and $|B| = 4 \cdot 6 = 24$.
:::

::: answer chk:flen-fitting
1. The kernels of $2, 4, 8$ are $(6), (3), (3)$, and the images are $(2), (4), (4)$. So $n = 2$ and $\mathbb{Z}/12 = (3) \oplus (4)$, with $(3) \cong \mathbb{Z}/4$ and $(4) \cong \mathbb{Z}/3$.
2. $A^2 = A$, with rank $1$. So $n = 1$, $\ker A = \mathbb{Q}e_1$ and $A(\mathbb{Q}^2) = \mathbb{Q}(1, 1)$.
3. Let $a/b$ and $c/d$ be nonzero elements of two subgroups. Then $ac = cb \cdot \frac{a}{b} = ad \cdot \frac{c}{d}$ is a nonzero element of both. So two nonzero subgroups always meet.
:::

::: answer chk:flen-local
1. $\mathbb{Z}/9$ is local, with $\mathfrak{m} = (3)$. $\mathbb{Z}/10$ is not, since $5 + 6 = 1$. $\mathbb{Q}[x]/(x^2 + 1)$ is a field, so it is local with $\mathfrak{m} = 0$.
2. The non-units are $0$, $x$, $x^2$ and $x + x^2$, the elements with $a_0 = 0$. They form the ideal $(x)$.
3. Let $N = E_{12}$, so $N^2 = 0$. For $a \neq 0$, $(aI + bN)^{-1} = a^{-1}I - a^{-2}bN$. The elements $bN$ are nilpotent, and their sums are of the same form. So $R$ is local, with $\mathfrak{m} = kN$.
:::

::: answer chk:flen-krull-schmidt
1. $\mathbb{Z}/4 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/9$. Each $\mathbb{Z}/p^k$ is indecomposable, since its subgroups form a chain.
2. $V_A = \mathbb{Q}e_1 \oplus \mathbb{Q}e_2 \oplus \mathbb{Q}e_3 \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$. The summands are not unique: $\mathbb{Q}(e_1 + e_2) \oplus \mathbb{Q}e_2 \oplus \mathbb{Q}e_3$ is another split.
3. No. The meet of two nonzero subgroups $a\mathbb{Z}$ and $b\mathbb{Z}$ contains $ab \neq 0$.
:::

## Exercises

::: solution exr:flen-z360
$360 = 2^3 \cdot 3^2 \cdot 5$, so $\ell = 6$ by @prop:flen-zn-length. The factors are $\mathbb{Z}/2$ three times, $\mathbb{Z}/3$ twice and $\mathbb{Z}/5$. One series is $\mathbb{Z}/360 \supset (2) \supset (4) \supset (8) \supset (24) \supset (72) \supset 0$.
:::

::: solution exr:flen-kx3
The submodules are the ideals $(x^j)/(x^3)$ for $j = 0, 1, 2, 3$, and they form a chain. So $k[x]/(x^3) \supset (x) \supset (x^2) \supset 0$ is the only series. For $x^3 - x = x(x - 1)(x + 1)$, two series are $M \supset (x) \supset (x(x - 1)) \supset 0$ and $M \supset (x - 1) \supset ((x - 1)(x + 1)) \supset 0$.
:::

::: solution exr:flen-prufer-fg
Let $S$ be a finite subset. Each element has order $p^j$ for some $j$, so $S \subseteq H_k$ for the largest such $j = k$. Then $S$ generates a subgroup of $H_k$, and $H_k \neq \mathbb{Z}(p^\infty)$.
:::

::: solution exr:flen-which-finite
$\mathbb{Z}/8 \oplus \mathbb{Z}/9$ has length $3 + 2 = 5$. The others have infinite length. $\mathbb{Q}$ has the chain $2^k\mathbb{Z}$, which goes down for ever. $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}/2$ and $\mathbb{Q}/\mathbb{Z}$ contain $\mathbb{Z}(2^\infty)$, which is not Noetherian.
:::

::: solution exr:flen-matrix-length
1. For $X \in R$ and $C \in C_1$, the second column of $XC$ is $X \cdot 0 = 0$. Let $C \in C_1$ have the first column $v \neq 0$. For each column $w$ there is an $X$ with $Xv = w$. So $C$ generates $C_1$, and $C_1$ is simple.
2. $R = C_1 \oplus C_2$, with $C_2$ the matrices with first column $0$, and $C_2 \cong C_1$. So $\ell({}_R R) = 2$. The product $E_{ij}X$ has the row $j$ of $X$ as its row $i$. So a left ideal is the set $L_W$ of the matrices with rows in a subspace $W$ of $k^2$. A series is $0 \subset L_W \subset R$ with a line $W$, and $\mathbb{F}_q^2$ has $q + 1$ lines.
:::

::: solution exr:flen-z8
1. The endomorphisms are the multiplications by $a \in \mathbb{Z}/8$. For $a$ even, $a^3 = 0$, and for $a$ odd, $a$ is a unit. The nilpotent ones are $0, 2, 4, 6$.
2. Multiplication by $4$ on $\mathbb{Z}/12$ has $4^2 = 4$, so it is neither. @cor:flen-nilpotent-or-unit needs an indecomposable module, and $\mathbb{Z}/12 = (3) \oplus (4)$.
:::

::: solution exr:flen-fitting-matrix
The rows of $A$ give rank $2$. $A^2$ has the rows $0$, $0$ and $(-1, 2, 9)$, and $A^3$ has the rows $0$, $0$ and $(-3, 6, 27)$. So the ranks are $2, 1, 1$, and $n = 2$. $\ker A^2$ is the plane $-a + 2b + 9c = 0$, with the basis $u = (2, 1, 0)$ and $Au = (3, -3, 1)$. $A^2(\mathbb{Q}^3) = \mathbb{Q}e_3$, and $Ae_3 = 3e_3$. In the basis $u, Au, e_3$, the matrix is $\begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 3 \end{bmatrix}$.
:::

::: solution exr:flen-t2-ideals
1. Let $L = kX$ with $X = \begin{bmatrix} a & b \\ 0 & d \end{bmatrix}$. If $d \neq 0$, then $E_{12}X = dE_{12}$ is not a multiple of $X$. So $d = 0$, and then $\begin{bmatrix} p & q \\ 0 & r \end{bmatrix} X = pX$. The answer is the lines $k(aE_{11} + bE_{12})$ with $(a, b) \neq (0, 0)$.
2. $X \begin{bmatrix} p & q \\ 0 & r \end{bmatrix} = \begin{bmatrix} ap & aq + br \\ 0 & 0 \end{bmatrix}$. For $p = r = 0$ and $q = 1$ this is $aE_{12}$, a multiple of $X$ only when $a = 0$. So only $kE_{12}$ is also a right ideal.
:::

::: solution exr:flen-local-examples
$\mathbb{Z}/27$ is local with $\mathfrak{m} = (3)$. $\mathbb{Z}/12$ is not, since $4 + 9 = 1$. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ is local with $\mathfrak{m} = 0$. In $\mathbb{R}[x]/(x^2 - 1)$, the zero divisors $\frac{1}{2}(1 + x)$ and $\frac{1}{2}(1 - x)$ have the sum $1$. $\mathbb{Q}[[x]]$ is local with $\mathfrak{m} = (x)$. $M_2(k)$ is not, since $E_{11} + E_{22} = I$.
:::

::: solution exr:flen-length-lattice
1. By part 2 of @thm:modh-isomorphism-theorems and @thm:flen-length-additive, $\ell(N + K) - \ell(K) = \ell(N) - \ell(N \cap K)$.
2. $N$ has order $15$ and $K$ has order $10$. $N + K = (2)$ has order $30$, and $N \cap K = (12)$ has order $5$. So $\ell(N + K) + \ell(N \cap K) = 3 + 1$ and $\ell(N) + \ell(K) = 2 + 2$.
:::

::: solution exr:flen-noetherian-onto
1. Let $\ker f^n = \ker f^{n+1}$, and $x \in \ker f$. Since $f^n$ is onto, $x = f^n(y)$. Then $f^{n+1}(y) = 0$, so $y \in \ker f^n$ and $x = 0$.
2. Let $f^n(M) = f^{n+1}(M)$, and $m \in M$. Then $f^n(m) = f^{n+1}(y)$ for some $y$. So $f^n(m - f(y)) = 0$, and $m = f(y)$ since $f^n$ is injective.
3. On $\mathbb{Z}(p^\infty)$, multiplication by $p$ is onto and not injective. On $\mathbb{Z}$, multiplication by $2$ is injective and not onto.
:::

::: solution exr:flen-cancel
Split $M$, $N$ and $N'$ into indecomposable modules by @thm:flen-krull-schmidt. The two splits of $M \oplus N \cong M \oplus N'$ have the same summands up to isomorphism, with the same multiplicities. Remove the summands of $M$, and the summands of $N$ and $N'$ agree. So $N \cong N'$. For the example, the map $(a, (x_1, x_2, \dots)) \mapsto (a, x_1, x_2, \dots)$ is an isomorphism $\mathbb{Z} \oplus \mathbb{Z}^{(\mathbb{N})} \to \mathbb{Z}^{(\mathbb{N})}$. So $M \oplus N \cong M \oplus N'$, but $\mathbb{Z} \not\cong 0$.
:::

::: solution exr:flen-local-one-minus
1. If $R$ is local and $x$ and $1 - x$ are non-units, their sum $1$ is a non-unit, which is false. Conversely, let $a, b$ be non-units with $a + b = u$ a unit. Then $x = u^{-1}a$ and $1 - x = u^{-1}b$ are non-units, against the hypothesis.
2. If $R$ is local, @prop:flen-local-ideal gives the one maximal left ideal $\mathfrak{m}$. Conversely, let $L$ be the only maximal left ideal. By Zorn's lemma, each left ideal $\neq R$ lies in a maximal left ideal, so in $L$, since a union of a chain of left ideals without $1$ does not contain $1$. A unit is not in $L$. Let $x \notin L$. Then $Rx = R$, so $yx = 1$ for some $y$.

   If $1 - xy \notin L$, then $w(1 - xy) = 1$ for some $w$. Multiply on the right by $x$: $w(x - xyx) = 0$, so $x = 0$, which is false. So $1 - xy \in L$. If $y \in L$, then $xy \in L$ and $1 \in L$, which is false. So $y \notin L$, and $zy = 1$ for some $z$. Then $z = z(yx) = (zy)x = x$, so $x$ is a unit. So $L$ is the set of the non-units, and the sum of two non-units is a non-unit.
:::

::: solution exr:flen-length-two
A $\mathbb{Z}$-module with these factors has a submodule $N \cong \mathbb{Z}/p$ with $M/N \cong \mathbb{Z}/p$. So $p^2M = 0$ and $|M| = p^2$, and $M$ is $\mathbb{Z}/p^2$ or $(\mathbb{Z}/p)^2$. The first is indecomposable, since its subgroups form a chain, and the second is not. For $k[x]$, $M$ is $k^2$ with $x$ acting by a matrix $A$ with $A^2 = 0$. If $A = 0$, then $M \cong (k[x]/(x))^2$. If $A \neq 0$, then $M \cong k[x]/(x^2)$, which is indecomposable, since its only line that $A$ keeps is $\ker A$.
:::

::: solution exr:flen-remak1911
1. An indecomposable subgroup of order $4$ is cyclic, since $(\mathbb{Z}/2)^2$ is decomposable. The cyclic ones are $\langle (1, 0) \rangle$ and $\langle (1, 1) \rangle$, and both contain $(2, 0)$. A summand of order $2$ cannot contain $(2, 0)$, so it is $\langle (0, 1) \rangle$ or $\langle (2, 1) \rangle$. Each of the four pairs works.
2. $\langle (0, 1) \rangle \neq \langle (2, 1) \rangle$, but both are $\cong \mathbb{Z}/2$.
3. A finite abelian group is a $\mathbb{Z}$-module of finite length, and its subgroups are its submodules. So @thm:flen-krull-schmidt gives the uniqueness of the indecomposable factors.
:::

::: solution exr:flen-lam2001
1. Fix $a \neq 0$ in $I$. For $b \in I$, $af(b) = f(ab) = bf(a)$, so $f(b) = qb$ with $q = f(a)/a$. If $I = (a)$, then $qa \in (a)$, so $q \in R$.
2. For $I = 6\mathbb{Z}$, $\operatorname{End}(I) \cong \mathbb{Z}$, and $3 + (-2) = 1$. For $I = (2, 1 + \sqrt{-5})$, $I^2 = (2)$. From $qI \subseteq I$ we get $2qR = qI^2 \subseteq I^2 = 2R$, so $q \in R$, and $\operatorname{End}(I) \cong R$. Again $3 + (-2) = 1$ with non-units $3$ and $-2$.
3. The determinant of $(2, 1), (3, 2)$ is $1$, so $M = N_1 \oplus N_2$. The determinant of $(2, 1), (0, 1)$ is $2$, so $N_1 \oplus M'$ has index $2$ in $M$. The determinant of $(3, 2), (0, 1)$ is $3$, so $N_2 \oplus M'$ has index $3$. The lemma does not apply, since $\operatorname{End}(M_1) \cong \mathbb{Z}$ is not local.
:::

::: solution exr:flen-compute
1. and 2. The product of the invariant factors is $n$. So, by @thm:flen-length-additive and @prop:flen-zn-length, the length is the number of prime factors of $n$, and the factors are the $\mathbb{Z}/p$ for these primes. $n = 128$ has the most groups, $15$, the partitions of $7$.
3. $x^{15} - 1 = (x + 1)(x^2 + x + 1)(x^4 + x + 1)(x^4 + x^3 + 1)(x^4 + x^3 + x^2 + x + 1)$ over $\mathbb{F}_2$, so the length is $5$. Over $\mathbb{F}_3$, $x^8 - 1 = (x - 1)(x + 1)(x^2 + 1)(x^2 + x + 2)(x^2 + 2x + 2)$, so the length is $5$.
:::

::: solution exr:flen-lean
The exponent is $3$, since $2^3 = 8 = 0$.

```lean
example : IsNilpotent (2 : ZMod 8) := ⟨3, by decide⟩
```
:::
