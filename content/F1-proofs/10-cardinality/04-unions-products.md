---
title: Unions and products
---

Suppose that each of two hotels of the opening is full, and both close for the winter. Can one hotel take all the guests of both? Yes: put the guests of the first hotel in the even rooms and those of the second in the odd rooms. What about infinitely many full hotels, one for each natural number? This section shows that the answer is again yes, and that the proof needs a small piece of the axiom of choice.

## Products and finite unions

::: proposition prop:card-product-countable (Products of countable sets)
If $A$ and $B$ are countable, then $A \times B$ is countable.
:::

::: proof
Take injective functions $f \colon A \to \mathbb{N}$ and $g \colon B \to \mathbb{N}$, by @prop:countable-iff-injection. Define $h \colon A \times B \to \mathbb{N}$ by $h(a, b) = \pi(f(a), g(b))$, with the pairing $\pi$ of @prop:card-pairing. If $h(a, b) = h(a', b')$, then $(f(a), g(b)) = (f(a'), g(b'))$ since $\pi$ is injective, so $f(a) = f(a')$ and $g(b) = g(b')$, and hence $a = a'$ and $b = b'$. So $h$ is injective, and $A \times B$ is countable.
:::

::: lean prop:card-product-countable
:::

By induction on $k$, a product $A_1 \times \dots \times A_k$ of countable sets is countable. For example $\mathbb{Z}^3$, the set of points of space with integer coordinates, is countable, and so is $\mathbb{Q}^k$ for each $k$.

::: proposition prop:card-union-two (Unions of two countable sets)
If $A$ and $B$ are countable, then $A \cup B$ is countable.
:::

::: proof
Take injective functions $f \colon A \to \mathbb{N}$ and $g \colon B \to \mathbb{N}$. Define $h \colon A \cup B \to \mathbb{N}$ by
$$ h(x) = \begin{cases} 2 f(x) & \text{if } x \in A, \\ 2 g(x) + 1 & \text{if } x \in B \setminus A. \end{cases} $$
Each element of $A \cup B$ gets exactly one value, since the two cases do not overlap. Let $h(x) = h(y)$. If the value is even, then $x, y \in A$ and $2f(x) = 2f(y)$, so $x = y$. If it is odd, then $x, y \in B$ and $2g(x) + 1 = 2g(y) + 1$, so $x = y$. So $h$ is injective.
:::

::: lean prop:card-union-two
:::

The proof is the winter plan for the two hotels. By induction, a union of finitely many countable sets is countable.

## Countable unions

::: proposition prop:card-countable-union (Countable unions of countable sets)
Let $(A_k)_{k \in \mathbb{N}}$ be a family of countable sets. Then the union $\bigcup_{k \in \mathbb{N}} A_k$ is countable.
:::

::: proof
Let $U = \bigcup_{k} A_k$ and $K = \{k \in \mathbb{N} \mid A_k \neq \varnothing\}$. If $K$ is empty, then $U$ is empty and countable. Otherwise, for each $k \in K$ choose a surjective function $g_k \colon \mathbb{N} \to A_k$; one exists by @prop:countable-iff-injection. Define $G \colon K \times \mathbb{N} \to U$ by $G(k, n) = g_k(n)$. Each $x \in U$ lies in some $A_k$, so $k \in K$, and $x = g_k(n)$ for some $n$. So $G$ is surjective. The set $K \times \mathbb{N}$ is a subset of $\mathbb{N} \times \mathbb{N}$, so it is countable by @prop:card-pairing and @cor:card-subset-countable. Hence $U$ is countable by @cor:card-image-countable.
:::

::: lean prop:card-countable-union
:::

For the hotels: guest $n$ of hotel $k$ goes to the room $\pi(k, n)$. Each room gets at most one guest, and some rooms stay empty when some hotels have only a few guests.

