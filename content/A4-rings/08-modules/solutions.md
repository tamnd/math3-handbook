---
title: Solutions
---

## Check yourself

::: answer chk:modh-modules
1. $\mathbb{Z}$ is not a module over $\mathbb{Q}$: the product $\tfrac12 \cdot 1 = \tfrac12$ does not lie in $\mathbb{Z}$. $\mathbb{Q}$ is a module over $\mathbb{Z}$, as every abelian group is (@prop:modh-abelian-z).
2. $4 \cdot 5 = 20 = 2$ and $(-2) \cdot 3 = -6 = 0$ in $\mathbb{Z}/6$.
3. $T(1, 2) = (2, 0)$ and $T^2(1, 2) = T(2, 0) = (0, 0)$. So $(x^2 + 3x + 1) \cdot (1, 2) = (0, 0) + (6, 0) + (1, 2) = (7, 2)$.
4. $n \mapsto n + 1$ is not a homomorphism, since it sends $0$ to $1$. $n \mapsto 3n$ is one.
:::

::: answer chk:modh-submodules
1. The first set is a submodule: if $a + b$ and $c + d$ are even, so is $r(a + b) + (c + d)$. The second is not: $(1, 0)$ and $(0, 1)$ lie in it, but their sum $(1, 1)$ does not.
2. The submodules are the $T$-invariant subspaces. An invariant line is spanned by an eigenvector, and the eigenvectors of $\operatorname{diag}(1, 2)$ are the nonzero multiples of $e_1$ and of $e_2$. So the submodules are $0$, $\mathbb{R}e_1$, $\mathbb{R}e_2$ and $\mathbb{R}^2$.
3. $\varphi(5, 7) = 15 - 7 = 8 = 2$ in $\mathbb{Z}/6$, and $\varphi(0, j) = -j$. So $(5, 7)$ lies in the class of $(0, 4)$.
:::

::: answer chk:modh-homomorphisms
1. There are $\gcd(12, 18) = 6$, by @prop:modh-hom-cyclic. Their values at $1$ are the multiples of $18/6 = 3$: $0, 3, 6, 9, 12, 15$.
2. $6x = 0$ in $\mathbb{Z}/9$ exactly when $3 \mid x$, so the kernel is $\{0, 3, 6\}$. The image is $\{0, 6, 3\}$, the same set. The cokernel is $(\mathbb{Z}/9)/\{0, 3, 6\} \cong \mathbb{Z}/3$.
3. $x \mapsto 2x$ is a homomorphism: its value at $1$ is $2$, and $3 \cdot 2 = 6 = 0$ in $\mathbb{Z}/6$. The map $x \mapsto x$ is not well defined: $3 = 0$ in $\mathbb{Z}/3$, but $3 \neq 0$ in $\mathbb{Z}/6$.
:::

::: answer chk:modh-direct-sums
1. $\mathbb{Z}/10 = \{0, 5\} \oplus \{0, 2, 4, 6, 8\}$. The two meet in $0$, and the sum has $2 \cdot 5 = 10$ elements.
2. Yes. The submodule $D = \mathbb{Z}(1, 1)$ has the complement $K = \mathbb{Z}(1, 0)$: $D \cap K = 0$, and $D + K$ contains $(1, 0)$ and $(1, 1) - (1, 0) = (0, 1)$.
3. No. In $\mathbb{Z}/4$ the element $1$ has order $4$. In $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ every element $y$ has $2y = 0$.
:::

::: answer chk:modh-free
1. The vectors $(1, 1)$ and $(1, -1)$ form a basis. Each $(a, b)$ with $a + b$ even is $s(1, 1) + t(1, -1)$ with $s = (a + b)/2$ and $t = (a - b)/2$, which are integers, and only in this way.
2. The first matrix has determinant $4 - 3 = 1$, so it is an automorphism of $\mathbb{Z}^2$ (@prop:modh-free-matrices). The second has determinant $2$, which is not a unit of $\mathbb{Z}$, so it is not: $(1, 0)$ is not in its image.
3. $\mathbb{Z}[x]$ is free, with basis $1, x, x^2, \dots$. $\mathbb{Z}[\tfrac12]$ is not free, by the proof of @prop:modh-q-not-free: two of its elements are always dependent, and for $q \neq 0$ in it, $q/2$ lies in it but not in $\mathbb{Z}q$ (@exr:modh-q-not-free).
:::

