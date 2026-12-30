---
title: The radical and subdirect products
---

The Jacobson radical is the intersection of the primitive ideals. So a ring with zero radical sits inside a product of left primitive rings and maps onto each factor.

::: definition def:prmt-semiprimitive (Semiprimitive ring) {lean="none: Mathlib has Ring.jacobson for ideals but no name for rings with zero radical"}
A ring $R$ is **semiprimitive** when its [[jacobson-radical|Jacobson radical]] is zero, $J(R) = 0$.
:::

Let $(R_i)_{i \in I}$ be a family of rings. A subring $S$ of the product $\prod_i R_i$ is a subdirect product of the $R_i$ when each projection $S \to R_i$ is onto. A ring $R$ is isomorphic to a subdirect product of the $R_i$ exactly when there is an injective homomorphism $R \to \prod_i R_i$ whose components $R \to R_i$ are onto.

::: proposition prop:prmt-radical (The radical and primitive ideals) {lean="none: Mathlib has Ring.jacobson but no primitive ideals of noncommutative rings"}
Let $R$ be a ring.

1. $J(R)$ is the intersection of the primitive ideals of $R$.
2. $R$ is semiprimitive exactly when $R$ is isomorphic to a subdirect product of left primitive rings.
3. If $R$ is semiprimitive, then $R$ is semiprime.
:::

::: proof
1. By A6, @thm:jrad-characterizations, condition 2, $J(R)$ is the intersection of the ideals $\operatorname{Ann}(S)$ for the simple left modules $S$. These ideals are the primitive ideals.

2. Let $J(R) = 0$. For each primitive ideal $P$ the ring $R/P$ is left primitive (@sec:prmt-primitive). The map $r \mapsto (r + P)_P$ from $R$ to $\prod_P R/P$ has onto components, and its kernel is the intersection of all $P$, which is $0$ by part 1. Conversely, let $f : R \to \prod_i R_i$ be injective with onto components $f_i$ and left primitive rings $R_i$. Then $R/\ker f_i \cong R_i$ is left primitive, so $\ker f_i$ is a primitive ideal. By part 1, $J(R) \subseteq \bigcap_i \ker f_i = \ker f = 0$.

3. A nilpotent ideal is nil, so it lies in $J(R)$ by A6, @prop:jrad-nil-in-radical. So a semiprimitive ring has no nonzero nilpotent ideal, and it is semiprime by @prop:prsr-semiprime.
:::

So a statement that passes to subrings and to products, and that holds in every left primitive ring, holds in every semiprimitive ring. The theorem of @sec:prmt-commutativity uses this.

::: example ex:prmt-integers (The integers in the product of the fields Z/p)
The primitive ideals of $\mathbb{Z}$ are the ideals $p\mathbb{Z}$ for primes $p$ (@sec:prmt-primitive). Their intersection is $0$, since a nonzero integer has finitely many prime factors. So $J(\mathbb{Z}) = 0$, and $n \mapsto (n \bmod p)_p$ embeds $\mathbb{Z}$ in the product of the fields $\mathbb{Z}/p$, with onto components. No finite set of primes is enough: for the primes $2$ and $3$ the integers $n$ and $n + 6$ have the same image, as @fig:prmt-subdirect shows.
:::

::: figure fig:prmt-subdirect {fig=a18-prmt-subdirect width=0.8}
The integers $0, \dots, 29$ placed by their residues modulo $2$ (columns) and modulo $3$ (rows). Every cell of $\mathbb{Z}/2 \times \mathbb{Z}/3$ is hit, so both projections are onto. Each cell holds five integers that differ by multiples of $6$. With all primes, each cell of the product holds at most one integer.
:::

The five classes of rings of this chapter and Chapter 3 are related as in @fig:prmt-implications. A simple ring is left primitive, and a left primitive ring is prime, by @prop:prmt-basic. A left primitive ring is semiprimitive, since $0$ is a primitive ideal. A prime ring is semiprime by its definition, and a semiprimitive ring is semiprime by @prop:prmt-radical.

::: figure fig:prmt-implications {fig=a18-prmt-implications width=0.9}
The implications among five classes of rings, each named by its condition on $R$. The top row is simple, where $\mathcal{I}(R)$ is the set of ideals of $R$, then left primitive with a faithful simple module $V$, then prime. The bottom row is semiprimitive and semiprime, with the prime radical $\operatorname{Nil}_*(R)$ of Chapter 3. Each arrow is a theorem of this chapter or of Chapter 3. Next to each arrow is a ring for which the converse fails. The ring $\operatorname{End}_k(V)$ is for a space $V$ of countable dimension.
:::

None of the converses holds.

1. $\mathbb{Z}$ is prime and semiprimitive, but it is not left primitive.
2. The ring $\mathbb{Z}_{(p)}$ of fractions $a/b$ with $p \nmid b$ is a domain, so it is prime and semiprime. Its radical is $p\mathbb{Z}_{(p)} \neq 0$ (@ex:prsr-local), so it is not semiprimitive.
3. $\mathbb{Z}/6$ has the primitive ideals $2\mathbb{Z}/6$ and $3\mathbb{Z}/6$, which meet in $0$, so it is semiprimitive. It is not prime, since $2 \cdot 3 = 0$.
4. $\operatorname{End}_k(V)$ for a space $V$ of countable dimension is left primitive but not simple (@sec:prmt-examples).

::: check chk:prmt-semiprimitive

1. Find $J(\mathbb{Z}/12)$ as an intersection of primitive ideals.
2. Is $\mathbb{Q}[t]$ semiprimitive?
3. Is a subring of a semiprimitive ring semiprimitive? Test the subring $\mathbb{Z}_{(p)}$ of $\mathbb{Q}$.
:::
