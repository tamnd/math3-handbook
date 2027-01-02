---
title: Identities
---

An identity of an algebra is a noncommutative polynomial whose value is $0$ at all elements. We pass from any identity to a multilinear one, and we find the first algebras with and without identities.

## Polynomials and their values

In this chapter $k$ is a field. A $k$-algebra is a ring $A$ with a ring homomorphism from $k$ into the center of $A$. We write $\lambda a$ for the product of the image of $\lambda$ with $a$. @sec:plyi-nil, @sec:plyi-kurosh and @exr:plyi-square-zero also use algebras that may have no $1$. A $k$-algebra without $1$ is a $k$-vector space with an associative product that is $k$-bilinear. Each of these places says that the algebra may have no $1$.

Let $X = \{x_1, x_2, \dots\}$ be a countable set of variables. The [[free-algebra|free algebra]] $k\langle X \rangle$ has the words in the letters $x_i$ as a basis (A6, @def:talg-free-algebra). The words are the monomials, the empty word is $1$, and each polynomial $f \in k\langle X \rangle$ uses finitely many variables. The degree of $f \neq 0$ is the largest length of a word with a nonzero coefficient in $f$. The coefficient of the empty word is the constant term of $f$.

Let $f \in k\langle x_1, \dots, x_n \rangle$ and $a_1, \dots, a_n \in A$. The value $f(a_1, \dots, a_n)$ comes from $f$ when we replace each letter $x_i$ by $a_i$ and the empty word by $1$. If $A$ has no $1$, we take values only of polynomials with constant term $0$. Words multiply by writing one after the other, so the value of a sum or a product of two polynomials is the sum or the product of the values.

::: definition def:plyi-identity (Polynomial identity, PI-algebra) {lean="none: Mathlib has FreeAlgebra.lift for values but no polynomial identities"}
Let $A$ be a $k$-algebra. A **polynomial identity** of $A$ is a polynomial $f \in k\langle X \rangle$ with $f \neq 0$ such that $f(a_1, \dots, a_n) = 0$ for all $a_1, \dots, a_n \in A$. If $A$ has no $1$, we ask also that the constant term of $f$ is $0$. We then say that $A$ satisfies $f$. A **PI-algebra** is a $k$-algebra that satisfies some polynomial identity.
:::

The coefficients of an identity lie in $k$. We often say "identity" for "polynomial identity".

The zero ring satisfies every polynomial, also the constant $1$. Let $A \neq 0$ have a $1$. The homomorphism $k \to A$ is injective, since its kernel is an ideal of the field $k$ that does not contain $1$. The value of $f$ at $a_1 = \dots = a_n = 0$ is its constant term times $1$. So an identity of $A$ has constant term $0$, and its degree is at least $1$. For an algebra without $1$ we asked for constant term $0$ in the definition. So in both cases an identity of a nonzero algebra has degree at least $1$. Where the degree matters, we take $A \neq 0$.

::: example ex:plyi-first-identities (First identities)
Every commutative $k$-algebra satisfies $x_1 x_2 - x_2 x_1$. For every commutative $k$-algebra $C$, the algebra $M_2(C)$ satisfies $(x_1 x_2 - x_2 x_1)^2 x_3 - x_3 (x_1 x_2 - x_2 x_1)^2$, by @eq:plyi-wagner. A $k$-algebra $N$ without $1$ in which $a^2 = 0$ for all $a$ satisfies $x_1^2$.
:::

## Multilinear identities

A polynomial $f \in k\langle x_1, \dots, x_m \rangle$ is multilinear of degree $m$ when
$$ f = \sum_{\sigma \in S_m} \alpha_\sigma \, x_{\sigma(1)} x_{\sigma(2)} \cdots x_{\sigma(m)} \qquad (\alpha_\sigma \in k) . $$ {#eq:plyi-multilinear}
So each word of $f$ has each of $x_1, \dots, x_m$ exactly once. The value of a multilinear polynomial is $k$-linear in each argument. So if a set $B$ spans $A$ over $k$, a multilinear $f$ vanishes on $A$ as soon as $f(b_1, \dots, b_m) = 0$ for all $b_1, \dots, b_m \in B$. This remark makes multilinear identities easy to check.

For a variable $v$ and a polynomial $f$, let $\deg_v f$ be the largest number of times that $v$ occurs in a word of $f$.

::: proposition prop:plyi-linearization (Linearization) {lean="none: Mathlib has no polynomial identities"}
Let $A$ be a nonzero $k$-algebra, with or without $1$, that satisfies an identity of degree $d$. Then for some $m$ with $1 \leq m \leq d$, the algebra $A$ satisfies a multilinear identity of degree $m$ of the form
$$ x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} . $$
:::

