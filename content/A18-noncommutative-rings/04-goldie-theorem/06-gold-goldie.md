---
title: The theorem
---

Now the two halves meet. Regular elements give the Ore condition, essential left ideals of the ring of fractions contain units, and so the ring of fractions is semisimple.

## The statement

The set $C$ of the regular elements of a ring $R$ contains $1$ and is closed under products, as @sec:gold-opening shows. So it is a multiplicative set. It is left reversible at no cost: if $rs = 0$ with $s \in C$, then $r = 0$, since $\ell(s) = 0$, and $s' = 1$ gives $s' r = 0$.

::: theorem thm:gold-goldie (Goldie's theorem) {lean="none: Mathlib has OreLocalization and IsSemisimpleRing, but no uniform dimension and no Goldie rings"}
Let $R \neq 0$ be a ring, and let $C$ be the set of its regular elements.

1. $C$ is a left denominator set and the ring of left fractions $C^{-1} R$ is semisimple if and only if $R$ is semiprime and left Goldie.
2. If the conditions of part 1 hold, then $C^{-1} R$ is simple exactly when $R$ is prime.
:::

We call @thm:gold-goldie **Goldie's theorem**. When it applies we write $Q(R) = C^{-1} R$. The proof has four steps, and @fig:gold-goldie shows how they depend on the earlier results.

1. For $a \in R$ and $c \in C$, the left ideal $\{ s : sa \in Rc \}$ is essential, and a regular element in it gives the Ore condition.
2. Every essential left ideal of $Q$ contains a unit. With complements, every left ideal of $Q$ is a direct summand, so $Q$ is semisimple.
3. Conversely, direct sums and chains of annihilators go up to $Q$. If $N^2 = 0$, then $r(N)$ is essential, so it generates $Q$ and contains a regular element. Thus $N = 0$.
4. A nonzero ideal of $Q$ is a direct summand, and primeness kills its complement. For the converse, $QA$ is an ideal of $Q$ for each ideal $A$ of $R$.

## The proof

::: proof
First two facts on a ring of left fractions with respect to $C$. By @def:oreq-left-fractions[3] its kernel is the set of the $r$ with $sr = 0$ for some $s \in C$, and this set is $0$ since $r(s) = 0$. So we regard $R$ as a subring of $Q = C^{-1} R$.

1. Let $L_1, \ldots, L_k$ be left ideals of $R$, and let $x_i \in Q L_i$. By @prop:oreq-common-denominator[1], applied to all the coefficients at once, there are $w \in C$ and $l_i \in L_i$ with $x_i = w^{-1} l_i$ for each $i$.
2. By @prop:oreq-ideals[1], every left ideal $J$ of $Q$ satisfies $J = Q(J \cap R)$. So $J \neq 0$ gives $J \cap R \neq 0$.

Step 1. Let $R$ be semiprime and left Goldie. Let $a \in R$ and $c \in C$. By @prop:gold-left-regular, $Rc \subseteq_e R$. So $E = \{ s \in R : sa \in Rc \}$ is essential by @prop:gold-essential-rules[3]. By @thm:gold-regular-element, $E$ contains a regular element $s'$. Then $s' a = r' c$ for some $r' \in R$, which is the left Ore condition of @def:oreq-denominator-set. With reversibility, $C$ is a left denominator set, and $Q = C^{-1} R$ exists by @thm:oreq-localization[1].

Step 2. Let $J$ be an essential left ideal of $Q$. We claim that $J \cap R \subseteq_e R$. Let $L \neq 0$ be a left ideal of $R$. Then $QL \neq 0$, so $J \cap QL$ contains some $x \neq 0$. By fact 1, $x = w^{-1} l$ with $w \in C$ and $l \in L$. Then $l = wx$ is a nonzero element of $J \cap L$. By @thm:gold-regular-element, $J \cap R$ contains a regular element $c$. It is a unit of $Q$, so $J = Q$.

Now let $I$ be any left ideal of $Q$. By @prop:gold-complement there is a left ideal $K$ of $Q$ with $I \cap K = 0$ and $I \oplus K \subseteq_e Q$. So $I \oplus K = Q$. Every left ideal of $Q$ is a direct summand, and $Q$ is semisimple by A6, @thm:ssm-equivalent. It is not the zero ring, since it contains $R \neq 0$.

Step 3. Let $C$ be a left denominator set with $Q = C^{-1} R$ semisimple. By A6, @cor:ssm-ring-finite, $Q = L'_1 \oplus \cdots \oplus L'_n$ with simple left ideals $L'_i$. The sums $L'_1 \oplus \cdots \oplus L'_j$ form a composition series of length $n$, so $Q$ is left Noetherian by A6, @thm:flen-finite-length.

Let $L_1 \oplus \cdots \oplus L_k$ be a direct sum of nonzero left ideals of $R$. We show that the sum of the $Q L_i$ is direct. Let $x_1 + \cdots + x_k = 0$ with $x_i \in Q L_i$. By fact 1, $x_i = w^{-1} l_i$ with one $w \in C$ and $l_i \in L_i$. Then $l_1 + \cdots + l_k = 0$, so each $l_i = 0$ and each $x_i = 0$. The chain $0 \subset QL_1 \subset QL_1 \oplus QL_2 \subset \cdots$ is strict, so $k \leq n$ by A6, @thm:flen-jordan-holder[2]. Thus $R$ contains no infinite direct sum, and $\operatorname{u.dim} R \leq n$. By @prop:gold-goldie-rings[3], $Q$ has the chain condition on left annihilators, and by @prop:gold-goldie-rings[2] so has $R$. So $R$ is left Goldie.

Let $N$ be an ideal of $R$ with $N^2 = 0$. The set $r(N)$ is a right ideal, and it is a left ideal because $N(sx) \subseteq Nx$. It is essential: let $L \neq 0$ be a left ideal of $R$. If $NL = 0$, then $L \subseteq r(N)$. If not, there is $x \in L$ with $Nx \neq 0$, and $Nx \subseteq L \cap r(N)$, since $N(Nx) = N^2 x = 0$.

Next, $Q r(N)$ is essential in $Q$. Indeed, a nonzero left ideal $J$ of $Q$ has $J \cap R \neq 0$ by fact 2, and $J \cap R$ meets $r(N)$. Since $Q$ is semisimple, $Q = Q r(N) \oplus K$ for a left ideal $K$, by A6, @thm:ssm-equivalent, and $K = 0$ since $K \cap Q r(N) = 0$. So $1 \in Q r(N)$, and by fact 1, $1 = w^{-1} x$ with $w \in C$ and $x \in r(N)$. Then $w = x \in r(N)$, so $Nw = 0$, and $N \subseteq \ell(w) = 0$.

Last, let $a \in R$ with $aRa = 0$. The ideal $N = RaR$ satisfies $N^2 = R(aRa)R = 0$, so $N = 0$ and $a = 0$. By @def:prsr-semiprime, $R$ is semiprime.

Step 4. Let the conditions of part 1 hold. Suppose first that $R$ is prime, and let $B \neq 0$ be an ideal of $Q$. Write $Q = B \oplus K$ with a left ideal $K$, by A6, @thm:ssm-equivalent. Then $BK \subseteq B \cap K = 0$, since $B$ is a right ideal and $K$ is a left ideal. If $K \neq 0$, fact 2 gives nonzero $a \in B \cap R$ and $b \in K \cap R$, and $aRb \subseteq BK = 0$. This contradicts @prop:prsr-elements. So $K = 0$ and $B = Q$, and $Q$ is simple.

Suppose now that $Q$ is simple. Let $A$ be an ideal of $R$, and let $s \in C$. For $x \in QA$ we have $xs \in QAs \subseteq QA$, since $As \subseteq A$, so $x = (xs) s^{-1} \in QAs^{-1}$. Right multiplication by powers of $s^{-1}$ gives the chain
$$ QA \subseteq Q A s^{-1} \subseteq Q A s^{-2} \subseteq \cdots $$
of left ideals of $Q$. It stops, so $Q A s^{-k} = Q A s^{-k-1}$ for some $k$, and then $QA = QAs^{-1}$ after multiplication by $s^k$. Also $QAr \subseteq QA$ for $r \in R$. Every element of $Q$ is $s^{-1} r$, so $QA$ is an ideal of $Q$.

Let $a, b \in R$ with $aRb = 0$ and $a \neq 0$. The ideal $A = RaR$ satisfies $Ab = 0$. The ideal $QA$ of $Q$ contains $a \neq 0$, so $QA = Q$. Write $1 = \sum q_i x_i$ with $x_i \in A$. Then $b = \sum q_i x_i b = 0$. So $R$ is prime, by @prop:prsr-elements.
:::

::: figure fig:gold-goldie {fig=a18-gold-goldie width=0.95}
The logic of part 1 of @thm:gold-goldie. The upper row uses @prop:gold-singular and @thm:gold-regular-element. Steps 1 and 2 lead to a semisimple $Q$, and Step 3 goes back from $Q$ to $R$.
:::

Applied to $R^{\mathrm{op}}$, the theorem says that the regular elements form a right denominator set with a semisimple ring of right fractions exactly when $R$ is semiprime and right Goldie. Here we use that the opposite of a semisimple ring is semisimple, by A6, @thm:artw-artin-wedderburn, since the transpose gives $M_n(D)^{\mathrm{op}} \cong M_n(D^{\mathrm{op}})$.

## Two examples

::: example ex:gold-group-ring (The group ring of a group of order 2)
Let $R = \mathbb{Z}[C_2] = \{ a + bg : a, b \in \mathbb{Z} \}$ with $g^2 = 1$. The map $\pi(a + bg) = (a + b, a - b)$ is an injective ring homomorphism into $\mathbb{Q} \times \mathbb{Q}$, and its image is the set of the pairs of integers with the same parity. The ring $R$ is commutative and Noetherian, and $(a + bg)^2 = 0$ forces $a^2 + b^2 = 0$, so $R$ is semiprime.

An element is regular exactly when both coordinates of its image are nonzero, since the image contains $(2, 0)$ and $(0, 2)$. For example $1 + 2g \mapsto (3, -1)$ is regular, while $(1 + g)(1 - g) = 0$. A pair $(x, y) \in \mathbb{Q} \times \mathbb{Q}$ with common denominator $n$ is $(2n)^{-1}$ times $2n(x, y)$, which lies in the image. So $\mathbb{Q} \times \mathbb{Q}$ is the ring of fractions $Q(R)$, by @def:oreq-left-fractions and @thm:oreq-localization. It is semisimple and not simple, and indeed $R$ is not prime: $(1 + g) R (1 - g) = 0$.
:::

::: example ex:gold-triangular-fractions (No semisimple ring of fractions)
Let $T$ be the ring of upper triangular $2 \times 2$ matrices over $\mathbb{Z}$, the ring of @ex:prsr-triangular. It is Noetherian, so it is left Goldie, but the ideal $N$ of the matrices with zero diagonal has $N^2 = 0$. A matrix with diagonal $x, z$ and $xz \neq 0$ is invertible over $\mathbb{Q}$, so it is regular. Let $M$ have first row $(x, y)$. If $z = 0$, then $E_{22} M = 0$. If $x = 0$ and $z \neq 0$, then $XM = 0$ for the matrix $X$ with rows $(z, -y)$ and $(0, 0)$.

So $C$ is the set of the matrices with $xz \neq 0$. As in @sec:gold-opening, the ring $T_2(\mathbb{Q})$ of upper triangular matrices over $\mathbb{Q}$ is $C^{-1} T$. By part 1 of the theorem it is not semisimple, since $T$ is not semiprime.
:::

::: check chk:gold-goldie

1. Is $3 + g$ regular in $\mathbb{Z}[C_2]$? Is $2 + 2g$?
2. Write the inverse of $1 + 2g$ in $\mathbb{Q}[C_2]$ in the form $u + vg$.
3. In Step 4, where is it used that $Q$ is left Noetherian?
:::