::: answer chk:modh-exact
1. Exact: $f$ is well defined since $3 \cdot 3 = 0$ in $\mathbb{Z}/9$, and injective since $3x = 0$ in $\mathbb{Z}/9$ only for $x = 0$ in $\mathbb{Z}/3$. The map $g$ is onto, and $\ker g = \{0, 3, 6\} = \operatorname{im} f$. It does not split: $\mathbb{Z}/9$ has an element of order $9$, and $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ has none.
2. Exact: $\operatorname{im} f = \{0, 3\} = \ker g$, $f$ is injective and $g$ is onto. It splits: $s(x) = 4x$ is a homomorphism $\mathbb{Z}/3 \to \mathbb{Z}/6$, since $3 \cdot 4 = 12 = 0$ in $\mathbb{Z}/6$, and $g(s(1)) = 4 = 1$ in $\mathbb{Z}/3$.
3. $s(t) = (t, 0, 0)$ has $\varphi(s(t)) = t$. The kernel has the basis $(1, -1, 0)$ and $(0, 1, -1)$: if $a + b + c = 0$, then $(a, b, c) = a(1, -1, 0) + (a + b)(0, 1, -1)$, and the two vectors are independent.
:::

::: answer chk:modh-torsion
1. An element $(x, a, b)$ is torsion exactly when $a = b = 0$. So the torsion submodule is $\mathbb{Z}/6 \oplus 0 \oplus 0$.
2. An integer kills $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ exactly when it is a multiple of $4$ and of $6$. So the annihilator is $12\mathbb{Z}$.
3. $T(1, 0) = (0, 0)$, so $x \in \operatorname{Ann}((1, 0))$, and no nonzero constant kills $(1, 0)$. So $\operatorname{Ann}((1, 0)) = (x)$. For $(0, 1)$: $T(0, 1) = (1, 0)$ and $T^2(0, 1) = 0$. A polynomial $c_0 + c_1 x + \dots$ kills $(0, 1)$ exactly when $c_0 (0, 1) + c_1 (1, 0) = 0$, that is $c_0 = c_1 = 0$. So $\operatorname{Ann}((0, 1)) = (x^2)$.
:::

::: answer chk:modh-presentations
1. The $3 \times 2$ matrix with columns $(4, 0, 0)$ and $(0, 6, 0)$: three generators, with $4e_1 = 0$ and $6e_2 = 0$, and no relation on $e_3$.
2. $\det A = 16 - 36 = -20$, so the module has $20$ elements.
3. The only row is $(4 \ \ 6)$. Steps 3 and 4 change it to $(6 \ \ 4)$, then $(4 \ \ 2)$, then $(2 \ \ 0)$. The pivot is $2$, and the module is $\mathbb{Z}/(4\mathbb{Z} + 6\mathbb{Z}) = \mathbb{Z}/2$.
:::

## Exercises

::: solution exr:modh-modules-or-not
1. Yes. $\mathbb{R}$ is a vector space over the subfield $\mathbb{Q}$, as in part 4 of @ex:modh-examples.
2. No. The product $\tfrac12 \cdot 1$ is not in $\mathbb{Z}$.
3. Yes. The product is well defined: if $a \equiv a'$ modulo $4$, then $ab \equiv a'b$ modulo $2$; if $b \equiv b'$ modulo $2$, then $ab \equiv ab'$ modulo $2$. The axioms hold since they hold in $\mathbb{Z}$. This is the module given by the ring homomorphism $\mathbb{Z}/4 \to \mathbb{Z}/2$.
4. No. The product is not well defined: $0 = 2$ in $\mathbb{Z}/2$, but $0 \cdot 1 = 0$ and $2 \cdot 1 = 2$ differ in $\mathbb{Z}/4$.
:::