::: proof
Let $f \in k\langle x_1, \dots, x_n \rangle$ be an identity of $A$ of degree $d$. Its constant term is $0$, since $A \neq 0$.

*The step.* Suppose that some variable has degree at least $2$ in $f$; rename it $x = x_1$. Let $y = x_{n+1}$ be a new variable, and put
$$ g = f(x + y, x_2, \dots, x_n) - f(x, x_2, \dots, x_n) - f(y, x_2, \dots, x_n) . $$
For all $a, b, a_2, \dots, a_n \in A$ the value of $g$ at $(a, a_2, \dots, a_n, b)$ is $f(a + b, \dots) - f(a, \dots) - f(b, \dots) = 0$. The constant term of $g$ is $0$. We show that $g \neq 0$.

Expand $f(x + y, x_2, \dots)$. A word $N$ of $f$ in which $x$ occurs $e$ times gives $2^e$ words: at each place of $x$ we choose $x$ or $y$. The choice "all $x$" gives the words of $f(x, \dots)$, and the choice "all $y$" gives those of $f(y, \dots)$. So $g = \sum_N c_N \sum_S N_S$. Here $c_N$ is the coefficient of $N$ in $f$. The set $S$ runs over the sets of places of $x$ in $N$, other than the empty set and the set of all places. The word $N_S$ is $N$ with $y$ at the places in $S$.

Let $M$ be a word of $f$ with coefficient $c \neq 0$ in which $x$ occurs $e \geq 2$ times. Let $M'$ be $M$ with its first $x$ replaced by $y$. This is $M_S$ for $S = \{\text{first place}\}$, which is allowed since $e \geq 2$. Conversely, let $N_S = M'$. No word of $f$ contains $y$, so $N$ is $M'$ with $x$ in place of $y$, that is, $N = M$, and $S$ is the set of places of $y$ in $M'$. So $M'$ arises once, and its coefficient in $g$ is $c \neq 0$. So $g$ is an identity of $A$.

*The steps end.* Each word $N_S$ has the length of $N$, so $\deg g \leq \deg f$. In $N_S$ the letter $x$ occurs $e - \lvert S \rvert$ times and $y$ occurs $\lvert S \rvert$ times, both at most $e - 1$. So $\deg_x g$ and $\deg_y g$ are at most $\deg_x f - 1$, and $\deg_v g \leq \deg_v f$ for the other variables $v$. Let $\mu(f)$ be the sum of $3^{\deg_v f}$ over the variables $v$ with $\deg_v f \geq 2$. If $e_1 = \deg_x f$, the step replaces the term $3^{e_1}$ of $\mu$ by at most $2 \cdot 3^{e_1 - 1} < 3^{e_1}$. So $\mu(g) < \mu(f)$. A sequence of nonnegative integers that falls at each step is finite. So after finitely many steps we reach an identity $f$ of degree at most $d$ with constant term $0$, in which each variable occurs at most once in each word.

*The last step.* Choose a word $M$ of $f$ with as few variables as possible, and let $x_{i_1}, \dots, x_{i_m}$ be its variables. Then $m \geq 1$, since the constant term is $0$, and $m \leq d$. Set the other variables to $0$; this is allowed with or without $1$. The words that survive use only $x_{i_1}, \dots, x_{i_m}$, each at most once. By the choice of $M$ each of them uses at least $m$ variables, so it uses each of them exactly once. So we get a multilinear identity of degree $m$, and it is not $0$, because $M$ survives. Rename the variables so that $M = x_1 x_2 \cdots x_m$, and divide by the coefficient of $M$.
:::

::: example ex:plyi-linearize-square (Linearizing a square)
Let $N$ be a $k$-algebra without $1$ with $a^2 = 0$ for all $a \in N$. The identity $x^2$ has degree $2$ in $x$. One step gives
$$ (x + y)^2 - x^2 - y^2 = xy + yx . $$
So $ab = -ba$ for all $a, b \in N$. This holds in every characteristic, also in characteristic $2$, where it says $ab = ba$.
:::

## Extension of scalars

