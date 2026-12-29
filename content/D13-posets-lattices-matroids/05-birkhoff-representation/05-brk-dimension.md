---
title: Dimension and width
---

Chapter 3 measured a poset by its dimension: the least number of linear extensions whose intersection is the order (@def:odm-dimension). By @prop:odm-embedding, for a nonempty finite poset $P$ and $d \ge 1$, $\dim P \le d$ holds exactly when $P$ has an order embedding into a product of $d$ chains. This section computes the dimension of each finite distributive lattice. The answer is a number that Chapter 1 computes with Dilworth's theorem.

Recall from @def:dlw-width that the width $w(P)$ is the largest size of an antichain of $P$. By @thm:dlw-dilworth, a finite poset of width $w$ is the union of $w$ chains that do not meet.

::: theorem thm:brk-dimension (Dimension and width) {lean="none: Mathlib has no order dimension; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a nonempty finite poset. Then $\dim J(P) = w(P)$.
:::

::: proof
Let $w = w(P)$. Since $P$ is not empty, $w \ge 1$.

First, $\dim J(P) \le w$. By @thm:dlw-dilworth, $P$ is the union of chains $C_1, \dots, C_w$ that do not meet. Let $k_i = \lvert C_i \rvert$. For a down-set $D$ and an index $i$, the set $D \cap C_i$ is an initial part of the chain $C_i$: if $y \in D \cap C_i$ and $x \in C_i$ with $x < y$, then $x \in D$. So $D \cap C_i$ consists of the $\lvert D \cap C_i \rvert$ smallest elements of $C_i$. Put
$$ g(D) = \bigl( \lvert D \cap C_1 \rvert, \dots, \lvert D \cap C_w \rvert \bigr) . $$
The $i$-th coordinate lies in the chain $0 < 1 < \dots < k_i$. If $D \subseteq E$, then $g(D) \le g(E)$ in each coordinate. Conversely, let $g(D) \le g(E)$. For each $i$, the initial part $D \cap C_i$ is then contained in the initial part $E \cap C_i$. The chains cover $P$, so $D \subseteq E$. Hence $g$ is an order embedding of $J(P)$ into a product of $w$ chains, and @prop:odm-embedding gives $\dim J(P) \le w$.

Second, $\dim J(P) \ge w$. For $w = 1$ this holds, since a dimension of a nonempty poset is at least $1$. Let $w \ge 2$, and let $\{a_1, \dots, a_w\}$ be an antichain of $P$. For each $i$ put
$$ D_i = \mathord{\downarrow} a_i , \qquad E_i = \bigcup_{k \ne i} \mathord{\downarrow} a_k . $$
These are down-sets. We claim that $D_i \subseteq E_j$ holds exactly when $i \ne j$. If $i \ne j$, then $D_i$ is one of the sets in the union $E_j$. The set $E_i$ does not contain $a_i$, since $a_i \le a_k$ with $k \ne i$ would make two elements of the antichain comparable. So $D_i \not\subseteq E_i$. Also $E_i \not\subseteq D_i$, since $E_i$ contains some $a_k$ with $k \ne i$, and $a_k \not\le a_i$. So $D_i$ and $E_i$ are incomparable in $J(P)$.

Let $L_1, \dots, L_t$ be a realizer of $J(P)$. For each $i$, the pair $D_i$, $E_i$ is incomparable, so some $L_s$ puts $E_i$ before $D_i$. We show that one list cannot do this for two indices $i \ne k$. Suppose that a linear extension $L$ of $J(P)$ puts $E_i$ before $D_i$ and $E_k$ before $D_k$. From $D_i \subseteq E_k$ and $D_k \subseteq E_i$ we get, in the order of $L$,
$$ E_i <_L D_i \le_L E_k <_L D_k \le_L E_i . $$
This says $E_i <_L E_i$, which is false. So the $w$ indices need $w$ different lists, and $t \ge w$.
:::

The theorem needs $P \ne \varnothing$. The lattice $J(\varnothing)$ has one element, so its dimension is $1$, but $w(\varnothing) = 0$.

::: example ex:brk-zigzag-width (The zigzag in a grid)
Let $Z$ be the zigzag of @ex:brk-zigzag, with $a < b$, $c < b$ and $c < d$. The set $\{a, d\}$ is an antichain, and the chains $\{a, b\}$ and $\{c, d\}$ cover $Z$. So $w(Z) = 2$, and $\dim J(Z) = 2$. @fig:brk-width shows the embedding $g$ of the proof. It sends the eight down-sets to eight of the nine points of the grid $\{0, 1, 2\} \times \{0, 1, 2\}$. The point $(2, 0)$ is missed, since it would be the set $\{a, b\}$, which is not a down-set. The lower bound uses the antichain $\{a, d\}$: the down-sets $\{a\}$ and $\{c, d\}$ are incomparable, and each list of a realizer puts only one of them first.
:::

::: figure fig:brk-width {fig=d13-brk-width width=0.55}
The eight down-sets of the zigzag $Z$ as points of a grid. Each down-set $D$ goes to one point. The first coordinate is the number of elements of $D$ in the chain $a < b$. The second is the number of its elements in the chain $c < d$. One set lies inside another exactly when its point is below and to the left of the other point. The open circle $(2, 0)$ is not the point of a down-set.
:::

## Consequences

The theorem gives the dimension of each finite distributive lattice $L$ with at least two elements. By @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$, and $\operatorname{Irr}(L)$ is not empty. So
$$ \dim L = w(\operatorname{Irr}(L)) . $$ {#eq:brk-dimension}
So $L$ has an order embedding into a product of $d$ chains exactly when $\operatorname{Irr}(L)$ is the union of $d$ chains. For $D_{360}$ the poset $\operatorname{Irr}(D_{360})$ is three chains with no relations between them, so $w = 3$ and $\dim D_{360} = 3$. This agrees with the box of @fig:brk-divisors. For an antichain $P$ with $n \ge 1$ elements, $J(P) = B_n$ and $w(P) = n$, so the theorem gives $\dim B_n = n$ again, as in @cor:odm-cube.

The theorem also gives the bound $\dim P \le w(P)$ of @prop:odm-width again. By @prop:brk-principal, $x \mapsto \mathord{\downarrow} x$ is an order embedding of $P$ into $J(P)$. A subposet has at most the dimension of the whole poset (@sec:odm-realizers). So $\dim P \le \dim J(P) = w(P)$. The bound can be far from exact. A poset of dimension $2$ can have a large width, as the antichain with $n$ elements shows. The lattice of its down-sets has dimension $n$.

The embedding $g$ is more than an order embedding. Since $(D \cup E) \cap C_i = (D \cap C_i) \cup (E \cap C_i)$ and the two parts are initial parts of $C_i$, the $i$-th coordinate of $g(D \cup E)$ is the larger of the two coordinates. In the same way, intersections give the smaller coordinates. So $g$ is an injective homomorphism of lattices into a product of chains.

::: check chk:brk-dimension

1. Let $P = 2 + 1$. Compute the embedding $g$ for the chains $\{a, b\}$ and $\{c\}$, compare it with @fig:brk-down-sets, and find $\dim J(2 + 1)$.
2. Find $\dim D_{n}$ for $n = 2^3 \cdot 3^2 \cdot 5 \cdot 7$.
3. Why does the lower bound of the proof need $w \ge 2$ for the sets $E_i$?
:::