::: solution exr:modh-submodules-z12
1. By @ex:modh-correspondence there are six, one for each divisor $d$ of $12$: the subgroups $d\mathbb{Z}/12\mathbb{Z}$ generated by $d$, with $12/d$ elements. They are $\{0\}$, $\{0, 6\}$, $\{0, 4, 8\}$, $\{0, 3, 6, 9\}$, $\{0, 2, 4, 6, 8, 10\}$ and $\mathbb{Z}/12$. The one generated by $d$ lies in the one generated by $d'$ exactly when $d' \mid d$, so the drawing is the lattice of the divisors of $12$, turned upside down.
2. The same six. The product by $r + 12\mathbb{Z}$ is the product by the integer $r$, so a subgroup is closed under the scalars of $\mathbb{Z}/12$ exactly when it is closed under those of $\mathbb{Z}$.
3. All six are cyclic: each is generated by $d$.
:::

::: solution exr:modh-is-hom
1. Yes: $2(a + a') - (b + b') = (2a - b) + (2a' - b')$ and $2(ra) - rb = r(2a - b)$.
2. No: $2 \cdot 1 = 2$ maps to $4$, but $2 \cdot 1^2 = 2$.
3. Yes: it is well defined, since $3 \mid 6$, and it preserves sums and multiples.
4. The map $v \mapsto -v$ is a homomorphism, since $T(-v) = -Tv$. The projection $P(a, b) = (a, 0)$ is not: $PT(1, 0) = P(0, 1) = (0, 0)$, but $TP(1, 0) = T(1, 0) = (0, 1)$. So $P(x \cdot v) \neq x \cdot P(v)$ for $v = (1, 0)$.
:::

::: solution exr:modh-presentation-z2-z
1. $\mathbb{Z}/2 \oplus \mathbb{Z}$: the column $\binom{2}{0}$. $\mathbb{Z}/4 \oplus \mathbb{Z}/6$: the matrix $\operatorname{diag}(4, 6)$. $\mathbb{Z}^3$: the zero column of length $3$, a relation that says nothing.
2. The determinant is $4 - 6 = -2$, so the module has two elements, by @prop:modh-quotient-order. It is $\mathbb{Z}/2$, the only group with two elements.
:::

::: solution exr:modh-hom-zm-zn
1. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/18) \cong \mathbb{Z}/6$, with values $0, 3, 6, 9, 12, 15$ at $1$, by @prop:modh-hom-cyclic. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/5, \mathbb{Z}/7) = 0$, since $\gcd(5, 7) = 1$: the only value at $1$ is $0$.
2. The first statement is @prop:modh-hom-from-r with $R = \mathbb{Z}$. For the second, a homomorphism $\varphi: \mathbb{Z}/n \to \mathbb{Z}$ has $n\varphi(1) = \varphi(n \cdot 1) = \varphi(0) = 0$ in $\mathbb{Z}$, so $\varphi(1) = 0$ and $\varphi = 0$.
3. Let $\varphi: \mathbb{Q} \to \mathbb{Z}$ be a homomorphism and $q \in \mathbb{Q}$. For every $n \geq 1$, $\varphi(q) = \varphi(n \cdot \tfrac{q}{n}) = n\varphi(\tfrac{q}{n})$, so $n$ divides $\varphi(q)$. The only integer that every $n \geq 1$ divides is $0$.
:::

::: solution exr:modh-ideal-free
1. For $a, b \in I$, $b \cdot a - a \cdot b = 0$. If $a$ and $b$ are not $0$, this is a relation with nonzero coefficients. If one of them is $0$, say $a$, then $1 \cdot a = 0$ is one.
2. If $I$ is free, a basis has at most one element by part 1, and it is not empty, since $I \neq 0$. So $I = Ra$ for the basis element $a$, and $I$ is principal. Conversely, if $I = Ra$ with $a \neq 0$, then $ra = 0$ gives $r = 0$, since $R$ is a domain. So $\{a\}$ is a basis.
3. By part 2 it suffices that $(2, x)$ is not principal. If $(2, x) = (f)$, then $f$ divides $2$, so $f = \pm 1$ or $\pm 2$. But $\pm 2$ does not divide $x$, and $1 \notin (2, x)$, since every element $2g + xh$ has an even constant term.
:::