::: remark rem:card-countable-choice (Where the axiom of choice enters)
The proof chooses one surjection $g_k$ for each $k$, so it makes infinitely many choices, and no rule tells us which surjection to take. Each set $A_k$ has many lists, and nothing in the hypothesis picks one. The principle that such a sequence of choices can be made is the axiom of countable choice. It is a weak form of the axiom of choice of Chapter 5. In 1963 Solomon Feferman and Azriel Lévy showed that without any form of choice the usual axioms of sets cannot prove the proposition. They cannot even exclude that $\mathbb{R}$ is a countable union of countable sets. In practice the sets usually come with lists, and then no choice is needed. For example $\mathbb{Q} = \bigcup_{b \geq 1} \{\frac ab \mid a \in \mathbb{Z}\}$, and the list $a \mapsto \frac{z(a)}{b}$ of each piece is given by a formula. Mathematicians, and Lean's Mathlib, accept the axiom of choice, and so does this book. When a proof uses it, we say so.
:::

## Finite lists

::: proposition prop:card-finite-sequences (Finite lists of natural numbers)
Let $L$ be the set of all finite lists $(a_1, \dots, a_k)$ of natural numbers, of any length $k \geq 0$. Then $L$ is countably infinite.
:::

::: proof
Let $p_1 = 2$, $p_2 = 3$, $p_3 = 5, \dots$ be the primes in increasing order. Send the list $(a_1, \dots, a_k)$ to
$$ c(a_1, \dots, a_k) = p_1^{a_1 + 1} \, p_2^{a_2 + 1} \cdots p_k^{a_k + 1} , $$
and the empty list to $c() = 1$. Suppose that two lists have the same value $N$. By the fundamental theorem of arithmetic (@thm:fundamental-theorem-arithmetic), $N$ has only one factorization into primes. The length of the list is the number of primes that divide $N$, which are $p_1, \dots, p_k$, since each exponent $a_i + 1$ is at least 1. The entry $a_i$ is one less than the exponent of $p_i$. So the two lists are equal, and $c$ is injective. Hence $L$ is countable, and it is infinite, since the lists $(n)$ of length 1 already form a copy of $\mathbb{N}$.
:::

::: lean prop:card-finite-sequences
:::

For example $c(2, 0, 1) = 2^3 \cdot 3^1 \cdot 5^2 = 600$, and the number $90 = 2 \cdot 3^2 \cdot 5$ is $c(0, 1, 0)$. The number $10 = 2 \cdot 5$ is not a value of $c$, since 3 does not divide it, and that is allowed: $c$ is injective, not surjective. The exponents are $a_i + 1$ and not $a_i$ so that a zero entry still leaves its prime in the factorization, and the lists $(1)$ and $(1, 0)$ get different numbers, $4$ and $12$.

The proposition has many consequences. Each finite text is a finite list of letters, and the letters of any finite alphabet can be numbered. So the set of all finite texts in any finite alphabet is countable. This includes all books, all proofs and all computer programs that anyone can ever write.

::: example ex:card-polynomials (Polynomials with integer coefficients)
A polynomial $c_0 + c_1 x + \dots + c_k x^k$ with integer coefficients is given by the list $(c_0, \dots, c_k)$ of its coefficients. With the bijection $z \colon \mathbb{N} \to \mathbb{Z}$ of @ex:card-integers, these lists correspond to lists of natural numbers. So the set $\mathbb{Z}[x]$ of polynomials with integer coefficients is countable. @exr:card-algebraic-countable uses this to show that the numbers that are roots of such polynomials form a countable set.
:::

::: pitfall pit:card-infinite-product
The products of this section have finitely many factors. The set of all infinite sequences of natural numbers, an infinite product $\mathbb{N} \times \mathbb{N} \times \cdots$, is not countable, and neither is the set of infinite sequences of 0s and 1s. The next section proves this. Finite lists are countable; infinite sequences are not.
:::

::: pitfall pit:card-union-uncountable-index
@prop:card-countable-union is about a family indexed by $\mathbb{N}$. A union of uncountably many sets with one element each can be uncountable: $\mathbb{R} = \bigcup_{x \in \mathbb{R}} \{x\}$.
:::

::: check chk:card-unions
1. Compute the room of guest 2 of hotel 3 in the winter plan with countably many hotels.
2. Find the list $(a_1, \dots, a_k)$ with $c(a_1, \dots, a_k) = 2^2 \cdot 3^4 \cdot 5 = 1620$.
3. Why is the set of points of the plane with rational coordinates countable?
:::