A multilinear identity survives when we enlarge the field of scalars. Let $F$ be a subfield of the center of $A$. Then $A$ is an $F$-algebra, and for a commutative $F$-algebra $C$ the tensor product $A \otimes_F C$ is an $F$-algebra with $(a \otimes c)(a' \otimes c') = aa' \otimes cc'$ (A6, @thm:tnsm-algebra).

::: proposition prop:plyi-extension (Extension of scalars) {lean="none: Mathlib has Algebra.TensorProduct.tmul_mul_tmul but no polynomial identities"}
Let $A$ be a $k$-algebra with $1$ and $f \in k\langle x_1, \dots, x_m \rangle$ a multilinear identity of $A$.

1. For each commutative $k$-algebra $C$, the algebra $A \otimes_k C$ satisfies $f$.
2. Let $F$ be a subfield of the center of $A$ that contains the image of $k$, and let $C$ be a commutative $F$-algebra. Then $A \otimes_F C$ satisfies $f$.
:::

::: proof
If $A = 0$, then $A \otimes_F C = 0$. Let $A \neq 0$. Then $k$ maps injectively onto a subfield of the center, and part 1 is part 2 for this subfield. We prove part 2. The scalar $\lambda \in k$ acts on $A \otimes_F C$ by $\lambda (a \otimes c) = (\lambda a) \otimes c$. The pure tensors $a \otimes c$ span $A \otimes_F C$ over $k$. So by multilinearity it is enough to take the arguments $a_i \otimes c_i$. Since $C$ is commutative,
$$ (a_{\sigma(1)} \otimes c_{\sigma(1)}) \cdots (a_{\sigma(m)} \otimes c_{\sigma(m)}) = a_{\sigma(1)} \cdots a_{\sigma(m)} \otimes c_1 c_2 \cdots c_m . $$
With the coefficients $\alpha_\sigma$ of @eq:plyi-multilinear we get $f(a_1 \otimes c_1, \dots, a_m \otimes c_m) = f(a_1, \dots, a_m) \otimes c_1 \cdots c_m = 0$.
:::

::: example ex:plyi-lost-identity (An identity that is lost)
Let $\mathbb{F}_4 = \mathbb{F}_2[\omega]$ with $\omega^2 = \omega + 1$ be the field with four elements. The field $\mathbb{F}_2$ satisfies $x^2 - x$, since $0^2 = 0$ and $1^2 = 1$. But $\mathbb{F}_2 \otimes_{\mathbb{F}_2} \mathbb{F}_4 \cong \mathbb{F}_4$, and $\omega^2 - \omega = 1 \neq 0$. So the multilinear hypothesis in @prop:plyi-extension cannot be dropped. One step of linearization turns $x^2 - x$ into $xy + yx$, and $\mathbb{F}_4$ satisfies it, since $2ab = 0$.
:::

## Standard polynomials

::: definition def:plyi-standard (Standard polynomial) {lean="none: Mathlib has no standard polynomials"}
For $m \geq 1$ the standard polynomial of degree $m$ is
$$ s_m = \sum_{\sigma \in S_m} \operatorname{sgn}(\sigma) \, x_{\sigma(1)} x_{\sigma(2)} \cdots x_{\sigma(m)} . $$
If $A$ satisfies $s_m$, we say that $A$ satisfies the **standard identity** of degree $m$.
:::

The words of $s_m$ are distinct and their coefficients are $\pm 1$, so $s_m \neq 0$. For example $s_1 = x_1$, $s_2 = x_1 x_2 - x_2 x_1$ and
$$ s_3 = x_1 x_2 x_3 - x_1 x_3 x_2 - x_2 x_1 x_3 + x_2 x_3 x_1 + x_3 x_1 x_2 - x_3 x_2 x_1 . $$

::: proposition prop:plyi-standard (First properties) {lean="none: Mathlib has no standard polynomials"}
Let $m \geq 1$, and let $A$ and $B$ be $k$-algebras with $1$.

1. The polynomial $s_m$ is multilinear. For $a_1, \dots, a_m \in A$ with $a_i = a_j$ for some $i \neq j$, we have $s_m(a_1, \dots, a_m) = 0$.
2. If $\dim_k A < m$, then $A$ satisfies $s_m$.
3. Every commutative $k$-algebra satisfies $s_2$.
4. If $A$ satisfies $f$, then every subalgebra and every quotient of $A$ satisfies $f$. If every algebra $A_i$ of a family satisfies $f$, then so does the product $\prod_i A_i$.
5. If $A$ satisfies $f$ and $B$ satisfies $g$, then $fg \neq 0$, and $A \times B$ satisfies $fg$.
:::