::: solution exr:modh-q-not-free
1. Suppose $\mathbb{Q} = \mathbb{Z}q_1 + \dots + \mathbb{Z}q_k$ with $q_i = a_i / b_i$. Let $b = b_1 \cdots b_k$. Then every element of $\mathbb{Q}$ is an integer multiple of $1/b$. But $1/(2b)$ is not, since $1/(2b) = n/b$ gives $n = 1/2$.
2. $\mathbb{Z}[\tfrac12]$ is a submodule of $\mathbb{Q}$, and $\mathbb{Q}$ is torsion-free: $nq = 0$ with $n \neq 0$ gives $q = 0$. Any two of its elements are dependent, as in the proof of @prop:modh-q-not-free, so a basis would be a single element $q = a/2^k \neq 0$. But $q/2 = a/2^{k+1}$ lies in $\mathbb{Z}[\tfrac12]$ and not in $\mathbb{Z}q$.
:::

::: solution exr:modh-torsion-quotient
Write $f_1 = (1, 2)$ and $f_2 = (0, 1)$. They form a basis of $\mathbb{Z}^2$, since $(a, b) = af_1 + (b - 2a)f_2$, and $(2, 4) = 2f_1$.

1. $2(1, 2) = (2, 4)$ lies in $\mathbb{Z}(2, 4)$, so the class of $f_1$ is killed by $2$. It is not $0$, since $(1, 2)$ is not an integer multiple of $(2, 4)$.
2. Let $n(a, b) \in \mathbb{Z}(2, 4)$ with $n \neq 0$. In the basis $f_1, f_2$ the right side has no $f_2$ part, so $n(b - 2a) = 0$, and $b = 2a$. So the torsion classes are the classes of $af_1$, which are $0$ and the class of $f_1$. Then $M_{\mathrm{tors}} \cong \mathbb{Z}/2$, and $M/M_{\mathrm{tors}} = \mathbb{Z}^2 / \mathbb{Z}f_1 \cong \mathbb{Z}$, by $(a, b) \mapsto b - 2a$.
3. The automorphism $(a, b) \mapsto (a, b - 2a)$ of $\mathbb{Z}^2$ sends $f_1$ to $e_1$ and $(2, 4)$ to $(2, 0)$. So $M \cong \mathbb{Z}^2/\mathbb{Z}(2, 0) \cong \mathbb{Z}/2 \oplus \mathbb{Z}$.
:::

::: solution exr:modh-invariant-subspaces
1. A submodule $W$ of $V_T$ is closed under sums and under the constants, so it is a subspace. It is closed under $x$, so $T(W) \subseteq W$. Conversely, an invariant subspace is closed under each power $T^i$, and so under each $f(T) = \sum c_i T^i$.
2. For $\operatorname{diag}(1, 2)$: $0$, $\mathbb{R}e_1$, $\mathbb{R}e_2$ and $\mathbb{R}^2$, as in @chk:modh-submodules. For $T(a, b) = (b, 0)$: an invariant line is spanned by an eigenvector. From $(b, 0) = \lambda(a, b)$ we get $\lambda b = 0$ and $b = \lambda a$, so $b = 0$. The submodules are $0$, $\mathbb{R}e_1$ and $\mathbb{R}^2$.
3. For $v \neq 0$, the vectors $v$ and $Tv$ are independent, since $Tv$ is $v$ turned through a right angle. So $\mathbb{R}[x]v \supseteq \mathbb{R}v + \mathbb{R}Tv = \mathbb{R}^2$, and $v$ generates. The annihilator of $v$ contains $x^2 + 1$. No nonzero polynomial of degree at most $1$ kills $v$, since $c_0 v + c_1 Tv = 0$ forces $c_0 = c_1 = 0$. So $\operatorname{Ann}(v) = (x^2 + 1)$: it is $(g)$ for the monic $g$ of least degree in it, and $g = x^2 + 1$. By @prop:modh-cyclic, $V_T \cong \mathbb{R}[x]/(x^2 + 1)$.
:::

