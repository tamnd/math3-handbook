---
title: The number of countable models
---

Let $I(T, \aleph_0)$ be the number of countable infinite models of $T$ up to isomorphism. Section 8.6 decided when it is $1$. Section 8.5 gave $\operatorname{ACF}_0$ with $\aleph_0$ countable models. This section finds a theory with exactly three, and it proves that no complete theory has exactly two.

## Ehrenfeucht's example

::: proposition prop:omty-ehrenfeucht (Three countable models)
Let $\mathcal{L} = \{<, c_0, c_1, c_2, \dots\}$ and let $T$ be the theory of dense orders without endpoints together with the sentences $c_i < c_{i+1}$ for $i \in \mathbb{N}$. Then $T$ is complete and small, and $I(T, \aleph_0) = 3$. The models are:

1. $\mathfrak{M}_a$: the rational line with $c_i = i$, in which the constants are cofinal; it is the prime model;
2. $\mathfrak{M}_b$: the order $\mathbb{Q} \setminus \{1\}$ with $c_i = 1 - 2^{-i}$, in which the constants are bounded and have no least upper bound; it is the saturated model;
3. $\mathfrak{M}_c$: the rational line with $c_i = 1 - 2^{-i}$, in which the constants have the least upper bound $1$; it is neither prime nor saturated.
:::

::: proof
*Completeness.* Let $T_m$ be the theory of dense orders without endpoints with $c_0 < \dots < c_m$, in the language with these constants. In a countable model the constants cut the order into $m + 2$ open intervals, and each of them is a countable dense order without endpoints. By Cantor's theorem (@thm:dfn-cantor) the intervals of two models are isomorphic one by one, and the isomorphisms with the constants fit together. So $T_m$ is $\aleph_0$-categorical without finite models, and it is complete by @thm:mstr-vaught. A sentence of $\mathcal{L}$ mentions finitely many constants, so some $T_m \subseteq T$ decides it.

*Three models.* Let $\mathfrak{M}$ be a countable model, let $L$ be the set of the elements below some $c_i$, and let $U = M \setminus L$. Exactly one of three cases holds: $U = \emptyset$; $U \neq \emptyset$ and $U$ has no least element; $U$ has a least element $s$. As above, the parts of $L$ between the constants are copies of $\mathbb{Q}$. In the second case $U$ is a countable dense order without endpoints, and in the third case so is $U \setminus \{s\}$. By Cantor's theorem two models in the same case are isomorphic. An isomorphism keeps the constants, so it keeps the case. The models $\mathfrak{M}_a$, $\mathfrak{M}_b$ and $\mathfrak{M}_c$ are in the three cases.

*Types.* By @thm:dfn-dlo-qe a formula $\varphi(x, c)$ with constants is equivalent modulo $T$ to a formula without quantifiers. So the type of a tuple $a$ is fixed by the order of the $a_k$ among themselves and by the place of each $a_k$. Each $a_k$ is equal to some $c_i$, lies between $c_i$ and $c_{i+1}$, lies below $c_0$, or lies above all $c_i$. There are countably many such choices, so $T$ is small. If all $a_k$ lie below $c_m$, then the places with respect to $c_0, \dots, c_m$ give all the places, since $c_m < c_j$ for $j > m$. So in $\mathfrak{M}_a$ one formula isolates the type of each tuple, and $\mathfrak{M}_a$ is atomic and prime by @thm:omty-prime-atomic.

The type $q(x) = \{c_i < x : i \in \mathbb{N}\}$ is realized in $\mathfrak{M}_b$ and $\mathfrak{M}_c$, and $\mathfrak{M}_a$ omits it, so it is not isolated, and $\mathfrak{M}_b, \mathfrak{M}_c$ are not prime. In $\mathfrak{M}_c$ the set $r(x) = q(x) \cup \{x < 1\}$ is a partial type over $\{1\}$, since $c_{m+1}$ satisfies its finite parts. Each $x < 1$ in $\mathfrak{M}_c$ is below some $c_i$, so $\mathfrak{M}_c$ omits $r$ and is not saturated. The small theory $T$ has a countable saturated model by @thm:omty-small, so it is $\mathfrak{M}_b$.
:::

@fig:omty-ehrenfeucht draws the three models.