::: proof
1. Each word of $s_m$ has each variable once. Let $a_i = a_j$ with $i \neq j$, and let $\tau$ be the transposition of $i$ and $j$. The map $\sigma \mapsto \tau \sigma$ pairs the permutations, and no $\sigma$ is paired with itself. Since $a_{\tau(l)} = a_l$ for all $l$, the words of $\sigma$ and $\tau \sigma$ have the same value $a_{\sigma(1)} \cdots a_{\sigma(m)}$, and their signs are opposite. So the terms cancel in pairs. We did not divide by $2$, so this holds in characteristic $2$ too.

2. Let $b_1, \dots, b_n$ be a basis of $A$ with $n < m$. By multilinearity it is enough to show $s_m(b_{j_1}, \dots, b_{j_m}) = 0$. Since $n < m$, two of the indices $j_1, \dots, j_m$ agree, and part 1 gives $0$.

3. This is $s_2(a, b) = ab - ba = 0$.

4. The values of $f$ on a subalgebra are values on $A$, so they are $0$. For an ideal $I$, the value of $f$ at the classes $a_i + I$ is the class of $f(a_1, \dots, a_n)$, which is $0$. In a product the value of $f$ is computed in each factor, so it is $0$.

5. Let $d = \deg f$ and $e = \deg g$, and choose words $w$ of length $d$ in $f$ and $w'$ of length $e$ in $g$, with nonzero coefficients $c$ and $c'$. The coefficient of $ww'$ in $fg$ is the sum of the products of the coefficients of all pairs of words $u$ of $f$ and $u'$ of $g$ with $uu' = ww'$. Since $\lvert u \rvert \leq d$ and $\lvert u' \rvert \leq e$, such a pair has $\lvert u \rvert = d$, so $u = w$ and $u' = w'$. So the coefficient is $cc' \neq 0$, and $fg \neq 0$. In $A \times B$ the value of $fg$ at $(a_i, b_i)$ is $(f(a) g(a), f(b) g(b)) = (0 \cdot g(a), f(b) \cdot 0) = 0$.
:::

The quaternions $\mathbb{H}$ have dimension $4$ over $\mathbb{R}$, so they satisfy $s_5$. Every finite-dimensional algebra is a PI-algebra by part 2. The algebra $M_n(C)$ over a commutative $k$-algebra $C$ of infinite dimension is a PI-algebra too, by @thm:plyi-amitsur-levitzki.

## The exterior algebra

::: example ex:plyi-exterior (The exterior algebra)
Let $V$ be a $k$-space with basis $e_1, e_2, \dots$, finite or infinite, and $E = \Lambda(V)$ its [[exterior-algebra|exterior algebra]] (A6, @def:talg-exterior-algebra). For a finite set $S = \{s_1 < \dots < s_r\}$ of indices we write $e_S = e_{s_1} \cdots e_{s_r}$, with the product of $E$. Let $E_0$ be the span of the $e_S$ with $\lvert S \rvert$ even and $E_1$ the span of those with $\lvert S \rvert$ odd.

The words in the $e_i$ span $E$. In $E$ we have $e_i e_i = 0$, and by @eq:talg-anticommute each swap of two neighbors $e_i e_j$ changes the sign. So the $e_S$ span $E$, and $e_S e_T$ is $0$ or $\pm e_{S \cup T}$. In particular $E_1 E_1 \subseteq E_0$. To move $e_T$ past $e_S$ we make $\lvert S \rvert \lvert T \rvert$ swaps, so $e_S e_T = (-1)^{\lvert S \rvert \lvert T \rvert} e_T e_S$. So every element of $E_0$ commutes with every element of $E$, and $uv = -vu$ for $u, v \in E_1$. Write $a = a_0 + a_1$ and $b = b_0 + b_1$ with $a_0, b_0 \in E_0$ and $a_1, b_1 \in E_1$. Then
$$ ab - ba = a_1 b_1 - b_1 a_1 = 2 a_1 b_1 \in E_0 . $$
So $ab - ba$ is central, and $E$ satisfies the identity $(x_1 x_2 - x_2 x_1) x_3 - x_3 (x_1 x_2 - x_2 x_1)$ of degree $3$.

If $k$ has characteristic $2$, then $ab - ba = 2 a_1 b_1 = 0$, and $E$ is commutative. If $k$ has characteristic $0$ and $V$ has infinite dimension, then $E$ satisfies no standard polynomial (@exr:plyi-exterior-infinite). So a PI-algebra need not satisfy any $s_m$.
:::