::: solution exr:modh-cokernel
For $A$: $A(u, v) = (u + 2v)(2, 1)$. The kernel is $\mathbb{Z}(2, -1)$, the image is $\mathbb{Z}(2, 1)$. The map $\psi(a, b) = a - 2b$ from $\mathbb{Z}^2$ onto $\mathbb{Z}$ has kernel $\mathbb{Z}(2, 1)$, so the cokernel is $\cong \mathbb{Z}$.

For $B$: the kernel is $0$, the image is $2\mathbb{Z} \oplus 4\mathbb{Z}$, and the cokernel is $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

::: solution exr:modh-isomorphism-proof
1. Let $K = \ker\varphi$. If $m + K = m' + K$, then $m - m' \in K$, so $\varphi(m) = \varphi(m')$, and $\bar\varphi$ is well defined. It is a homomorphism: $\bar\varphi(r(m + K) + (m' + K)) = \varphi(rm + m') = r\varphi(m) + \varphi(m')$. If $\bar\varphi(m + K) = 0$, then $m \in K$, and $m + K$ is the zero of $M/K$. So $\bar\varphi$ is injective. Its image is $\operatorname{im}\varphi$.
2. With $A = 4\mathbb{Z}$ and $B = 6\mathbb{Z}$: $A + B = 2\mathbb{Z}$ and $A \cap B = 12\mathbb{Z}$. So $(4\mathbb{Z} + 6\mathbb{Z})/6\mathbb{Z} \cong 4\mathbb{Z}/12\mathbb{Z}$, which is cyclic of order $3$, generated by $4$.
3. Let $p: M \to N$ be a homomorphism with $p(n) = n$ on $N$ (@prop:modh-summand). Its restriction to $L$ is a homomorphism $L \to N$ that fixes $N$, so $N$ is a direct summand of $L$. The converse is false: $N = L = 2\mathbb{Z}$ is a direct summand of $L$, but not of $M = \mathbb{Z}$ (@ex:modh-not-summand).
:::

::: solution exr:modh-rank-proof
1. Let $\varphi: R^m \to R^n$ be onto, and $\mathfrak{m}$ a maximal ideal, with $k = R/\mathfrak{m}$. As in the proof of @thm:modh-rank, $\varphi$ induces a $k$-linear map $k^m \cong R^m/\mathfrak{m}R^m \to R^n/\mathfrak{m}R^n \cong k^n$. It is onto, since $\varphi$ is. A linear map onto $k^n$ has rank $n$, and its rank is at most $m$. So $m \geq n$.
2. If a free module of rank $n$ is spanned by $m$ elements, then @prop:modh-quotient-of-free gives a map $R^m \to R^n$ that is onto. So $m \geq n$.
3. The proof needs a maximal ideal, and the zero ring has none: its only ideal is the whole ring. Over the zero ring every module is $0$, so $R^m \cong R^n$ for all $m$ and $n$.
:::

::: solution exr:modh-splitting-lemma
Put $k(m) = (r(m), g(m))$. It is a homomorphism $M \to N \oplus P$.

It is injective. If $r(m) = 0$ and $g(m) = 0$, then $m = f(n)$ for some $n$, by exactness at $M$. Then $n = rf(n) = r(m) = 0$, so $m = 0$.

It is onto. Given $(n, p)$, choose $m_0$ with $g(m_0) = p$, and put $m = m_0 + f(n - r(m_0))$. Then $g(m) = p$, since $gf = 0$, and $r(m) = r(m_0) + n - r(m_0) = n$.

Let $h = k^{-1}$. Since $k(f(n)) = (rf(n), gf(n)) = (n, 0)$, we get $h(n, 0) = f(n)$. The second entry of $k(h(n, p)) = (n, p)$ is $g(h(n, p))$, so $g(h(n, p)) = p$.
:::

