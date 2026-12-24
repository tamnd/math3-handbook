---
title: Exercises
---

::: exercise exr:dfn-small-definable {level=1}
1. Show that each subset of $\{0, 1, 2, 3\}$ is definable in $(\{0, 1, 2, 3\}, <)$.
2. Let $C_4$ be the graph with vertices $0, 1, 2, 3$ and an edge between $i$ and $i + 1$ modulo $4$. Show that $\emptyset$ and $\{0, 1, 2, 3\}$ are the only subsets that are definable in $C_4$. Hint: @thm:dfn-automorphism.
3. Which subsets of the vertices of $C_4$ are definable with the vertex $0$ as a parameter?
:::

::: exercise exr:dfn-which-complete {level=1}
Which of these theories are complete? Give a reason for each answer.

1. $\operatorname{Th}(\mathbb{Z}, <)$.
2. The theory of linear orders.
3. $\operatorname{Cn}(\{ \forall x \, \forall y \, (x = y) \})$ in the empty language.
4. $\operatorname{Cn}(\emptyset)$ in the empty language.
5. $\mathrm{ACF}_3$.
6. The theory of fields of characteristic $0$.
:::

::: exercise exr:dfn-two-rounds {level=1}
Play the Ehrenfeucht-Fraïssé game on $(\mathbb{Z}, <)$ and $(\mathbb{Q}, <)$.

1. Give a strategy with which Duplicator wins the game of $2$ rounds.
2. Give a strategy with which Spoiler wins the game of $3$ rounds.
3. Find a sentence of quantifier rank $3$ that is true in one structure and false in the other, and compare it with the moves of Spoiler.
:::

::: exercise exr:dfn-real-order {level=2}
Show that the sets $\{0\}$ and $\{1\}$ and the relation $\{ (a, b) : a \leq b \}$ are definable in $(\mathbb{R}, +, \cdot)$. Hint: a real number is $\geq 0$ exactly when it is a square. Deduce that each automorphism of $(\mathbb{R}, +, \cdot)$ keeps the order.
:::

::: exercise exr:dfn-evens-z {level=2}
Show that the set of even numbers is not definable without parameters in $(\mathbb{Z}, <)$, and that it is definable without parameters in $(\mathbb{Z}, +)$. Which subsets of $\mathbb{Z}$ are definable without parameters in $(\mathbb{Z}, <)$?
:::

::: exercise exr:dfn-infinite-sets {level=2}
Let $\mathcal{L}$ be the empty language, so that a structure is a nonempty set and formulas use only $=$. Let $T = \operatorname{Cn}(\{ \lambda_n : n \geq 1 \})$, where $\lambda_n$ says that there are at least $n$ elements. Show that $T$ is categorical in each infinite size, and that $T$ is complete. Describe $\operatorname{Th}(\mathbb{N})$ in this language.
:::

::: exercise exr:dfn-z-plus-z {level=2}
Let $\mathbb{Z} + \mathbb{Z}$ be the order on $\{0, 1\} \times \mathbb{Z}$ in which $(i, a) < (j, b)$ when $i < j$, or $i = j$ and $a < b$. It is two copies of $(\mathbb{Z}, <)$, one after the other. Show that Duplicator wins the game of $n$ rounds on $(\mathbb{Z}, <)$ and $\mathbb{Z} + \mathbb{Z}$ for each $n$. Hint: adapt the distance strategy of @prop:dfn-linear-orders-rank, and treat two points of different copies as far apart. Deduce that $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: exercise exr:dfn-finite-structure {level=2}
Let $\mathcal{L}$ be a finite language and $\mathfrak{A}$ a finite structure. Find a sentence $\sigma$ such that a structure $\mathfrak{B}$ satisfies $\sigma$ if and only if $\mathfrak{B} \cong \mathfrak{A}$. Deduce that each model of $\operatorname{Th}(\mathfrak{A})$ is isomorphic to $\mathfrak{A}$, and that two finite structures that are elementarily equivalent are isomorphic.
:::

::: exercise exr:dfn-z-not-categorical {level=2}
Show that $\operatorname{Th}(\mathbb{Z}, <)$ is not countably categorical. Hint: use @exr:dfn-z-plus-z. Why does this not contradict the fact that $\operatorname{Th}(\mathbb{Z}, <)$ is complete?
:::

::: exercise exr:dfn-compute {level=2 compute=true}
With `Winner`, `Rank` and `Table` of examples/F2/efgame, compute the largest $n \leq 4$ for which Duplicator wins the game of $n$ rounds on $L_m$ and $L_k$, for $1 \leq m, k \leq 9$. Print the table and find a formula for the entry at $(m, k)$ when $m \neq k$. Compare it with @prop:dfn-linear-orders-rank and @exr:dfn-linear-orders-sharp. Then compute the winner of the game of $2$ rounds on the path with $4$ vertices and the cycle $C_4$, as graphs.
:::

