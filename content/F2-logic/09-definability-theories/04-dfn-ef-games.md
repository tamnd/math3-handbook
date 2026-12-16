---
title: Ehrenfeucht-Fraïssé games
---

Elementary equivalence asks whether two structures satisfy the same sentences. There are infinitely many sentences, so we cannot check them one at a time. This section replaces the sentences by a game between two players, and counts the quantifiers of a sentence by the rounds of the game. In this section the language $\mathcal{L}$ has relation symbols only, so that its terms are variables.

## Quantifier rank

::: definition def:dfn-quantifier-rank (Quantifier rank)
The **quantifier rank** of a formula $\varphi$ is its quantifier depth $\operatorname{qd}(\varphi)$ of Chapter 5: the largest number of nested quantifiers. We write $\mathfrak{A} \equiv_n \mathfrak{B}$ when $\mathfrak{A}$ and $\mathfrak{B}$ satisfy the same sentences of quantifier rank at most $n$.
:::

So $\mathfrak{A} \equiv \mathfrak{B}$ exactly when $\mathfrak{A} \equiv_n \mathfrak{B}$ for each $n$. The sentence $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ has rank $3$. The sentence $(\exists x \, P(x) \wedge \exists y \, \neg P(y))$ has rank $1$, since its quantifiers are side by side, not nested.

::: lemma lem:dfn-finitely-many (Finitely many formulas of each rank)
Let $\mathcal{L}$ be finite and relational, and let $k, n \geq 0$. Up to logical equivalence there are finitely many formulas of rank at most $n$ with free variables among $x_1, \dots, x_k$.
:::

::: proof
By induction on $n$. For $n = 0$, there are finitely many atomic formulas in $x_1, \dots, x_k$, since $\mathcal{L}$ is finite and each term is a variable. Let there be $m$ of them. A formula with no quantifiers is a propositional combination of them, and its truth value depends only on the truth values of the $m$ atoms. So there are at most $2^{2^m}$ such formulas up to equivalence, by the argument of @thm:bool-normal-form.

For $n + 1$, a formula of rank at most $n + 1$ is a propositional combination of atomic formulas and of formulas $\exists y \, \psi$ and $\forall y \, \psi$ with $\psi$ of rank at most $n$. By @prop:fol-renaming we may take $y = x_{k + 1}$. By induction there are finitely many such $\psi$ in $x_1, \dots, x_{k + 1}$ up to equivalence, so finitely many formulas $\exists x_{k + 1} \, \psi$ and $\forall x_{k + 1} \, \psi$. Their propositional combinations are again finitely many up to equivalence.
:::

## The game

Let $\mathfrak{A}$ and $\mathfrak{B}$ be $\mathcal{L}$-structures and $n \geq 0$. The game of $n$ rounds has two players, *Spoiler* and *Duplicator*. In each round Spoiler chooses one of the structures and an element of it, and Duplicator answers with an element of the other structure. After $n$ rounds there are elements $a_1, \dots, a_n \in A$ and $b_1, \dots, b_n \in B$, where $a_i$ and $b_i$ were chosen in round $i$. Spoiler tries to show a difference between the structures, and Duplicator tries to hide it.

A map $p$ from a finite set $\{a_1, \dots, a_k\} \subseteq A$ to $B$ with $p(a_i) = b_i$ is a *partial isomorphism* when two conditions hold. First, $a_i = a_j$ holds exactly when $b_i = b_j$. Second, $\mathfrak{A} \models R[a_{i_1}, \dots, a_{i_r}]$ holds exactly when $\mathfrak{B} \models R[b_{i_1}, \dots, b_{i_r}]$, for each relation symbol $R$ of arity $r$ and all indices. Put another way, $a_1, \dots, a_k$ and $b_1, \dots, b_k$ satisfy the same atomic formulas in $x_1, \dots, x_k$.

::: definition def:dfn-ef-game (Ehrenfeucht-Fraïssé game)
In the **Ehrenfeucht-Fraïssé game** of $n$ rounds on $\mathfrak{A}$ and $\mathfrak{B}$, Duplicator wins a play when $a_i \mapsto b_i$ is a partial isomorphism at the end. For $a \in A^k$ and $b \in B^k$, Duplicator *wins from* $(a, b)$ *with* $n$ *rounds left* when:

1. the map $a_i \mapsto b_i$ is a partial isomorphism; and
2. if $n > 0$, then for each $a' \in A$ there is $b' \in B$, and for each $b' \in B$ there is $a' \in A$, such that Duplicator wins from $(a a', b b')$ with $n - 1$ rounds left.

Here $a a'$ is the tuple $a$ followed by $a'$. Duplicator *wins the game* of $n$ rounds when Duplicator wins from the empty position with $n$ rounds left, and we write $\mathfrak{A} \sim_n \mathfrak{B}$.
:::

The second clause says what a winning strategy for Duplicator is: an answer to each move of Spoiler that keeps a won position. A restriction of a partial isomorphism is a partial isomorphism, so the check of clause 1 at each round adds nothing beyond the check at the end.

