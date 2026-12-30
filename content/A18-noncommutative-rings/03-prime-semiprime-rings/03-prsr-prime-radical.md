---
title: The prime radical
---

The prime radical is the intersection of all prime ideals. Sets called m-systems describe its elements, and it is the least ideal with a semiprime quotient.

::: definition def:prsr-semiprime (Semiprime ideal, semiprime ring) {lean="none: Mathlib has no semiprime two-sided ideals of noncommutative rings"}
Let $R$ be a ring. An ideal $I$ of $R$ is semiprime when for all $a \in R$
$$ aRa \subseteq I \implies a \in I . $$
The ring $R$ is a **semiprime ring** when $0$ is a semiprime ideal, that is, when $aRa = 0$ forces $a = 0$.
:::

Take $b = a$ in @prop:prsr-elements: every prime ideal is semiprime. Unlike a prime, a semiprime ideal may be $R$ itself, and the zero ring is semiprime but not prime. An intersection of semiprime ideals is semiprime: if $aRa$ lies in each of them, then $a$ lies in each of them. As in @prop:prsr-elements, $I$ is semiprime exactly when the ring $R/I$ is semiprime.

## Sets that avoid a prime

If $P$ is a prime, then $S = R \setminus P$ has a property that replaces closure under products.

::: definition def:prsr-m-system (m-system) {lean="none: Mathlib has no m-systems"}
Let $R$ be a ring. A subset $S \subseteq R$ is an **m-system** if for all $a, b \in S$ there is an $r \in R$ with $arb \in S$.
:::

The definition allows $0 \in S$: the sets $\{0\}$ and $R$ are m-systems. The empty set is an m-system too, since it has no pair $a, b$ to test. The results below use m-systems that do not contain $0$.

::: example ex:prsr-m-systems (Three m-systems)
1. Let $P \neq R$ be an ideal. By @prop:prsr-elements, $R \setminus P$ is an m-system exactly when $P$ is prime. It is not empty, since $1 \notin P$.
2. For $a \in R$, the powers $S = \{a, a^2, a^3, \dots\}$ form an m-system with $r = 1$, since $a^i \cdot 1 \cdot a^j = a^{i+j}$. It contains $0$ exactly when $a$ is nilpotent.
3. In $M_2(k)$ over a field $k$, let $S = \{E_{11}, E_{12}, E_{21}, E_{22}\}$. By @eq:prsr-matrix-units, $E_{ij} E_{jk} E_{kl} = E_{il} \in S$, so $S$ is an m-system. It is not closed under products: $E_{11} E_{22} = 0 \notin S$.
:::

Every set that is closed under products is an m-system, with $r = 1$. Part 3 shows that the converse fails, and our program checks it in $M_2(\mathbb{Z}/2)$. There the $15$ nonzero matrices also form an m-system, since $M_2(\mathbb{Z}/2)$ is prime.

::: lemma lem:prsr-avoid (Ideals that avoid an m-system) {lean="none: Mathlib has no m-systems"}
Let $R$ be a ring, let $S$ be a nonempty m-system, and let $I$ be an ideal with $I \cap S = \emptyset$. Then there is an ideal $P \supseteq I$ that is maximal among the ideals that contain $I$ and do not meet $S$. Each such $P$ is prime.
:::

