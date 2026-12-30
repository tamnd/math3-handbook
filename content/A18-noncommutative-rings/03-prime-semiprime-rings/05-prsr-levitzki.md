---
title: Levitzki's theorem
---

In a left Noetherian ring every nil one-sided ideal is nilpotent. We give the proof of Utumi, which needs a chain condition only on annihilators of single elements.

For a subset $X$ of a ring $R$, the left annihilator of $X$ is
$$ \ell(X) = \{ r \in R : rx = 0 \text{ for all } x \in X \} , $$
and we write $\ell(a)$ for $\ell(\{a\})$. Each $\ell(X)$ is a left ideal. If $X \subseteq Y$, then $\ell(Y) \subseteq \ell(X)$. If $c = by$ for some $y \in R$, then $\ell(b) \subseteq \ell(c)$, since $xb = 0$ gives $xc = xby = 0$.

We say that $R$ has the chain condition on the $\ell(a)$ when every chain $\ell(a_1) \subseteq \ell(a_2) \subseteq \cdots$ with $a_i \in R$ stops. Then every nonempty set of left ideals of the form $\ell(a)$ has a maximal member, by the argument of A4, @thm:noeth-equivalent. A left Noetherian ring has this chain condition, since each $\ell(a)$ is a left ideal.

::: lemma lem:prsr-utumi (Utumi's lemma) {lean="none: Mathlib has no semiprime rings that do not commute"}
Let $R$ be a ring and $a \in R$.

1. The left ideal $Ra$ is nil exactly when the right ideal $aR$ is nil.
2. If $R$ is semiprime and has the chain condition on the $\ell(a)$, then every nil left ideal of $R$ and every nil right ideal of $R$ is $0$.
:::

The proof of part 2 first reduces left ideals to right ideals with part 1. In a nonzero nil right ideal $U$ we take $b \neq 0$ with $\ell(b)$ maximal, and we show that $bRb = 0$.

::: proof
1. For $r \in R$ and $n \geq 1$,
$$ (ar)^{n+1} = a (ra)^n r \quad \text{and} \quad (ra)^{n+1} = r (ar)^n a . $$
If $Ra$ is nil, then $(ra)^n = 0$ for some $n$, so $(ar)^{n+1} = 0$. So every element $ar$ of $aR$ is nilpotent. The converse uses the second identity in the same way.

2. Let $L \neq 0$ be a nil left ideal, and pick $a \neq 0$ in $L$. Then $Ra \subseteq L$ is nil, so $aR$ is nil by part 1, and $aR \neq 0$, since $a = a \cdot 1$. So it is enough to show that every nil right ideal $U$ is $0$.

Suppose $U \neq 0$. The set of the $\ell(b)$ with $b \in U$ and $b \neq 0$ is not empty, so it has a maximal member $\ell(b)$. Let $r \in R$. We show that $brb = 0$.

If $br = 0$, then $brb = 0$. Let $br \neq 0$. Since $U$ is a right ideal, $br \in U$, so $br$ is nilpotent. Let $m$ be the least integer with $(br)^m = 0$. Then $m \geq 2$, since $(br)^1 \neq 0$. Let $c = (br)^{m-1}$. Then $c \neq 0$ by the choice of $m$, and
$$ c = b \cdot r (br)^{m-2} \in bR \subseteq U , $$
where $(br)^0 = 1$. So $\ell(b) \subseteq \ell(c)$, and $\ell(b) = \ell(c)$ by the maximality of $\ell(b)$. Now $(br) c = (br)^m = 0$, so $br \in \ell(c) = \ell(b)$, that is, $brb = 0$.

So $bRb = 0$ with $b \neq 0$. This is false in a semiprime ring. Hence $U = 0$.
:::

@fig:prsr-levitzki shows the last step of this proof.

::: figure fig:prsr-levitzki {fig=a18-prsr-levitzki width=0.9}
The proof of @lem:prsr-utumi. The element $c = (br)^{m-1}$ lies in $bR$, so $\ell(b) \subseteq \ell(c)$. Since $\ell(b)$ is maximal, the two left annihilators are equal, and $br$, which kills $c$, also kills $b$.
:::

::: theorem thm:prsr-levitzki (Levitzki's theorem) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a left Noetherian ring. Then every nil left ideal and every nil right ideal of $R$ is nilpotent, and it lies in $\operatorname{Nil}_*(R)$. So $\operatorname{Nil}_*(R)$ is the largest nil left ideal and the largest nil right ideal of $R$.
:::

We call @thm:prsr-levitzki **Levitzki's theorem**. The proof passes to $R/N$, where $N$ is the prime radical. Since $N$ is nilpotent, a one-sided ideal of $R$ inside $N$ is nilpotent. The quotient $R/N$ is semiprime and left Noetherian, so @lem:prsr-utumi leaves no nonzero nil one-sided ideal in it.

::: proof
Let $N = \operatorname{Nil}_*(R)$. By @thm:prsr-minimal-primes, $N^k = 0$ for some $k$. Let $\bar R = R/N$ and $\pi \colon R \to \bar R$ the quotient map. By @thm:prsr-prime-radical[3], $\bar R$ is semiprime.

The ring $\bar R$ is left Noetherian. Indeed, let $\bar L_1 \subseteq \bar L_2 \subseteq \cdots$ be left ideals of $\bar R$. Their inverse images $\pi^{-1}(\bar L_i)$ form a chain of left ideals of $R$, which stops, and $\bar L_i = \pi(\pi^{-1}(\bar L_i))$. So $\bar R$ has the chain condition on the $\ell(\bar a)$, and @lem:prsr-utumi applies to $\bar R$.

Let $L$ be a nil left ideal of $R$. Then $\pi(L)$ is a nil left ideal of $\bar R$, so $\pi(L) = 0$ by @lem:prsr-utumi. Thus $L \subseteq N$ and $L^k \subseteq N^k = 0$. The same argument works for a nil right ideal.

Finally $N$ is a nil ideal by @thm:prsr-prime-radical[2], so it is a nil left ideal and a nil right ideal that contains all the others.
:::

The theorem also holds for a right Noetherian ring $R$. The [[opposite-ring]] $R^{\mathrm{op}}$ (A6, @def:lmod-opposite-ring) has the same ideals as $R$, and $a R b \subseteq P$ in $R$ means $b * R * a \subseteq P$ in $R^{\mathrm{op}}$. So $R$ and $R^{\mathrm{op}}$ have the same primes and the same prime radical. The left ideals of $R^{\mathrm{op}}$ are the right ideals of $R$, and an element is nilpotent in $R^{\mathrm{op}}$ exactly when it is nilpotent in $R$. If $R$ is right Noetherian, then $R^{\mathrm{op}}$ is left Noetherian, and the theorem for $R^{\mathrm{op}}$ is the theorem for $R$ with the two sides exchanged.

The Hopkins-Levitzki theorem of A6, @thm:jrad-hopkins-levitzki, is a different result: it says that a left Artinian ring is left Noetherian. For a commutative ring, @thm:prsr-levitzki says that the nilpotent elements of a Noetherian ring form a nilpotent ideal. The ring of @ex:prsr-nil-not-nilpotent shows that this fails without the chain condition. Chapter 4 uses @lem:prsr-utumi again. Goldie's condition there is a chain condition on the left annihilators of all subsets, and it gives our condition on the $\ell(a)$.

::: check chk:prsr-levitzki

1. In $\mathbb{Z}/8$, compute $\ell(2)$ and $\ell(4)$, and check that $\ell(2) \subseteq \ell(4)$.
2. In the proof of @lem:prsr-utumi, what is $c$ when $(br)^2 = 0$ and $br \neq 0$?
3. The triangular ring $T$ over $\mathbb{Z}$ is left Noetherian. Find its largest nil left ideal.
:::
