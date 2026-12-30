---
title: Prime ideals and prime rings
---

A prime ideal of a noncommutative ring is tested with ideals, not with elements. An equivalent test uses elements with a free middle factor.

In this chapter every ring has a unit element $1$, and an ideal is a two-sided ideal unless we say "left ideal" or "right ideal". For $a, b \in R$ we write $aRb$ for the set of all $arb$ with $r \in R$, and $RaR$ for the ideal that $a$ generates, the set of finite sums $\sum x_i a y_i$. The product $IJ$ of ideals is as in @sec:prsr-opening; the same definition gives $IJ$ for left ideals and for right ideals.

::: definition def:prsr-prime (Prime ideal, prime ring) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring. A **prime ideal of a ring** $R$ is an ideal $P \neq R$ such that for all ideals $I$ and $J$ of $R$
$$ IJ \subseteq P \implies I \subseteq P \text{ or } J \subseteq P . $$
The ring $R$ is a **prime ring** when $0$ is a prime ideal of $R$.
:::

The condition $P \neq R$ is part of the definition. So the zero ring has no prime ideal, and it is not a prime ring.

::: proposition prop:prsr-elements (The element form) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $P \neq R$ be an ideal of a ring $R$. The following are equivalent.

1. $P$ is prime.
2. For all $a, b \in R$, if $aRb \subseteq P$, then $a \in P$ or $b \in P$.
3. For all left ideals $I$ and $J$, if $IJ \subseteq P$, then $I \subseteq P$ or $J \subseteq P$.
4. For all right ideals $I$ and $J$, if $IJ \subseteq P$, then $I \subseteq P$ or $J \subseteq P$.

Moreover $P$ is prime exactly when $R/P$ is a prime ring.
:::

::: proof
1 gives 2. Let $aRb \subseteq P$. The ideal $(RaR)(RbR)$ is spanned by the products $x a y z b w$ with $x, y, z, w \in R$. Each of them is $x (a (yz) b) w$, which lies in $P$, since $P$ is an ideal. So $(RaR)(RbR) \subseteq P$. By 1, $RaR \subseteq P$ or $RbR \subseteq P$, and so $a \in P$ or $b \in P$.

2 gives 3. Let $IJ \subseteq P$ with $I \not\subseteq P$, and pick $a \in I$ with $a \notin P$. Let $b \in J$. For every $r \in R$ we have $rb \in J$, since $J$ is a left ideal. So $arb = a(rb) \in IJ \subseteq P$. Thus $aRb \subseteq P$, and 2 gives $b \in P$. So $J \subseteq P$.

2 gives 4 in the same way. Now $a \in I$ and $ar \in I$, since $I$ is a right ideal, so $arb = (ar)b \in IJ$.

3 gives 1, and 4 gives 1, since an ideal is both a left ideal and a right ideal.

For the last claim, write $\bar x$ for the image of $x$ in $\bar R = R/P$. Then $\bar a \bar R \bar b = 0$ exactly when $aRb \subseteq P$, and $\bar a = 0$ exactly when $a \in P$. Also $\bar R \neq 0$, since $P \neq R$. So condition 2 for $P$ is condition 2 for the zero ideal of $\bar R$.
:::

For a prime ring the element form says: $R \neq 0$, and if $aRb = 0$, then $a = 0$ or $b = 0$.

::: proposition prop:prsr-first-examples (First prime rings) {lean="none: Mathlib has no prime rings that do not commute"}
Let $R$ be a ring.

1. If $R$ is a domain, then $R$ is prime.
2. If $R$ is simple, then $R$ is prime.
3. For $n \geq 1$, the ring $M_n(R)$ is prime exactly when $R$ is prime.
4. If $R$ is commutative, then an ideal $P$ is prime in the sense of @def:prsr-prime exactly when it is prime in the sense of A4, @def:rquo-prime-ideal.
:::

::: proof
1. A domain is not $0$. If $aRb = 0$, then $ab = a \cdot 1 \cdot b = 0$, so $a = 0$ or $b = 0$.

2. A [[simple-ring]] is not $0$, and its ideals are $0$ and $R$. Let $I$ and $J$ be nonzero ideals. Then $I = J = R$ and $IJ = R \neq 0$. So $IJ = 0$ forces $I = 0$ or $J = 0$.

3. Let $R$ be prime, and let $A, B \in M_n(R)$ be nonzero. Pick entries $a = A_{ij} \neq 0$ and $b = B_{kl} \neq 0$, and pick $r \in R$ with $arb \neq 0$. The matrix $A (r E_{jk}) B$ has the entry $A_{ij} \, r \, B_{kl} = arb$ in place $(i, l)$, by @eq:prsr-matrix-units. So $A \, M_n(R) \, B \neq 0$, and $M_n(R)$ is prime by @prop:prsr-elements. Also $M_n(R) \neq 0$, since $R \neq 0$.

Conversely, let $M_n(R)$ be prime. Then $M_n(R) \neq 0$, so $R \neq 0$. Let $a, b \in R$ with $aRb = 0$. For every matrix $X$ we have $E_{11} X E_{11} = X_{11} E_{11}$, so
$$ (a E_{11}) X (b E_{11}) = a X_{11} b \, E_{11} = 0 . $$
So $a E_{11} = 0$ or $b E_{11} = 0$, that is, $a = 0$ or $b = 0$.

4. In a commutative ring $arb = abr$. So $aRb \subseteq P$ holds exactly when $ab \in P$: one direction takes $r = 1$, and the other uses that $P$ is an ideal. Hence condition 2 of @prop:prsr-elements is the condition of @def:rquo-prime-ideal.
:::

