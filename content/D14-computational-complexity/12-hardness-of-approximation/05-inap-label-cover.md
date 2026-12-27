---
title: Label cover
---

For the wide gaps of set cover we need a better first problem than MAX-3SAT. It must have a gap as large as we like. In this problem two provers cannot talk to each other, as in @sec:ipsp-many-provers, and each of them gets one question.

## A game with two sides

::: definition def:inap-label-cover (Label cover) {lean="none: only used for reductions that are not in this library"}
An instance $\Gamma$ of the [[label-cover-problem|**label cover problem**]] consists of

- a finite graph with a left side $U$, a right side $V$ and at least one edge. Each edge joins a vertex of $U$ with a vertex of $V$, and parallel edges are allowed,
- two finite nonempty alphabets $\Sigma_U$ and $\Sigma_V$,
- for each edge $e = (u, v)$ a function $\pi_e : \Sigma_U \to \Sigma_V$.

A *labelling* $\ell$ gives each $u \in U$ a letter of $\Sigma_U$ and each $v \in V$ a letter of $\Sigma_V$. It satisfies the edge $e = (u, v)$ if $\pi_e(\ell(u)) = \ell(v)$. The value $\mathrm{val}(\Gamma)$ is the largest part of the edges that one labelling satisfies.
:::

Read $\Gamma$ as a game. A referee chooses a random edge $(u, v)$, asks one player for the label of $u$ and the other one for the label of $v$, and compares. The best chance of the two players is $\mathrm{val}(\Gamma)$. The label of $u$ fixes the only good label of $v$.

::: example ex:inap-label-cover (Two edges, and four edges)
Let $U = \{u_1, u_2\}$, $V = \{v\}$, $\Sigma_U = \{0\}$ and $\Sigma_V = \{0, 1\}$. The edge $u_1 v$ demands the label $0$ at $v$, and the edge $u_2 v$ demands the label $1$. So the value is $\frac12$.

A second game has $U = \{u_1, u_2\}$, $V = \{v_1, v_2\}$ and two bits as alphabets. Three edges demand equal bits, and the edge $u_2 v_2$ demands different bits (@fig:inap-label-cover). Go round the four edges. The bit would have to change once, so at most three edges are satisfied. Three are possible, and the value is $\frac34$.
:::

::: figure fig:inap-label-cover {fig=d14-inap-label-cover width=0.95}
The two games of @ex:inap-label-cover. Lines in the graph of a game are edges. The small arrows show the functions $\pi_e$ from the labels on the left to the labels on the right.
:::

The function `Best` finds the value of a small game. The type `Game` has the numbers `Left` and `Right` of vertices, the sizes `A` and `B` of the alphabets, and the list `Edges`. An edge has the ends `U` and `V` and the list `Map` of the values of $\pi_e$. The function tries all $|\Sigma_V|^{|V|}$ labellings of the right side. For each of them the best label at a left vertex does not depend on the other left vertices.

```go file=examples/D14/approx/labelcover.go region=labels
// Best returns the largest number of satisfied edges and labels that reach it. It tries all labels
// of the right side. For fixed labels there, each left vertex takes its own best label.
func (g Game) Best() (most int, left, right []int) {
    most = -1
    r := make([]int, g.Right)
    for {
        votes := make([]int, g.Left*g.A) // the satisfied edges at u for the label a
        for _, e := range g.Edges {
            for a, b := range e.Map {
                if r[e.V] == b {
                    votes[e.U*g.A+a]++
                }
            }
        }
        sum, l := 0, make([]int, g.Left)
        for u := range l {
            for a := range g.A {
                if votes[u*g.A+a] > votes[u*g.A+l[u]] {
                    l[u] = a
                }
            }
            sum += votes[u*g.A+l[u]]
        }
        if sum > most {
            most, left, right = sum, l, append([]int(nil), r...)
        }
        v := 0 // the next word of labels, counted like a number in base B
        for ; v < g.Right && r[v] == g.B-1; v++ {
            r[v] = 0
        }
        if v == g.Right {
            return most, left, right
        }
        r[v]++
    }
}
```

::: proposition prop:inap-label-gap (Clauses against variables) {lean="none: rests on the PCP theorem, which is not in Mathlib"}
For each $A \in \mathrm{NP}$ there is a function, computed in polynomial time, that sends $x$ to a label cover instance $\Gamma_x$ with $|\Sigma_U| = 7$ and $|\Sigma_V| = 2$. If $x \in A$, then $\mathrm{val}(\Gamma_x) = 1$. If $x \notin A$, then $\mathrm{val}(\Gamma_x) \leq 1 - \varepsilon_0/3$, with $\varepsilon_0$ from @thm:inap-max-three-sat.
:::