::: exercise exr:dfn-embed-q {level=3}
Let $(A, <)$ be a countable linear order. Show that there is an injective map $h \colon A \to \mathbb{Q}$ with $a < a'$ if and only if $h(a) < h(a')$. Hint: use only the forth steps of the proof of @thm:dfn-cantor.
:::

::: exercise exr:dfn-dlo-completions {level=3}
Let $T_0$ be the theory of dense linear orders with at least two elements, with no condition on endpoints.

1. Show that a countable model of $T_0$ is isomorphic to one of $\mathbb{Q} \cap (0, 1)$, $\mathbb{Q} \cap [0, 1)$, $\mathbb{Q} \cap (0, 1]$ and $\mathbb{Q} \cap [0, 1]$.
2. Deduce that $T_0$ has exactly four complete extensions, and give a sentence that singles out each one.
:::

::: exercise exr:dfn-linear-orders-sharp {level=3}
Let $L_m$ be the order $\{1, \dots, m\}$ as in @prop:dfn-linear-orders-rank. Show that if $m < 2^n - 1$ and $m \neq k$, then Spoiler wins the game of $n$ rounds on $L_m$ and $L_k$. Hint: add the points $0$ and $m + 1$ as in the proof of @prop:dfn-linear-orders-rank. Prove by induction on $n$: if two intervals $[u, v]$ and $[u', v']$ with ends matched have lengths $g = v - u$ and $g' = v' - u'$ with $g \neq g'$ and $\min(g, g') < 2^n$, then Spoiler wins $n$ rounds played inside them. In the step, let Spoiler play in the longer interval.
:::

::: exercise exr:dfn-infinite-sets-qe {level=3}
Let $T$ be the theory of @exr:dfn-infinite-sets. Show that $T$ has quantifier elimination. Hint: as in @lem:dfn-qe-one, it suffices to remove $\exists y$ from a conjunction of formulas $y = x_i$ and $\neg y = x_i$. Deduce that the definable subsets of an infinite set, with parameters, are the finite sets and their complements.
:::

::: exercise exr:dfn-ax-frobenius {level=3}
Let $p$ be a prime.

1. Find a sentence that is true in $\mathrm{ACF}_2$ and false in $\mathbb{C}$. So in @lem:dfn-lefschetz, "infinitely many primes" cannot be replaced by "one prime".
2. Show that $x \mapsto x^p$ is an injective map of $K_p$ to itself. Hint: $(a - b)^p = a^p - b^p$ in characteristic $p$. Deduce from @lem:dfn-ax-closure that each element of $K_p$ has a $p$-th root.
3. Let $\mathbb{F}_p(t)$ be the field of rational functions in $t$ with coefficients in $\mathbb{F}_p$. Show that $x \mapsto x^p$ is injective on $\mathbb{F}_p(t)$ and that $t$ is not in its image.
:::

::: exercise exr:dfn-vaught {level=4 source=vaught1954}
Read the statement of the test in [@vaught1954] and compare its hypotheses with @thm:dfn-vaught. Use the test to prove the following. Let $\mathcal{L} = \{<, P\}$ with $P$ a unary relation symbol, and let $T$ say that $<$ is a dense linear order without endpoints. Let $T$ also say that between any two elements there is an element in $P$ and an element not in $P$. Show that $T$ is countably categorical, by a back-and-forth argument that keeps $P$, and that $T$ is complete.
:::

::: exercise exr:dfn-ehrenfeucht {level=4 source=ehrenfeucht1961}
[@ehrenfeucht1961] proves elementary equivalence by games. Use @thm:dfn-ef to prove two results in this way.

1. Any two dense linear orders without endpoints are elementarily equivalent, with no use of @thm:dfn-cantor.
2. Let $\mathbb{N} + \mathbb{Z}$ be a copy of $(\mathbb{N}, <)$ followed by a copy of $(\mathbb{Z}, <)$. Show that $(\mathbb{N}, <) \equiv \mathbb{N} + \mathbb{Z}$. This is the order type of a nonstandard model of arithmetic up to its first infinite block, and Chapter 10 returns to it.
:::

::: exercise exr:dfn-langford {level=4 source=langford1926}
[@langford1926] eliminates quantifiers for dense orders. Carry the method over to orders with endpoints. Let $T$ be the theory of dense linear orders with a least element and a greatest element, in the language $\{<, b, e\}$ with constants $b$ and $e$ for the two endpoints. Show that $T$ has quantifier elimination, by the method of @alg:dfn-dlo-qe with $b$ and $e$ as extra bounds. Show that without the constants, the formula $\forall y \, (x = y \vee x < y)$ is not equivalent in $T$ to a formula without quantifiers.
:::
