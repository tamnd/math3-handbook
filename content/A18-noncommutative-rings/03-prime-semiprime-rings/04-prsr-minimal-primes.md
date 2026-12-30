---
title: Minimal primes
---

In a left Noetherian ring the zero ideal is a product of primes. So there are only finitely many minimal primes, and the prime radical is nilpotent.

A prime $P$ of $R$ is a minimal prime when no prime of $R$ is strictly smaller than $P$. In $\mathbb{Z}$ the only minimal prime is $0$. In the triangular ring $T$ of @ex:prsr-triangular the minimal primes are $\ker \alpha$ and $\ker \gamma$, since every other prime contains one of them.

::: lemma lem:prsr-minimal-exist (Minimal primes exist) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring. Every prime $P$ of $R$ contains a minimal prime of $R$.
:::

::: proof
Let $\mathcal{F}$ be the set of primes $Q \subseteq P$, ordered by reverse inclusion. It contains $P$. Let $\mathcal{C}$ be a nonempty chain in $\mathcal{F}$, and let $Q_0$ be the intersection of its members. Then $Q_0$ is an ideal, and $Q_0 \neq R$, since $1 \notin Q_0$.

We show that $Q_0$ is prime with @prop:prsr-elements. Let $aRb \subseteq Q_0$ with $a \notin Q_0$. Then $a \notin Q_1$ for some $Q_1 \in \mathcal{C}$. Let $Q \in \mathcal{C}$. If $Q \subseteq Q_1$, then $a \notin Q$ and $aRb \subseteq Q$, so $b \in Q$. If $Q \supseteq Q_1$, then $b \in Q_1 \subseteq Q$ by the first case. So $b \in Q_0$.