The ring $M_n(D)$ over a [[division-ring]] $D$ is simple (A6, @thm:artw-matrix-simple), so it is prime. The ring $M_2(\mathbb{Z})$ of @sec:prsr-opening is prime by 1 and 3. A prime ring need not be a domain, and it need not be simple.

::: example ex:prsr-matrices-z (The primes of a matrix ring over the integers)
Let $n \geq 1$. By A6, @prop:artw-matrix-ideals, the ideals of $M_n(\mathbb{Z})$ are the $M_n(m\mathbb{Z})$ with $m \geq 0$. Reduction of each entry modulo $m$ is a ring map from $M_n(\mathbb{Z})$ onto $M_n(\mathbb{Z}/m)$ with kernel $M_n(m\mathbb{Z})$. So
$$ M_n(\mathbb{Z}) / M_n(m\mathbb{Z}) \cong M_n(\mathbb{Z}/m) . $$
By @prop:prsr-elements and @prop:prsr-first-examples, $M_n(m\mathbb{Z})$ is prime exactly when $\mathbb{Z}/m$ is a prime ring. A commutative ring is prime exactly when it is a domain, by part 4. So the primes of $M_n(\mathbb{Z})$ are $0$ and the ideals $M_n(p\mathbb{Z})$ for the prime numbers $p$. They correspond to the primes of $\mathbb{Z}$.
:::

## Triangular matrices

Let $T$ be the ring of upper triangular matrices
$$ (a, b, c) = \begin{pmatrix} a & b \\ 0 & c \end{pmatrix} , \qquad a, b, c \in \mathbb{Z} . $$
The product is $(a, b, c)(a', b', c') = (aa', ab' + bc', cc')$. Let $N = \{(0, b, 0)\}$, and let $\alpha(a, b, c) = a$ and $\gamma(a, b, c) = c$. These maps are ring maps from $T$ onto $\mathbb{Z}$. Their kernels are $\ker \alpha = \{(0, b, c)\}$ and $\ker \gamma = \{(a, b, 0)\}$.

::: example ex:prsr-triangular (The primes of the triangular ring)
The primes of $T$ are the ideals
$$ \alpha^{-1}(p\mathbb{Z}) = \{(a, b, c) : p \mid a\} \quad \text{and} \quad \gamma^{-1}(p\mathbb{Z}) = \{(a, b, c) : p \mid c\} , $$
where $p$ is $0$ or a prime number. Each of them contains $N$.

First, these ideals are prime. The ring $T/\alpha^{-1}(p\mathbb{Z})$ is isomorphic to $\mathbb{Z}/p\mathbb{Z}$ through $\alpha$, and $\mathbb{Z}/p\mathbb{Z}$ is a domain. A domain is prime, so the ideal is prime by @prop:prsr-elements. The same holds for $\gamma$.

Now let $P$ be a prime of $T$. Then $N^2 = 0 \subseteq P$, so $N \subseteq P$. Let $e = (1, 0, 0)$ and $f = (0, 0, 1)$. For every $t = (a, b, c)$ we have $e t f = (0, b, 0) \in N \subseteq P$. So $eTf \subseteq P$, and @prop:prsr-elements gives $e \in P$ or $f \in P$.

Let $f \in P$. Then $P$ contains $(0, b, c) = (0, b, 0) + c f$ for all $b, c$, so $\ker \alpha \subseteq P$. By A4, @thm:rquo-correspondence, $P$ corresponds to the ideal $\alpha(P)$ of $T/\ker \alpha \cong \mathbb{Z}$. This ideal is prime, since $T/P \cong \mathbb{Z}/\alpha(P)$ is a prime ring. So $\alpha(P) = p\mathbb{Z}$ with $p$ prime or $p = 0$, and $P = \alpha^{-1}(p\mathbb{Z})$. If $e \in P$, the same argument with $\gamma$ gives $P = \gamma^{-1}(p\mathbb{Z})$.
:::

So the primes of $T$ form two copies of the primes of $\mathbb{Z}$, which meet nowhere. An ideal of the first copy contains $(0, 0, 1)$ and no ideal of the second copy does. @fig:prsr-triangular draws them.

::: figure fig:prsr-triangular {fig=a18-prsr-triangular width=0.9}
The primes of the ring $T$ of upper triangular integer matrices. The left tree holds the primes $\alpha^{-1}(p\mathbb{Z})$ for primes $p$; their matrices have a multiple of $p$ in the corner $a$. The right tree holds the primes $\gamma^{-1}(p\mathbb{Z})$, which use the corner $c$. The minimal primes $\ker \alpha$ and $\ker \gamma$ sit at the bottom, and each line goes up to a larger prime.
:::

Over a field $k$ the same argument gives exactly two primes of the triangular ring: $\{(0, b, c)\}$ and $\{(a, b, 0)\}$. Our program lists all ideals of the triangular rings over $\mathbb{Z}/p$ for $p = 2, 3, 5$. Each has $5$ ideals, and exactly $2$ of them are prime, as the argument says.

::: check chk:prsr-prime-ideals

1. Why is the zero ring not a prime ring?
2. Show that $M_2(4\mathbb{Z})$ is not a prime ideal of $M_2(\mathbb{Z})$ with two ideals whose product lies in it.
3. In the triangular ring $T$ over $\mathbb{Z}$, find $a, b \notin N$ with $aTb \subseteq N$.
:::