::: proof
Take $\varphi_x$ from @cor:pcpg-max-three-sat with $m$ clauses. The left vertices are the clauses, and the right vertices are the variables. Each clause has three edges, one to each of its variables. The labels of a clause are its seven satisfying assignments, in a fixed order. The labels of a variable are its two values. The function $\pi_e$ reads the value of the variable from the assignment of the clause.

If $y$ satisfies $\varphi_x$, then label each variable with its value in $y$ and each clause with the restriction of $y$. All edges are satisfied. Now let $x \notin A$, and let $\ell$ be a labelling. The labels of the variables are an assignment, and it violates at least $\varepsilon_0 m$ clauses. The label of such a clause satisfies the clause, so it differs from the assignment in at least one of the three variables. Hence at least $\varepsilon_0 m$ of the $3m$ edges are violated.
:::

## Many questions at once

To make the gap larger, ask $k$ questions at once. The game $\Gamma^k$ has the left vertices $U^k$, the right vertices $V^k$ and the alphabets $\Sigma_U^k$ and $\Sigma_V^k$. For each list $(e_1, \dots, e_k)$ of edges of $\Gamma$ it has an edge from the list of the left ends to the list of the right ends. Its function is $(a_1, \dots, a_k) \mapsto (\pi_{e_1}(a_1), \dots, \pi_{e_k}(a_k))$. So the players win a round only if they win all $k$ questions.

If $\mathrm{val}(\Gamma) = 1$, then $\mathrm{val}(\Gamma^k) = 1$. A player can use the best labelling in each place, so $\mathrm{val}(\Gamma^k) \geq \mathrm{val}(\Gamma)^k$. But the value can be larger.

::: pitfall pit:inap-repetition (The value is not multiplied)
A player sees all $k$ questions before the first answer. So the answer to one question may depend on the others. For the game with four edges in @ex:inap-label-cover, the method `Best` of `Game` finds $\mathrm{val}(\Gamma^2) = \frac{10}{16}$, while $\mathrm{val}(\Gamma)^2 = \frac{9}{16}$.
:::

::: theorem thm:inap-raz (Raz, parallel repetition) {lean="none: a theorem of Raz that is stated without proof"}
For all $\varepsilon > 0$ and all sizes $p$ and $q$ of alphabets there is a constant $c < 1$ with this property. For each label cover instance $\Gamma$ with $|\Sigma_U| = p$, $|\Sigma_V| = q$ and $\mathrm{val}(\Gamma) \leq 1 - \varepsilon$, and for each $k \geq 1$, we have $\mathrm{val}(\Gamma^k) \leq c^k$.
:::

This is the [[parallel-repetition-theorem|**parallel repetition theorem**]] [@raz1998]. The original theorem is for all games of two players with one round. We state it without proof. The constant $c$ depends only on $\varepsilon$, $p$ and $q$, not on the size of the graph.

::: corollary cor:inap-label-cover (Label cover with an arbitrary gap) {lean="none: rests on a theorem of Raz that is stated without proof"}
By Raz's theorem the following holds for each $\eta$ with $0 < \eta < 1$. There are finite alphabets $\Sigma_U$, $\Sigma_V$ for which it is $\mathrm{NP}$-hard to distinguish label cover instances with $\mathrm{val}(\Gamma) = 1$ from instances with $\mathrm{val}(\Gamma) \leq \eta$.
:::

::: proof
Let $c < 1$ be the constant for $\varepsilon = \varepsilon_0/3$, $p = 7$ and $q = 2$, and choose $k$ with $c^k \leq \eta$. Send $x$ to $\Gamma_x^k$ with the instance $\Gamma_x$ of @prop:inap-label-gap. The alphabets have $7^k$ and $2^k$ letters. The number of edges is $(3m)^k$. This is a polynomial in $m$, because $k$ is a constant.
:::

The order of the choices is important: first $\eta$, then $k$, then the inputs. If $k$ grows with the input, then the size $(3m)^k$ is no polynomial. Dinur and Steurer gave a short proof of the corollary directly from the PCP theorem, with a different analysis of the repetition [@dinursteurer2014].

::: check chk:inap-label-cover
1. Which labelling of the clause vertices is best in @prop:inap-label-gap if the labels of the variables are fixed? How many of the three edges at a violated clause does it satisfy?
2. In a label cover instance each $\pi_e$ is a constant function. How large is the value for two edges at the same right vertex with different constants?
3. Why is $\mathrm{val}(\Gamma^k) \leq \mathrm{val}(\Gamma)$ for each $k \geq 1$?
:::