Thus $Q_0 \in \mathcal{F}$ is an upper bound of $\mathcal{C}$ in the reverse order. By [[zorns-lemma|Zorn's lemma]] (A2, @thm:fld-zorn), $\mathcal{F}$ has a maximal element for the reverse order. This is a prime $Q \subseteq P$ with no smaller prime, that is, a minimal prime.
:::

A ring $R \neq 0$ has a maximal ideal by Zorn's lemma, and a maximal ideal is prime: if $IJ \subseteq M$ and $I \not\subseteq M$, then $I + M = R$, so $J = (I + M) J \subseteq M$. So by the lemma every ring $R \neq 0$ has at least one minimal prime.

::: theorem thm:prsr-minimal-primes (Minimal primes of a left Noetherian ring) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a left Noetherian ring.

1. $R$ has only finitely many minimal primes $P_1, \dots, P_n$.
2. Some product $P_{i_1} P_{i_2} \cdots P_{i_m}$ of minimal primes, with repetitions, is $0$.
3. $\operatorname{Nil}_*(R) = P_1 \cap \dots \cap P_n$, and this ideal is nilpotent.
:::

The proof first shows that every ideal $I$ contains a product of primes, each of which contains $I$. A counterexample that is maximal splits into two larger ideals, and their products of primes combine. Then we take $I = 0$.

::: proof
For a finite list of ideals we take the product in the order of the list, and the empty product is $R$.

Claim: for every ideal $I$ there are primes $Q_1, \dots, Q_m$, with $m \geq 0$, such that $Q_j \supseteq I$ for each $j$ and $Q_1 \cdots Q_m \subseteq I$.

Suppose the claim fails. Every ideal is a left ideal, and $R$ is left Noetherian. So by A4, @thm:noeth-equivalent, among the ideals for which the claim fails there is a maximal one, $I$. Then $I \neq R$, since $R$ has the empty list. Also $I$ is not prime, since otherwise the list $Q_1 = I$ works. So there are ideals $A \not\subseteq I$ and $B \not\subseteq I$ with $AB \subseteq I$. Let $A' = A + I$ and $B' = B + I$. Then
$$ A' B' = AB + AI + IB + I^2 \subseteq I . $$
Both $A'$ and $B'$ are strictly larger than $I$. So the claim holds for them: there are primes $Q_1, \dots, Q_k \supseteq A'$ with $Q_1 \cdots Q_k \subseteq A'$, and primes $Q_{k+1}, \dots, Q_m \supseteq B'$ with $Q_{k+1} \cdots Q_m \subseteq B'$. Each $Q_j$ contains $I$, and $Q_1 \cdots Q_m \subseteq A' B' \subseteq I$. So the claim holds for $I$. This contradiction proves the claim.

If $R = 0$, then $R$ has no primes, $n = 0$, and the empty product is $R = 0$. So let $R \neq 0$, and apply the claim to $I = 0$. We get primes with $Q_1 \cdots Q_m = 0$, and $m \geq 1$, since $R \neq 0$.

Let $P$ be any prime. Then $Q_1 (Q_2 \cdots Q_m) = 0 \subseteq P$, so $Q_1 \subseteq P$ or $Q_2 \cdots Q_m \subseteq P$. By induction on $m$, we get $Q_j \subseteq P$ for some $j$.

1. Let $P$ be a minimal prime. Then $Q_j \subseteq P$ for some $j$, and $Q_j = P$ by minimality. So every minimal prime is in the list $Q_1, \dots, Q_m$.

2. By @lem:prsr-minimal-exist, each $Q_j$ contains a minimal prime $P_{i_j}$. Then $P_{i_1} \cdots P_{i_m} \subseteq Q_1 \cdots Q_m = 0$.

3. Each prime contains a minimal prime, by @lem:prsr-minimal-exist. So the intersection of all primes is the intersection $N$ of the minimal primes. Since $N \subseteq P_{i_j}$ for each $j$, part 2 gives $N^m \subseteq P_{i_1} \cdots P_{i_m} = 0$.
:::

@fig:prsr-minimal shows the tree of ideals in the proof of the claim.

::: figure fig:prsr-minimal {fig=a18-prsr-minimal width=0.9}
The tree in the proof of @thm:prsr-minimal-primes. An ideal $I$ that is not prime splits into $A' = A + I$ and $B' = B + I$ with $A' B' \subseteq I$. The splitting stops at primes, because the ideals grow and $R$ is left Noetherian. The product of the leaves, read from left to right, lies in $I$.
:::

The order of the factors in part 2 matters. In the triangular ring $T$ over $\mathbb{Z}$ we have, with the notation of @ex:prsr-triangular,
$$ (0, b, c)(a', b', 0) = (0, 0, 0) \quad \text{and} \quad (a, b, 0)(0, b', c') = (0, ab' + bc', 0) . $$
So $(\ker \alpha)(\ker \gamma) = 0$, but $(\ker \gamma)(\ker \alpha) = N \neq 0$, as $(1, 0, 0)(0, b', 0) = (0, b', 0)$. The theorem applies to $T$: a left ideal of $T$ is a subgroup of $T \cong \mathbb{Z}^3$, and $\mathbb{Z}^3$ is a Noetherian $\mathbb{Z}$-module by A4, @prop:noeth-fg-module. So $\operatorname{Nil}_*(T) = \ker \alpha \cap \ker \gamma = N$, and $N^2 = 0$.

The chain condition is necessary. In the ring $R$ of @ex:prsr-nil-not-nilpotent the prime radical is not nilpotent. Its ideals $R x^{1/2^k}$ form a chain that does not stop: the ideal $R x^{1/2^k}$ is spanned by the $x^q$ with $q \geq 1/2^k$, so it does not contain $x^{1/2^{k+1}}$.

::: check chk:prsr-minimal-primes

1. Find the minimal primes of $\mathbb{Z} \times \mathbb{Z}$ and a product of them that is $0$.
2. In $T$, compute $(\ker \alpha)^2$.
3. A ring $R \neq 0$ has exactly one minimal prime $P$. Is $P = \operatorname{Nil}_*(R)$?
:::
