---
title: Terms and term operations
---

::: definition def:hsp-term-algebra (Term algebra) {lean="none: Mathlib has FirstOrder.Language.Term at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $X$ be a nonempty set, disjoint from the set of the symbols of $\mathcal{L}$. The *terms over* $X$ are the terms of @def:fol-term with variables in $X$. Each $x \in X$ and each constant symbol is a term. Also $F(t_1, \dots, t_n)$ is a term when $F$ is an $n$-ary operation symbol and $t_1, \dots, t_n$ are terms. The **term algebra** $T(X)$ has the terms over $X$ as its elements, with
$$ F^{T(X)}(t_1, \dots, t_n) = F(t_1, \dots, t_n) . $$
:::

We need $X \ne \varnothing$: when $\mathcal{L}$ has no constant symbol, there are no terms over $\varnothing$, and an algebra is nonempty. The proof of @thm:fol-unique-readability uses nothing about the variables except that they are not symbols of $\mathcal{L}$. So each term over $X$ is a variable, a constant symbol or $F(t_1, \dots, t_n)$, in exactly one way. The set $X$ generates $T(X)$, since each subuniverse that contains $X$ contains each term, by induction on terms. Each term contains finitely many variables, again by induction.

We fix the countably infinite set $X_\omega = \{x_1, x_2, \dots\}$ of variables, and we write $X_n = \{x_1, \dots, x_n\}$. The letters $x$, $y$ and $z$ denote distinct members of $X_\omega$.

::: lemma lem:hsp-term-universal (Maps out of the term algebra) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $A$ be an algebra and $f \colon X \to A$ a map. Exactly one homomorphism $h \colon T(X) \to A$ agrees with $f$ on $X$.
:::

::: proof
Define $h$ by recursion on terms: $h(x) = f(x)$ for $x \in X$, $h(c) = c^A$ for each constant symbol $c$, and
$$ h(F(t_1, \dots, t_n)) = F^A(h(t_1), \dots, h(t_n)) . $$
Unique readability makes this a definition, as in @prop:fol-term-value. The last clause says that $h$ is a homomorphism. If two homomorphisms agree on $X$, the set where they agree is a subuniverse that contains $X$. So it is $T(X)$.
:::

::: definition def:hsp-term-operation (Term operation) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $t \in T(X_n)$ and let $A$ be an algebra. The **term operation** $t^A \colon A^n \to A$ sends $(a_1, \dots, a_n)$ to $h(t)$, where $h \colon T(X_n) \to A$ is the homomorphism with $h(x_i) = a_i$ for all $i$.
:::

So $x_i^A$ is the projection $(a_1, \dots, a_n) \mapsto a_i$, and $F(t_1, \dots, t_k)^A(a) = F^A(t_1^A(a), \dots, t_k^A(a))$. For $n \leq m$ we also read $t$ as a member of $T(X_m)$, and then $t^A$ ignores its last $m - n$ arguments. In the group $(\mathbb{Z}, +, -, 0)$ the term $x_1 + (-x_2 + x_3)$ gives the operation $(a, b, c) \mapsto a - b + c$. @fig:hsp-term-tree computes a term operation of the group $\mathbb{Z}/5$ on a tree.

::: figure fig:hsp-term-tree {fig=a14-hsp-term-tree width=0.6}
The group term $x \cdot (y^{-1} \cdot z)$ as a tree. Its value in the group $\mathbb{Z}/5$, written additively, at $x = 1$, $y = 2$, $z = 4$ is computed from the leaves up, as in @lem:hsp-term-universal.
:::

::: proposition prop:hsp-term-preserved (Term operations and the constructions) {lean="none: Mathlib has FirstOrder.Language.HomClass.realize_term at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $t \in T(X_n)$, let $A$ be an algebra and $a_1, \dots, a_n \in A$.

1. For each homomorphism $g \colon A \to B$, $g(t^A(a_1, \dots, a_n)) = t^B(g(a_1), \dots, g(a_n))$.
2. For each $\theta \in \operatorname{Con} A$ and $b_1, \dots, b_n \in A$ with $a_i \mathrel{\theta} b_i$ for all $i$, $t^A(a_1, \dots, a_n) \mathrel{\theta} t^A(b_1, \dots, b_n)$.
3. In a product $\prod_{i \in I} A_i$, $t(a^1, \dots, a^n)_i = t^{A_i}(a^1_i, \dots, a^n_i)$ for each $i \in I$.
4. If $B$ is a subalgebra of $A$ and $a_1, \dots, a_n \in B$, then $t^B(a_1, \dots, a_n) = t^A(a_1, \dots, a_n)$.
5. For each nonempty $Y \subseteq A$, $\operatorname{Sg}^A(Y)$ is the set of the values $h(t)$, where $t \in T(X_\omega)$ and $h \colon T(X_\omega) \to A$ is a homomorphism with $h(X_\omega) \subseteq Y$.
:::

::: proof
(1) Let $h \colon T(X_n) \to A$ send $x_i$ to $a_i$. Then $g \circ h$ is a homomorphism that sends $x_i$ to $g(a_i)$, so $g(h(t)) = t^B(g(a_1), \dots, g(a_n))$ by @lem:hsp-term-universal.

(2) Apply (1) to the natural map $\nu_\theta \colon A \to A/\theta$. Both sides have the image $t^{A/\theta}(a_1/\theta, \dots, a_n/\theta)$.

(3) Apply (1) to the projection $\pi_i$. (4) Apply (1) to the inclusion map of $B$ into $A$.

(5) Let $S$ be the set of these values. Each $y \in Y$ is in $S$: take $t = x_1$ and $h$ with $h(x_i) = y$ for all $i$. For a homomorphism $h$ with $h(X_\omega) \subseteq Y$, the set $h^{-1}(\operatorname{Sg}^A(Y))$ is a subuniverse of $T(X_\omega)$ that contains $X_\omega$. So it is all of $T(X_\omega)$, and $S \subseteq \operatorname{Sg}^A(Y)$. It remains to show that $S$ is a subuniverse. Let $F$ be $k$-ary and $h_j(t_j) \in S$ for $j = 1, \dots, k$. Let $\sigma_j$ be the endomorphism of $T(X_\omega)$ with $\sigma_j(x_i) = x_{k(i - 1) + j}$. Let $h$ be the homomorphism with $h(x_{k(i - 1) + j}) = h_j(x_i)$. Then $h \circ \sigma_j$ and $h_j$ agree on $X_\omega$, so they are equal. Hence
$$ h(F(\sigma_1(t_1), \dots, \sigma_k(t_k))) = F^A(h_1(t_1), \dots, h_k(t_k)) , $$
and this value is in $S$. For $k = 0$ the value $c^A$ is $h(c)$ for any $h$ into $Y$.
:::

By (5), each element of a subalgebra generated by $Y$ is the value of one term at finitely many elements of $Y$.

::: check chk:hsp-terms

1. Which binary operations on $\mathbb{Z}$ are term operations of the group $(\mathbb{Z}, +, -, 0)$? Is $(a, b) \mapsto a$ one of them?
2. Find $\operatorname{Sg}(\{2, 3\})$ in the algebra $(\mathbb{N}, +)$.
:::
