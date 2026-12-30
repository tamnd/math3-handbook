---
title: The Artinian case and the Jacobson radical
---

For a left Artinian ring the prime radical is the Jacobson radical of A6. In general a third radical lies between the two, and each of the two steps can be strict.

::: proposition prop:prsr-artinian (Left Artinian rings) {lean="none: Mathlib has Ring.jacobson but no prime radical of a noncommutative ring"}
Let $R$ be a left Artinian ring. Then $\operatorname{Nil}_*(R) = J(R)$, and this ideal is the largest nil left ideal and the largest nil ideal of $R$. Moreover $R$ is semiprime exactly when $R$ is [[semisimple-ring|semisimple]].
:::

::: proof
By A6, @thm:jrad-artinian-nilpotent, the [[jacobson-radical]] $J(R)$ is nilpotent. A nilpotent ideal lies in every prime (@sec:prsr-prime-radical), so $J(R) \subseteq \operatorname{Nil}_*(R)$. By @thm:prsr-prime-radical[2], $\operatorname{Nil}_*(R)$ is a nil ideal, so it lies in $J(R)$ by A6, @prop:jrad-nil-in-radical. Thus $\operatorname{Nil}_*(R) = J(R)$. The same result of A6 puts every nil left ideal inside $J(R)$, so $J(R)$ is the largest nil left ideal, and also the largest nil ideal.

By @prop:prsr-semiprime, $R$ is semiprime exactly when $\operatorname{Nil}_*(R) = 0$, that is, when $J(R) = 0$. By A6, @thm:jrad-semisimple-quotient, part 2, this holds exactly when $R$ is semisimple.
:::

A second proof of $J(R) \subseteq \operatorname{Nil}_*(R)$ uses Levitzki's theorem. A left Artinian ring is left Noetherian (A6, @thm:jrad-hopkins-levitzki). So $\operatorname{Nil}_*(R)$ is the largest nil left ideal by @thm:prsr-levitzki, and it contains $J(R)$, which is nil by A6, @thm:jrad-artinian-nilpotent.

## A radical between the two

::: lemma lem:prsr-nil-sum (Sums of nil ideals) {lean="none: Mathlib has IsNilpotent but no lemma on sums of nil two-sided ideals"}
Let $I$ and $K$ be nil ideals of a ring $R$. Then $I + K$ is a nil ideal. So the sum of all nil ideals of $R$ is a nil ideal.
:::

::: proof
Let $a \in I$ and $b \in K$, and let $b^n = 0$. Expand $(a + b)^n$ as a sum of $2^n$ products of $n$ factors. The product $b \cdots b$ is $b^n = 0$, and every other product has a factor $a$, so it lies in the ideal $I$. Thus $(a + b)^n \in I$, so $\big( (a + b)^n \big)^m = 0$ for some $m$, and $a + b$ is nilpotent.

An element of the sum of all nil ideals lies in a sum of finitely many of them. By induction on the number of terms, this finite sum is nil.
:::