::: proof
Let $\mathcal{F}$ be the set of ideals $J \supseteq I$ with $J \cap S = \emptyset$, ordered by inclusion. It contains $I$. For a nonempty chain in $\mathcal{F}$, the union $U$ is an ideal, since any two elements of $U$ lie in one member of the chain. Also $U \supseteq I$ and $U \cap S = \emptyset$. So every chain has an upper bound in $\mathcal{F}$, and [[zorns-lemma|Zorn's lemma]] (A2, @thm:fld-zorn) gives a maximal element $P$.

Let $P$ be maximal in $\mathcal{F}$. Since $S$ is not empty and $P \cap S = \emptyset$, we have $P \neq R$. Let $a, b \notin P$. The ideal $P + RaR$ is larger than $P$, so it meets $S$ by maximality: there is $s \in S$ with $s = p + x$, $p \in P$, $x \in RaR$. In the same way there is $t \in S$ with $t = q + y$, $q \in P$, $y \in RbR$. Since $S$ is an m-system, $srt \in S$ for some $r \in R$. Now
$$ srt = prt + xrq + xry , $$
and the first two terms lie in $P$. The term $xry$ is a sum of products $u a v r w b z$ with $u, v, w, z \in R$. If $aRb \subseteq P$, then each $a (vrw) b$ lies in $P$, so $xry \in P$ and $srt \in P$. This is false, since $srt \in S$. So $aRb \not\subseteq P$, and $P$ is prime by @prop:prsr-elements.
:::

## The intersection of the primes

::: definition def:prsr-prime-radical (Prime radical) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring. The **prime radical** $\operatorname{Nil}_*(R)$ is the intersection of all prime ideals of $R$.
:::

Books also call it the lower nilradical or the Baer radical. The zero ring has no primes, and the intersection of the empty family is the ring, so $\operatorname{Nil}_*(0) = 0$.

::: theorem thm:prsr-prime-radical (The prime radical) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring and $N = \operatorname{Nil}_*(R)$.

1. An element $a \in R$ lies in $N$ exactly when every m-system that contains $a$ contains $0$.
2. $N$ is a [[nil-ideal|nil ideal]].
3. $N$ is a semiprime ideal, and $N \subseteq I$ for every semiprime ideal $I$ of $R$. So $N$ is the least ideal $I$ such that $R/I$ is a semiprime ring.
:::

::: proof
1. Let $a \notin N$. Then $a \notin P$ for some prime $P$. The set $R \setminus P$ is an m-system by @ex:prsr-m-systems. It contains $a$ and does not contain $0$.

Conversely, let $S$ be an m-system with $a \in S$ and $0 \notin S$. The zero ideal does not meet $S$, so @lem:prsr-avoid gives a prime $P$ with $P \cap S = \emptyset$. Then $a \notin P$, so $a \notin N$.

2. An intersection of ideals is an ideal. Let $a \in N$. The powers of $a$ form an m-system that contains $a$ (@ex:prsr-m-systems), so by part 1 it contains $0$. Thus $a^n = 0$ for some $n$.

3. Each prime is semiprime, and an intersection of semiprime ideals is semiprime. So $N$ is semiprime.

Now let $I$ be a semiprime ideal and $a \notin I$. We build an m-system that contains $a$ and does not meet $I$. Let $a_0 = a$. If $a_k \notin I$, then $a_k R a_k \not\subseteq I$, since $I$ is semiprime. So we can choose $r_k$ with
$$ a_{k+1} = a_k r_k a_k \notin I . $$
Let $S = \{a_0, a_1, a_2, \dots\}$. Then $0 \notin S$, since $0 \in I$.

We show that $S$ is an m-system. Each $a_{k+1}$ lies in $a_k R$ and in $R a_k$. By induction, $a_j \in a_i R \cap R a_i$ for all $j \geq i$. Let $i \leq j$, and write $a_j = a_i y$ and $a_j = z a_i$ with $y, z \in R$. Then
$$ a_{j+1} = a_j r_j a_j = a_i (y r_j) a_j \quad \text{and} \quad a_{j+1} = a_j (r_j z) a_i . $$
So both $a_i R a_j$ and $a_j R a_i$ meet $S$, and $S$ is an m-system. By part 1, $a \notin N$. Hence $N \subseteq I$.
:::

@fig:prsr-msystem shows the sequence $a_0, a_1, a_2, \dots$ of this proof.

::: figure fig:prsr-msystem {fig=a18-prsr-msystem width=0.9}
The m-system in the proof of @thm:prsr-prime-radical. Each term $a_{k+1} = a_k r_k a_k$ lies outside the semiprime ideal $I$, and it lies in $a_k R$ and in $R a_k$. So a later term is a left multiple and a right multiple of each earlier term.
:::

::: proposition prop:prsr-semiprime (Semiprime rings) {lean="none: Mathlib has no semiprime rings that do not commute"}
For a ring $R$ the following are equivalent.

1. $R$ is semiprime.
2. $\operatorname{Nil}_*(R) = 0$.
3. $R$ has no nonzero [[nilpotent-ideal|nilpotent]] ideal.
4. $R$ has no nonzero nilpotent left ideal.
5. $R$ has no nonzero nilpotent right ideal.
:::

::: proof
1 and 2 are equivalent by @thm:prsr-prime-radical[3]: if $0$ is semiprime, then $\operatorname{Nil}_*(R) \subseteq 0$, and if $\operatorname{Nil}_*(R) = 0$, then $R \cong R/\operatorname{Nil}_*(R)$ is semiprime.

1 gives 4 and 5. Let $L \neq 0$ be a left ideal with $L^n = 0$, and take $n$ least. Then $n \geq 2$, and $K = L^{n-1}$ is a nonzero left ideal with $K^2 \subseteq L^{2n-2} \subseteq L^n = 0$. Pick $a \neq 0$ in $K$. Then $Ra \subseteq K$, so $aRa \subseteq K \cdot K = 0$. This contradicts 1. For a right ideal use $aR \subseteq K$.

4 gives 3, and 5 gives 3, since an ideal is a left ideal and a right ideal.

3 gives 1. Let $aRa = 0$. The ideal $I = RaR$ has $I^2 = R(aRa)R = 0$, by the computation in the proof of @prop:prsr-elements. By 3, $I = 0$, so $a = 0$.
:::

If $I^n = 0$ and $P$ is prime, then $I \subseteq P$, by @def:prsr-prime and induction on $n$. So every nilpotent ideal lies in $\operatorname{Nil}_*(R)$.

## Examples

::: example ex:prsr-nilpotent-elements (Nilpotent elements do not form an ideal)
In $M_2(k)$ over a field $k$, the elements $E_{12}$ and $E_{21}$ are nilpotent, but $(E_{12} + E_{21})^2 = E_{11} + E_{22} = 1$. So the nilpotent elements do not form an ideal. Since $M_2(k)$ is prime, $\operatorname{Nil}_*(M_2(k)) = 0$, while $M_2(k)$ has nonzero nilpotent elements. In $M_2(\mathbb{Z}/2)$ our program finds $4$ nilpotent elements: $0$, $E_{12}$, $E_{21}$ and $E_{11} + E_{12} + E_{21} + E_{22}$.
:::

In a commutative ring the picture is different. If $a^n = 0$ and $P$ is prime, then $a \in P$ by @def:rquo-prime-ideal and induction. With @thm:prsr-prime-radical[2], $\operatorname{Nil}_*(R)$ is then exactly the set of nilpotent elements.

::: example ex:prsr-two-radicals (Two radicals with square zero)
Let $A = k[x, y]/(x^2)$ over a field $k$, and let $T_k$ be the ring of upper triangular $2 \times 2$ matrices over $k$.

In $A$, the element $x$ is nilpotent, so $(x) \subseteq \operatorname{Nil}_*(A)$. The ideal $(x)$ is prime, since $A/(x) \cong k[y]$ is a domain. So $\operatorname{Nil}_*(A) = (x)$, with $(x)^2 = 0$, and $A/(x)$ is a prime ring.

In $T_k$, the ideal $N = k E_{12}$ has $N^2 = 0$, so $N \subseteq \operatorname{Nil}_*(T_k)$. The primes of $T_k$ are the kernels of $(a, b, c) \mapsto a$ and $(a, b, c) \mapsto c$ (@sec:prsr-prime-ideals), and their intersection is $N$. So $\operatorname{Nil}_*(T_k) = N$, again with $N^2 = 0$. But now $T_k/N \cong k \times k$ is semiprime and not prime: $(1, 0) \cdot (k \times k) \cdot (0, 1) = 0$. Our program confirms $\operatorname{Nil}_*(T_k) = N$ for $k = \mathbb{Z}/p$ with $p = 2, 3, 5$.
:::

::: example ex:prsr-nil-not-nilpotent (A nil ideal that is not nilpotent)
Let $k$ be a field, and let $R$ have the basis $x^q$ for the rational numbers $0 \leq q < 1$. The product is $x^q x^s = x^{q+s}$ when $q + s < 1$, and $0$ otherwise. This is the quotient of the monoid algebra of the rationals $q \geq 0$ by the span of the $x^q$ with $q \geq 1$, so it is a commutative ring with $1 = x^0$.

Let $I$ be the span of the $x^q$ with $0 < q < 1$. A nonzero $f \in I$ is a sum of terms $c\, x^q$ with $q \geq q_0$ for some $q_0 > 0$. Then every term of $f^n$ has exponent at least $n q_0$, so $f^n = 0$ as soon as $n q_0 \geq 1$. So $I$ is a nil ideal. But $x^{1/2} = (x^{1/(2n)})^n \in I^n$ for every $n$, so $I^n \neq 0$, and $I$ is not nilpotent.

Since $R/I \cong k$ is a domain, $I$ is prime. With the paragraph before @ex:prsr-two-radicals, $\operatorname{Nil}_*(R) = I$. So a prime radical need not be nilpotent. A6, @def:jrad-nil-ideal, gives another nil ideal that is not nilpotent.
:::

::: check chk:prsr-prime-radical

1. Is $\{1, -1\}$ an m-system of $\mathbb{Z}$? Is $\{2\}$?
2. Give an m-system of $M_2(k)$ that contains $E_{12}$ and does not contain $0$.
3. Why does a nilpotent ideal lie in every prime ideal?
:::