::: figure fig:omty-ehrenfeucht {fig=f8-omty-ehrenfeucht width=0.9}
The three countable models of Ehrenfeucht's theory. In the top line the constants $c_0 < c_1 < \cdots$ go up through the whole order. In the middle line they stop below a gap with elements above it. In the bottom line they have a least upper bound $s$.
:::

## The number is never two

The proof of the next theorem uses @cor:omty-not-small of Section 8.8 for theories that are not small. The proof of that corollary does not use the theorem, so the order of the proofs has no circle.

::: theorem thm:omty-never-two (Vaught: never exactly two)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory with infinite models. Then $I(T, \aleph_0) \neq 2$.
:::

::: proof
Suppose that $I(T, \aleph_0) = 2$. If $T$ is not small, then $I(T, \aleph_0) = 2^{\aleph_0}$ by @cor:omty-not-small. So $T$ is small. It has a prime model $\mathfrak{M}$ by @cor:omty-no-prime-many, and a countable saturated model $\mathfrak{N}$ by @thm:omty-small. Since $T$ is not $\aleph_0$-categorical, $\mathfrak{M} \not\cong \mathfrak{N}$, so these are the two countable models. By @thm:omty-ryll-nardzewski some $p \in S_n(T)$ is not isolated, and some $S_m(T)$ is infinite. The saturated model $\mathfrak{N}$ realizes $p$ by a tuple $a$.

Let $d = (d_1, \dots, d_n)$ be new constants and $T_a = \operatorname{Th}(\mathfrak{N}, a)$ in $\mathcal{L}(d)$, where $d$ names $a$. It is complete and has infinite models. As in Section 8.5, $q \mapsto q^\flat$ maps $S_k(T_a)$ injectively into $S_{n+k}(T)$, so $T_a$ is small. Let $\mathfrak{K}'$ be a prime model of $T_a$, and let $\mathfrak{K}$ be its reduct to $\mathcal{L}$, the same structure without the names $d$. Then $\mathfrak{K}$ is a countable model of $T$, and it realizes $p$ by $d^{\mathfrak{K}'}$. The atomic model $\mathfrak{M}$ omits $p$, so $\mathfrak{K} \cong \mathfrak{N}$, and $\mathfrak{K}$ is saturated.

Then $\mathfrak{K}'$ is saturated too. Indeed, let $A \subseteq K$ be finite. An $\mathcal{L}(d)$-formula over $A$ is an $\mathcal{L}$-formula over $A \cup \{d^{\mathfrak{K}'}_1, \dots, d^{\mathfrak{K}'}_n\}$, so a $1$-type over $A$ in $\mathfrak{K}'$ is a type over a finite set in $\mathfrak{K}$, and $\mathfrak{K}$ realizes it.

Now count the types of $T_a$. Each $p' \in S_m(T)$ is realized in $\mathfrak{N}$ by some $c$, and the type of $c$ in $(\mathfrak{N}, a)$ contains $p'$. So $\lvert S_m(T_a) \rvert \geq \lvert S_m(T) \rvert$, and $S_m(T_a)$ is infinite. By @thm:omty-ryll-nardzewski some type $q$ of $T_a$ is not isolated. The atomic model $\mathfrak{K}'$ omits $q$, and the saturated model $\mathfrak{K}'$ realizes $q$ by the lemma of Chapter 7 that passes from one variable to many. This is a contradiction.
:::

@fig:omty-never-two shows the three models of the proof.

::: figure fig:omty-never-two {fig=f8-omty-never-two width=0.85}
The models of the proof. The prime model $\mathfrak{M}$ omits the type $p$. The model $\mathfrak{K}$ is prime over a realization $a$ of $p$, so it realizes $p$ and omits a type $q$ over $a$. The saturated model $\mathfrak{N}$ realizes both. So $\mathfrak{K}$ is a third model.
:::

For each $n \geq 3$ some complete theory has exactly $n$ countable models, by a change of Ehrenfeucht's example (@exr:omty-exactly-n).

::: check chk:omty-number

1. In $\mathfrak{M}_c$, find an element whose type over $\emptyset$ is not realized in $\mathfrak{M}_a$.
2. Which of the three models of @prop:omty-ehrenfeucht embed elementarily into which?
3. In the proof of @thm:omty-never-two, why is $T_a$ complete?
:::