The sum of all nil ideals is the largest nil ideal of $R$. We call it the upper nilradical and write $\operatorname{Nil}^*(R)$; Chapter 12 studies it. The prime radical is a nil ideal (@thm:prsr-prime-radical), and a nil ideal lies in $J(R)$ (A6, @prop:jrad-nil-in-radical). So
$$ \operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R) . $$ {#eq:prsr-radical-chain}
For a left Artinian ring the three are equal, by @prop:prsr-artinian. For a left Noetherian ring the first two are equal, by @thm:prsr-levitzki. In a commutative ring the first two are equal too: both are the set of nilpotent elements (@sec:prsr-prime-radical).

## Each step can be strict

::: example ex:prsr-local (A radical that is not nil)
Let $p$ be a prime number, and let $\mathbb{Z}_{(p)}$ be the ring of fractions $a/b$ with $a, b \in \mathbb{Z}$ and $p \nmid b$. It is a commutative domain, so $\operatorname{Nil}_*(\mathbb{Z}_{(p)}) = \operatorname{Nil}^*(\mathbb{Z}_{(p)}) = 0$. It is a [[local-ring]] with $J(\mathbb{Z}_{(p)}) = p\mathbb{Z}_{(p)}$ (A6, @sec:jrad-examples). So the second step of @eq:prsr-radical-chain is strict.
:::

The first step is strict only in rings that are not commutative and not left Noetherian. Such rings exist. For example, Greenfeld builds prime algebras with nonzero locally nilpotent ideals, and such ideals are nil [@greenfeld2017]. Our example is a ring of words. We checked it ourselves, and we give a full proof.

Let $v(i)$ be the exponent of $2$ in the integer $i \geq 1$, so $v(1) = 0$, $v(2) = 1$, $v(12) = 2$. The ruler word is the infinite word
$$ w = w_1 w_2 w_3 \cdots , \qquad w_i = x_{v(i)} , $$
in the letters $x_0, x_1, x_2, \dots$, so $w = x_0 x_1 x_0 x_2 x_0 x_1 x_0 x_3 x_0 \cdots$. A factor of $w$ is a finite word $w_i w_{i+1} \cdots w_j$ with $i \leq j$, or the empty word $1$. We use two facts.

(F1) The letters $x_j$ with $j > m$ sit at the places $i$ that $2^{m+1}$ divides. Every $2^{m+1}$ consecutive places contain such a place. So a factor in the letters $x_0, \dots, x_m$ has length at most $2^{m+1} - 1$.

(F2) Let $u = w_i \cdots w_j$ be a factor in the letters $x_0, \dots, x_m$, and $t \geq 0$. For $i \leq s \leq j$ we have $v(s) \leq m$, so $v(s + t 2^{m+1}) = v(s)$. So $u$ also sits at the places $i + t 2^{m+1}$ to $j + t 2^{m+1}$.

Our program confirms (F1) for $m < 10$. It also confirms (F2) for the $273$ factors of length at most $8$ that start in the first $512$ places, inside the first $4096$ letters of $w$.

::: example ex:prsr-ruler (A prime ring with a nonzero nil ideal)
Let $k$ be a field, and let $R$ be the vector space with the factors of $w$ as a basis. The product of two factors $u$ and $u'$ is the word $u u'$ if this word is a factor of $w$, and $0$ otherwise. A word inside a factor is a factor, so both $(u u') u''$ and $u (u' u'')$ are $u u' u''$ if this is a factor, and $0$ otherwise. So $R$ is a ring with $1$ the empty word. Let $I$ be the span of the nonempty factors. It is an ideal, and $R/I \cong k$. We show that $\operatorname{Nil}_*(R) = 0$ and $\operatorname{Nil}^*(R) = J(R) = I$.

$R$ is prime. Let $a, b \in R$ be nonzero, $a = \sum a_p p$ and $b = \sum b_q q$ over factors $p$ and $q$. Pick $p_0$ of greatest length with $a_{p_0} \neq 0$, and $q_0$ of greatest length with $b_{q_0} \neq 0$. If $p_0$ or $q_0$ is the empty word, let $u = 1$; then $p_0 u q_0$ is a factor. Otherwise let $p_0$ sit at the places $i$ to $i'$, and let $m$ bound the indices of the letters in $q_0$. By (F2), $q_0$ also sits at places that start at some $j > i'$. Let $u$ be the factor at the places $i' + 1$ to $j - 1$. Then $p_0 u q_0$ is a factor. In $a u b = \sum a_p b_q \, p u q$, a term $p u q$ equal to $p_0 u q_0$ has $|p| + |q| = |p_0| + |q_0|$, so $|p| = |p_0|$ and $|q| = |q_0|$, and then $p = p_0$ and $q = q_0$. So $p_0 u q_0$ has the coefficient $a_{p_0} b_{q_0} \neq 0$, and $a R b \neq 0$. Thus $\operatorname{Nil}_*(R) = 0$.

$I$ is nil. Let $f \in I$, and let $m$ bound the indices of the letters in the factors that occur in $f$. Each term of $f^n$ is a product of $n$ nonempty factors in the letters $x_0, \dots, x_m$. If it is not $0$, it is a factor of length at least $n$ in these letters. By (F1), $f^n = 0$ for $n \geq 2^{m+1}$.

So $I \subseteq \operatorname{Nil}^*(R) \subseteq J(R) \neq R$. Since $R/I \cong k$ is a field, $I$ is a maximal ideal, so $I = \operatorname{Nil}^*(R) = J(R)$.
:::

In particular $I$ is nil and not nilpotent, since a nilpotent ideal lies in $\operatorname{Nil}_*(R) = 0$. By @thm:prsr-levitzki, $R$ is not left Noetherian.

@fig:prsr-radicals compares this ring with $\mathbb{Z}_{(p)}$ and with the left Artinian rings.

::: figure fig:prsr-radicals {fig=a18-prsr-radicals width=0.9}
The chain $\operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R)$ in three rings. For a left Artinian ring the three radicals are equal. For the ring of words of @ex:prsr-ruler the first step is strict, and for $\mathbb{Z}_{(p)}$ the second step is strict.
:::

::: check chk:prsr-artinian

1. Find $\operatorname{Nil}_*$, $\operatorname{Nil}^*$ and $J$ of the triangular ring $T_k$ over a field $k$.
2. Find the first three places of $x_2$ in $w$, and the longest factor in the letters $x_0$ and $x_1$.
3. In $\mathbb{Z}_{(p)}$, show that $1 + p$ is a unit.
:::