## Algebras with no identity

::: proposition prop:plyi-no-identity (Algebras without identities) {lean="none: Mathlib has no polynomial identities"}
1. For every field $k$, the free algebra $k\langle x, y \rangle$ satisfies no polynomial identity.
2. If $k$ has characteristic $0$, the Weyl algebra $A_1(k)$ satisfies no polynomial identity.
:::

::: proof
1. Let $f \in k\langle x_1, \dots, x_n \rangle$ be nonzero, and put $z_i = x^i y$ for $i = 1, \dots, n$. A word $x_{i_1} \cdots x_{i_r}$ has the value $x^{i_1} y x^{i_2} y \cdots x^{i_r} y$ at $(z_1, \dots, z_n)$. This word in $x$ and $y$ gives back $i_1, \dots, i_r$: they are the numbers of letters $x$ before each $y$. So distinct words of $f$ have distinct values, and these values are basis words of $k\langle x, y \rangle$. Hence $f(z_1, \dots, z_n)$ has the same nonzero coefficients as $f$, and it is not $0$.

2. Suppose that $A_1(k)$ satisfies an identity. It is not $0$, so by @prop:plyi-linearization it satisfies a multilinear identity $h = \sum_\sigma \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(m)}$ with $\alpha_{\mathrm{id}} = 1$. Let $\theta : A_1(k) \to \operatorname{End}_k(k[x])$ be the homomorphism before @prop:weya-operators, which sends $x$ to the multiplication by $x$ and $\partial$ to $\frac{d}{dx}$. We use only that $\theta$ is a homomorphism.

Put $E = x \partial$. Then $\theta(E)(x^j) = x \cdot j x^{j - 1} = j x^j$ for all $j \geq 0$, so $\theta(p(E))(x^j) = p(j) x^j$ for every $p \in k[t]$. For $i = 1, \dots, m$ let
$$ p_i(t) = \prod_{l} \frac{t - l}{(m + 1 - i) - l} , $$
where $l$ runs over $\{1, \dots, m\}$ without $m + 1 - i$. The denominators are nonzero integers of absolute value less than $m$, and they are not $0$ in $k$, since $k$ has characteristic $0$. So $p_i(m + 1 - i) = 1$, and $p_i(l) = 0$ for the other $l \in \{1, \dots, m\}$.

Let $u_i = p_i(E) x$. Then $\theta(u_i)(x^j) = p_i(j + 1) x^{j + 1}$. For $\sigma \in S_m$, apply $\theta(u_{\sigma(1)} \cdots u_{\sigma(m)})$ to the polynomial $1$. The factor $u_{\sigma(m)}$ acts first, and $u_{\sigma(t)}$ acts on $x^{m - t}$. So
$$ \theta(u_{\sigma(1)} \cdots u_{\sigma(m)})(1) = \prod_{t=1}^{m} p_{\sigma(t)}(m + 1 - t) \; x^m . $$
The factor with index $t$ is $1$ if $\sigma(t) = t$ and $0$ otherwise. So the product is $x^m$ for $\sigma = \mathrm{id}$ and $0$ for every other $\sigma$. Hence $\theta(h(u_1, \dots, u_m))(1) = \alpha_{\mathrm{id}} x^m = x^m \neq 0$. So $h(u_1, \dots, u_m) \neq 0$, a contradiction.
:::

Characteristic $0$ was used only to make $1, \dots, m$ distinct in $k$. In characteristic $p$ the algebra $A_1(k)$ satisfies $s_{2p}$ (@exr:plyi-weyl-char-p). With part 4 of @prop:plyi-standard, part 1 shows more: an algebra that contains a free algebra on two letters satisfies no identity. By Jategaonkar's dichotomy (@thm:oreq-jategaonkar), this holds for every domain $R$ over $k$ with nonzero elements $a, b$ such that $Ra \cap Rb = 0$ (@exr:plyi-domain-ore).

::: check chk:plyi-identities

1. Is $x_1 x_2 + x_2 x_1$ an identity of $\mathbb{F}_2$? Is $x_1^2$ an identity of a nonzero algebra with $1$?
2. Carry out one step of linearization for $f = x_1^2 x_2$. Which words does $g$ have?
3. Show that every $k$-algebra of dimension $2$ with $1$ is commutative. Use the basis $1, a$.
:::