::: theorem thm:dfn-ef (Ehrenfeucht-Fraïssé theorem)
Let $\mathfrak{A}$ and $\mathfrak{B}$ be structures for a relational language, $a \in A^k$, $b \in B^k$ and $n \geq 0$.

1. If Duplicator wins from $(a, b)$ with $n$ rounds left, then $\mathfrak{A} \models \varphi[a]$ if and only if $\mathfrak{B} \models \varphi[b]$, for each formula $\varphi(x_1, \dots, x_k)$ of rank at most $n$.
2. If $\mathcal{L}$ is finite, the converse holds.

In particular, $\mathfrak{A} \sim_n \mathfrak{B}$ implies $\mathfrak{A} \equiv_n \mathfrak{B}$, and for a finite relational language the two are equivalent.
:::

::: proof
Both parts go by induction on $n$. For $n = 0$, the formulas of rank $0$ are the propositional combinations of atomic formulas, and the condition of a partial isomorphism says that $a$ and $b$ satisfy the same atomic formulas.

Part 1, step to $n + 1$. Let Duplicator win from $(a, b)$ with $n + 1$ rounds left. The formulas $\varphi$ on which $a$ and $b$ agree are closed under the connectives. So it suffices to treat atomic formulas, which clause 1 handles, and formulas $\exists y \, \psi$ and $\forall y \, \psi$ with $\psi$ of rank at most $n$. By @prop:fol-renaming we may take $y = x_{k + 1}$. Let $\mathfrak{A} \models \exists x_{k + 1} \, \psi [a]$, with a witness $a'$. Let Spoiler play $a'$, and let $b'$ be the winning answer. By induction, $\mathfrak{B} \models \psi[b b']$, so $\mathfrak{B} \models \exists x_{k + 1} \, \psi [b]$. The direction from $\mathfrak{B}$ to $\mathfrak{A}$ is the same with the structures exchanged, and $\forall x_{k + 1} \, \psi$ is equivalent to $\neg \exists x_{k + 1} \, \neg \psi$.