::: solution exr:modh-not-finitely-generated
1. Suppose $I = (f_1, \dots, f_k)$. The $f_i$ use only finitely many variables, say among $x_1, \dots, x_N$. Then $x_{N+1} = \sum_i g_i f_i$ for some $g_i \in R$. Apply the ring homomorphism $R \to R$ that sends $x_1, \dots, x_N$ to $0$ and fixes the other variables. Each $f_i$ lies in $I$, so its constant term is $0$, and it is sent to $0$. The left side $x_{N+1}$ is fixed. So $x_{N+1} = 0$, which is false.
2. The module $R$ is generated by $1$, and its submodule $I$ is not finitely generated.
3. The kernel of $R \to R/I$, $r \mapsto r(1 + I)$, is $I$. A presentation matrix for this generator would have finitely many columns that span $I$, which part 1 rules out.
:::

::: solution exr:modh-noether
A solution names the section of [@noether1927] where the isomorphism theorems appear, and lists what they assume there. The list has a module, a set of operators that act on it, submodules that the operators map into themselves, and maps that respect the sum and the operators. It then sets these beside the hypotheses of @thm:modh-isomorphism-theorems, and says which of them the paper does not need, for example a commutative ring of scalars. In our words the first theorem reads as follows. If $\varphi$ is a homomorphism of $M$ onto $N$, then $N$ is isomorphic to the quotient of $M$ by the submodule of the elements that $\varphi$ sends to $0$. The point of the exercise is that the paper proves the theorems once, for modules, and then uses them for ideals.
:::

::: solution exr:modh-projective
1. This is @prop:modh-free-splits.
2. Let $P$ be projective. By @prop:modh-quotient-of-free there is an onto map $\pi: F \to P$ with $F$ free. The sequence $0 \to \ker\pi \to F \to P \to 0$ splits, so $F \cong \ker\pi \oplus P$ by @thm:modh-split, and $P$ is a direct summand of $F$. Conversely, let $F = P \oplus Q$ be free, and let $0 \to N \to M \xrightarrow{g} P \to 0$ be exact. The map $g'(m, q) = (g(m), q)$ from $M \oplus Q$ onto $P \oplus Q = F$ splits by part 1: there is $s'$ with $g's' = \mathrm{id}$. Write $s'(p, 0) = (m, q)$. Then $(g(m), q) = (p, 0)$, so $s(p) = m$ defines a homomorphism $s: P \to M$ with $gs = \mathrm{id}_P$.
3. Over $\mathbb{Z}$, the sequence $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ does not split (@ex:modh-split), so $\mathbb{Z}/n$ is not projective. Over $\mathbb{Z}/n$, the module $\mathbb{Z}/n$ is free, with basis $1$, so it is projective. In $\mathbb{Z}/6 = \{0, 3\} \oplus \{0, 2, 4\}$ (@ex:modh-z6) both parts are $\mathbb{Z}/6$-submodules. So $\{0, 2, 4\}$ is a direct summand of the free $\mathbb{Z}/6$-module $\mathbb{Z}/6$, and it is projective by part 2. It is not free, by part 4 of @ex:modh-free.
:::

::: solution exr:modh-zmodule-compute
1. `Order` returns $20$ for the first matrix, since its determinant is $-20$. The second matrix has rank $1$: its second row is $\tfrac32$ times the first, so the second row of the echelon form has no pivot and the module is infinite. The third matrix has determinant $-3$, and the order is $3$.
2. The echelon form is $H = \begin{pmatrix} 2 & 0 \\ -2 & 10 \end{pmatrix}$, so `Elements` lists the $20$ vectors $(v_1, v_2)$ with $0 \leq v_1 \leq 1$ and $0 \leq v_2 \leq 9$. The class of $e_1$ has order $10$. A multiple $te_1$ lies in the span only if $t = 2s$ is even. Then $(2s, 0) - s(2, -2) = (0, 2s)$ must lie in $\mathbb{Z}(0, 10)$, so $5 \mid s$. So no element has order $20$, and the module is not cyclic. Chapter 9 shows that it is $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
3. A run with $10^5$ matrices for each $N$ gave these fractions. For $N = 5$: $0.0408$ of the modules were $0$ and $0.0559$ were infinite. For $N = 20$: $0.0029$ and $0.0059$. For $N = 100$: $0.0001$ and $0.0005$. Both fractions fall fast as $N$ grows, since the determinant spreads over more values. So a random integer matrix almost always presents a finite module with more than one element.
:::
