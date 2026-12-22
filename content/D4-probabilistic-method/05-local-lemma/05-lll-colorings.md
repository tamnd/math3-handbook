---
title: List colorings and cycles in directed graphs
---

In this section the random choice is one color for each vertex. The bad events are local: an edge with the same color at both ends, or a vertex whose out-neighbors all have its color.

## List colorings

Recall from D3 that a list assignment $L$ gives each vertex $v$ of a graph a set $L(v)$ of colors. An $L$-coloring is a proper coloring with $c(v) \in L(v)$ for each $v$ (@def:lcol-list-assignment). If a color of $L(v)$ appears in the lists of few neighbors of $v$, then a random choice from the lists rarely clashes.

::: theorem thm:lll-list-coloring (Lists with few clashes) {lean="none: rests on the local lemma, and list colorings are not in Mathlib"}
Let $G$ be a finite graph, $d \ge 1$ an integer and $L$ a list assignment for $G$ with $|L(v)| \ge 2ed$ for each vertex $v$. Suppose that for each vertex $v$ and each color $c \in L(v)$, at most $d$ neighbors $u$ of $v$ have $c \in L(u)$. Then $G$ has an [[list-coloring|$L$-coloring]].
:::

::: proof
Let $\ell = \lceil 2ed \rceil$. Replace each list by a subset of exactly $\ell$ of its colors; an $L$-coloring for the smaller lists is one for $L$, and the hypothesis still holds. Choose $c(v)$ uniformly from $L(v)$, independently for the vertices. For each edge $uv$ and each color $c \in L(u) \cap L(v)$ let $A_{uv, c}$ be the event $c(u) = c(v) = c$. Then $\mathbb{P}(A_{uv, c}) = 1/\ell^2$, and the coloring is an $L$-coloring exactly when no such event happens.

The event $A_{uv, c}$ is determined by $c(u)$ and $c(v)$. An event $A_{uw, c'}$ involves $u$ through one of the $\ell$ colors $c' \in L(u)$, and for each $c'$ at most $d$ neighbors $w$ of $u$ have $c'$ in their lists. So at most $\ell d$ events involve $u$, and at most $\ell d$ involve $v$, with $A_{uv, c}$ counted in both. By @lem:lll-variables there is a dependency graph of events of degree at most $2\ell d - 2$. Since $\ell \ge 2ed$,
$$ e \cdot \frac{1}{\ell^2} \, (2 \ell d - 1) < \frac{2ed}{\ell} \le 1 , $$
and @cor:lll-symmetric gives an $L$-coloring.
:::

The lists need not be the same, and the [[choice-number|choice number]] of $G$ may be large: the condition looks at each color separately. The resampling algorithm finds the coloring. It draws the colors of the two ends of a clashing edge again, as in @fig:lll-list.

::: example ex:lll-list-k33 (Lists on $K_{3,3}$)
Let $G = K_{3,3}$ with the parts $\{u_1, u_2, u_3\}$ and $\{v_1, v_2, v_3\}$. The pair $u_i v_j$ owns the two colors $6(i - 1) + 2(j - 1) + 1$ and $6(i - 1) + 2(j - 1) + 2$ of $\{1, \dots, 18\}$. Each vertex gets the colors of its three pairs, a list of 6. A color of $L(v)$ lies in the list of exactly one neighbor of $v$, so $d = 1$, and $2e \approx 5.44 \le 6$. So @thm:lll-list-coloring applies. Here a clash on the edge $u_i v_j$ needs both ends to pick the same one of their two shared colors.
:::

::: figure fig:lll-list {fig=d4-lll-list width=1}
The graph $K_{3,3}$ with lists of 6 colors from $\{1, \dots, 18\}$, in which each pair $u_i v_j$ owns two colors (@ex:lll-list-k33), so $d = 1$ and $2ed \approx 5.44 \le 6$. The chosen colors (bold) come from the resampling algorithm (seed 3) after 2 resamplings: $u_1, u_2, u_3$ get 4, 11, 17 and $v_1, v_2, v_3$ get 14, 9, 5.
:::

## Even cycles in directed graphs

A [[directed-graph|directed graph]] in which each vertex has out-degree at least 1 has a directed cycle: follow arcs until a vertex repeats. N. Alon and N. Linial used the local lemma to find a cycle of even length when the out-degrees are large and the in-degrees are not much larger [@alonlinial1989].

::: proposition prop:lll-even-cycle (Even cycles) {lean="none: rests on the local lemma"}
Let $D$ be a finite directed graph in which each vertex has [[out-degree|out-degree]] at least $\delta \ge 1$ and in-degree at most $\Delta$. If
$$ e \, (\Delta \delta + 1) \, 2^{-\delta} \le 1 , $$ {#eq:lll-even-cycle}
then $D$ has a directed cycle of even length.
:::

::: proof
Delete arcs until each vertex has out-degree exactly $\delta$. The in-degrees do not grow, and a cycle of the new graph is a cycle of $D$. Write $N^+(v)$ for the set of the $\delta$ out-neighbors of $v$.

Color each vertex 0 or 1, independently and uniformly, and let $A_v$ be the event that all out-neighbors of $v$ have the color of $v$. Suppose that no $A_v$ happens. Start at any vertex $v_0$, and from $v_t$ move to an out-neighbor $v_{t+1}$ of the other color. The colors alternate along the walk. The graph is finite, so some $v_j$ equals an earlier $v_i$; take the least such $j$. Then $v_i, \dots, v_{j-1}$ is a directed cycle of length $j - i$, and $j - i$ is even, since $v_i$ and $v_j$ have the same color.

Fix $v$. For each coloring of the vertices outside $N^+(v)$, the event $A_v$ has the conditional probability $2^{-\delta}$, since the $\delta$ out-neighbors must take the color of $v$. Summing over these colorings, as in the proof of @lem:lll-variables, shows that $A_v$ is independent of every event determined by the colors outside $N^+(v)$. The event $A_u$ is determined by the colors of $u$ and $N^+(u)$. So $A_v$ is mutually independent of the $A_u$ with $u \notin N^+(v)$ and $N^+(u) \cap N^+(v) = \emptyset$. There are $\delta$ vertices $u \in N^+(v)$. Each $w \in N^+(v)$ has at most $\Delta - 1$ in-neighbors other than $v$, so at most $\delta (\Delta - 1)$ vertices $u \ne v$ have $N^+(u) \cap N^+(v) \ne \emptyset$. So there is a dependency graph of events of degree at most $\delta \Delta$, and @eq:lll-even-cycle is @eq:lll-symmetric with $p = 2^{-\delta}$ and $d = \delta \Delta$. By @cor:lll-symmetric some coloring avoids all $A_v$.
:::

The proof does not use the graph of @lem:lll-variables. That graph would join $A_v$ to every $A_u$ with $v \in N^+(u)$, up to $\Delta$ more events. The finer argument uses that $A_v$ stays independent when the color of $v$ is known. With $k$ colors in place of 2 the same proof gives a cycle of length divisible by $k$ (@exr:lll-even-cycle-mod-k).

::: check chk:lll-colorings
1. How long must the lists be in @thm:lll-list-coloring when $d = 3$?
2. In the proof of @prop:lll-even-cycle, why may we delete arcs first?
3. Why are $A_v$ and $A_u$ not independent in general when $u \in N^+(v)$?
:::