Part 2, step to $n + 1$. Let $a$ and $b$ satisfy the same formulas of rank at most $n + 1$. Clause 1 holds by the case of rank $0$. Let Spoiler play $a' \in A$. By @lem:dfn-finitely-many choose finitely many formulas $\varphi_1, \dots, \varphi_r$ of rank at most $n$ in $x_1, \dots, x_{k + 1}$ such that each such formula is equivalent to one of them. Let $\theta$ be the conjunction of the $\varphi_i$ with $\mathfrak{A} \models \varphi_i[a a']$ and the $\neg \varphi_i$ with $\mathfrak{A} \not\models \varphi_i[a a']$. Then $\theta$ has rank at most $n$ and $\mathfrak{A} \models \exists x_{k + 1} \, \theta [a]$. This formula has rank at most $n + 1$, so $\mathfrak{B} \models \exists x_{k + 1} \, \theta [b]$, with a witness $b'$. Then $a a'$ and $b b'$ satisfy the same $\varphi_i$, so they satisfy the same formulas of rank at most $n$. By induction Duplicator wins from $(a a', b b')$ with $n$ rounds left. A move of Spoiler in $\mathfrak{B}$ is handled in the same way.
:::

Part 1 needs no finiteness, so it applies to infinite languages and to infinite structures. To show that two structures are elementarily equivalent, it suffices to give Duplicator a winning strategy for each $n$.

## Finite linear orders

For $m \geq 1$ let $L_m$ be the linear order $(\{1, \dots, m\}, <)$. The next result says that large finite orders cannot be told apart by sentences of small rank.

::: proposition prop:dfn-linear-orders-rank (Large finite orders look alike)
Let $n \geq 0$, and let $m, k \geq 2^n - 1$. Then $L_m \equiv_n L_k$.
:::

::: proof
By @thm:dfn-ef it suffices to give Duplicator a winning strategy for $n$ rounds. Add to $L_m$ two extra points $0$ and $m + 1$, and to $L_k$ the points $0$ and $k + 1$, and treat them as chosen before the game, with $0$ matched to $0$ and $m + 1$ to $k + 1$. Let $d(u, v) = |u - v|$. Duplicator keeps the following property after round $i$, for any two chosen points $u, v$ of $L_m$ with partners $u', v'$:
$$
u < v \iff u' < v' , \qquad \text{and} \qquad d(u, v) = d(u', v') \ \text{ or both are at least } 2^{n - i} .
$$
Before round $1$ it holds, since $d(0, m + 1) = m + 1 \geq 2^n$ and $d(0, k + 1) \geq 2^n$.

Let the property hold after round $i$, and let Spoiler choose $x$ in $L_m$ in round $i + 1$. The case of $L_k$ is symmetric. Let $e = 2^{n - i - 1}$. If $x$ was chosen before, Duplicator answers with its partner. Otherwise let $u < x < v$ be the nearest chosen points on each side of $x$, with partners $u' < v'$.

- If $d(u, v) = d(u', v')$, answer $x' = u' + (x - u)$.
- Otherwise both are at least $2e$. If $d(u, x) < e$, answer $x' = u' + d(u, x)$. If $d(x, v) < e$, answer $x' = v' - d(x, v)$. If both are at least $e$, answer $x' = u' + e$.

In each case $u' < x' < v'$, and the distances from $x'$ to $u'$ and $v'$ match those from $x$ to $u$ and $v$ or are at least $e$. For example, in the second case $d(x', v') = d(u', v') - d(u, x) \geq 2e - e$. The point $x'$ lies between the partners of the nearest neighbours of $x$, so it has the same position as $x$ relative to all chosen points. For a chosen point $w > v$ with partner $w'$, $d(x, w) = d(x, v) + d(v, w)$ and $d(x', w') = d(x', v') + d(v', w')$. In each pair of summands the two members are equal or both at least $e$, so the sums are equal or both at least $e$. Points below $u$ are treated in the same way. So the property holds after round $i + 1$. After round $n$ the bound is $2^0 = 1$. Two points at distance at least $1$ are different, so the chosen points are equal exactly when their partners are, and the order is kept. So the map is a partial isomorphism.
:::

The bound $2^n - 1$ is sharp. If $m < 2^n - 1$ and $m \neq k$, Spoiler wins the game of $n$ rounds on $L_m$ and $L_k$, by halving the gaps (@exr:dfn-linear-orders-sharp). @fig:dfn-ef-game shows a game of three rounds on $L_8$ and $L_9$.

::: figure fig:dfn-ef-game {fig=f2-dfn-ef-game width=0.95}
A game of three rounds on $L_8$ (top) and $L_9$ (bottom), with Duplicator playing the strategy of @prop:dfn-linear-orders-rank. The end points $0$ and $m + 1$ are drawn hollow. Round 1: Spoiler plays $4$ in $L_8$, and Duplicator answers $4$. Round 2: Spoiler plays $7$ in $L_9$, at distance at least $2$ from both neighbours, and Duplicator answers $4 + 2 = 6$. Round 3: Spoiler plays $5$ in $L_8$, and Duplicator answers $5$. The matched pairs have the same order, so Duplicator wins.
:::

::: proposition prop:dfn-even-not-definable (Evenness is not first-order)
There is no sentence $\sigma$ of $\{<\}$ such that, for each $m \geq 1$, $L_m \models \sigma$ if and only if $m$ is even.
:::

::: proof
Let $\sigma$ have rank $n$. By @prop:dfn-linear-orders-rank, $L_{2^n}$ and $L_{2^n + 1}$ satisfy the same sentences of rank at most $n$, so $\sigma$ is true in both or in neither. One of the two sizes is even and the other is odd.
:::

Compactness could not prove this, since it says nothing about the class of finite structures by itself. The game gives the precise number of rounds that each pair of orders needs.

## Deciding the game by search

For finite structures the definition of a won position is a recursion, and a program can follow it. The number of positions grows fast with $n$, but many positions are met many times, so the program stores each answer in a table.

::: algorithm alg:dfn-ef-game (The winner of the game)
Input: finite structures $\mathfrak{A}$ and $\mathfrak{B}$ for a finite relational language, tuples $a \in A^k$ and $b \in B^k$, and $n \geq 0$. Output: whether Duplicator wins from $(a, b)$ with $n$ rounds left.

1. if $a_i \mapsto b_i$ is not a partial isomorphism, return no
2. if $n = 0$, return yes
3. if the table has an answer for $(a, b, n)$, return it
4. for each $a' \in A$: if no $b' \in B$ gives yes for $(a a', b b', n - 1)$, store and return no
5. for each $b' \in B$: if no $a' \in A$ gives yes for $(a a', b b', n - 1)$, store and return no
6. store and return yes
:::

The method `Duplicator` of examples/F2/efgame carries out the algorithm:

```go file=examples/F2/efgame/efgame.go region=search
if !Partial(g.Lang, g.A, g.B, a, b) {
    return false
}
if n == 0 {
    return true
}
key := fmt.Sprint(a, b, n)
if w, ok := g.memo[key]; ok {
    return w
}
win := true
// Spoiler chooses x in A, and Duplicator needs an answer y in B; then the same with the sides exchanged.
for x := 0; x < g.A.N && win; x++ {
    win = slices.ContainsFunc(seq(g.B.N), func(y int) bool {
        return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
    })
}
for y := 0; y < g.B.N && win; y++ {
    win = slices.ContainsFunc(seq(g.A.N), func(x int) bool {
        return g.Duplicator(append(slices.Clone(a), x), append(slices.Clone(b), y), n-1)
    })
}
g.memo[key] = win
return win
```

The tests run the program on $L_m$ and $L_k$ for $n \leq 3$ and $1 \leq m, k \leq 9$. They confirm @prop:dfn-linear-orders-rank, and that Spoiler wins in each case with $m \neq k$ and $\min(m, k) < 2^n - 1$, so the bound is sharp in this range.

::: check chk:dfn-ef-games
1. What is the quantifier rank of $\forall x \, (\exists y \, (x < y) \wedge \exists y \, \exists z \, (y < z \wedge z < x))$?
2. Who wins the game of $2$ rounds on $L_2$ and $L_3$? Describe a winning strategy.
3. Show that Duplicator wins the game of $1$ round on any two linear orders.
:::
