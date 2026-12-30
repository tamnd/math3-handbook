---
title: The same as covers
---

Let $\mathcal{C}$ be a small category. In $\mathsf{PSh}(\mathcal{C})$ the truth values at the stage $c$ are the sieves on $c$, with the restriction $S \cdot f = f^\ast S$ (@def:pshf-sieve, @thm:pshf-classifier). The value of $\top$ at $c$ is the maximal sieve $\top_c$. For a subpresheaf $A$ of $P$ and $x \in P(c)$, the classifying map is $\chi_A(x) = \{ f : x \cdot f \in A \}$, and $\chi_A(x) = \top_c$ exactly when $x \in A(c)$ (Section 1.4). For an arrow $f$ into $c$ and a sieve $T$ on $c$, the sieve $f^\ast T$ contains $1_d$ exactly when $f \in T$. So $f \in T$ exactly when $f^\ast T$ is maximal.

The map $\wedge$ classifies $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$. At the stage $c$ it sends $(S, R)$ to the arrows $f$ with $f^\ast S$ and $f^\ast R$ both maximal, that is, to $S \cap R$. A map $j \colon \Omega \to \Omega$ is a family of functions $j_c$ on the sieves on $c$, natural in $c$:
$$ j_d (f^\ast S) = f^\ast (j_c S) \qquad \text{for each } f \colon d \to c . $$
Maps of presheaves are equal when they agree at each stage. So $j$ is an operator exactly when, at each stage $c$, $j_c \top_c = \top_c$, $j_c j_c = j_c$, and $j_c (S \cap R) = j_c S \cap j_c R$.

## Operators are topologies

::: theorem thm:lawt-grothendieck (Operators on presheaves are Grothendieck topologies) {lean="none: Mathlib has the bijection with natural closure operators on sieves as CategoryTheory.topologyOfClosureOperator, and this chapter has no Lean ties"}
Let $\mathcal{C}$ be a small category. The maps
$$ j \longmapsto J_j , \quad J_j(c) = \{ S : j_c S = \top_c \} , \qquad J \longmapsto j_J , \quad (j_J)_c (S) = \{ f \colon d \to c : f^\ast S \in J(d) \} $$
are inverse bijections between the operators on $\mathsf{PSh}(\mathcal{C})$ and the Grothendieck topologies on $\mathcal{C}$. They keep the order: $j_c S \subseteq k_c S$ for all $c$ and $S$ exactly when $J_j(c) \subseteq J_k(c)$ for each $c$. For a subpresheaf $A$ of $P$, the closure for $j$ is
$$ \overline{A}(c) = \{ x \in P(c) : \chi_A(x) \in J_j(c) \} . $$
So the dense truth values of $j$ are the covering sieves of $J_j$.
:::

::: proof
*From $j$ to a topology.* Let $j$ be an operator. Maximality holds since $j_c \top_c = \top_c$. For stability, let $S \in J_j(c)$ and $f \colon d \to c$. Then $j_d (f^\ast S) = f^\ast (j_c S) = f^\ast \top_c = \top_d$. For transitivity, let $S \in J_j(c)$, and let $R$ be a sieve on $c$ with $f^\ast R \in J_j(d)$ for each $f \colon d \to c$ in $S$. For such $f$, $f^\ast (j_c R) = j_d (f^\ast R) = \top_d$, so $f \in j_c R$. Thus $S \subseteq j_c R$. An operator is monotone (Section 8.2), so $\top_c = j_c S \le j_c j_c R = j_c R$, and $R \in J_j(c)$.

*Back from $J_j$ to $j$.* For $f \colon d \to c$ and a sieve $S$ on $c$,
$$ f \in j_c S \iff f^\ast (j_c S) = \top_d \iff j_d (f^\ast S) = \top_d \iff f^\ast S \in J_j(d) . $$
So $j_{J_j} = j$, and the map $j \mapsto J_j$ is injective.

*From a topology to $j$.* Let $J$ be a topology. Then $(j_J)_c (S)$ is the closure $\overline{S}$ of @def:shfs-closed-sieve. By @lem:shfs-closure, $\overline{S}$ is the smallest closed sieve that contains $S$, $g^\ast \overline{S} = \overline{g^\ast S}$ for each arrow $g$, and $S$ covers $c$ exactly when $\overline{S} = \top_c$. The second fact is the naturality of $j_J$. The third fact says $J_{j_J} = J$. We check the three rules at $c$. First, $f^\ast \top_c = \top_d \in J(d)$ for each $f$, so $\overline{\top_c} = \top_c$. Second, $\overline{S}$ is closed, so $\overline{\overline{S}} = \overline{S}$. Third, $S \cap R \subseteq S \subseteq \overline{S}$ and $\overline{S}$ is closed, so $\overline{S \cap R} \subseteq \overline{S}$, and in the same way $\overline{S \cap R} \subseteq \overline{R}$. Conversely, if $f \in \overline{S} \cap \overline{R}$, then $f^\ast S$ and $f^\ast R$ cover, so $f^\ast (S \cap R) = f^\ast S \cap f^\ast R$ covers by @prop:gtop-saturation. So $\overline{S \cap R} = \overline{S} \cap \overline{R}$, and $j_J$ is an operator.

*Order.* If $j_c S \subseteq k_c S$ for all $c$ and $S$, then $j_c S = \top_c$ gives $k_c S = \top_c$, so $J_j \subseteq J_k$. If $J_j \subseteq J_k$, the formula for $j_J$ gives $j_c S \subseteq k_c S$.

*Closure.* The closure $\overline{A}$ is classified by $j \chi_A$. So $x \in \overline{A}(c)$ exactly when $j_c (\chi_A(x)) = \top_c$, that is, when $\chi_A(x) \in J_j(c)$.
:::

The theorem says that a Grothendieck topology is the same as an operator on the truth values of presheaves. For a topology $J$, the closure of a subpresheaf $A$ is the closure of Chapter 3: $x$ lies in it when $x \cdot f \in A$ for the arrows $f$ of a covering sieve. Two different words name one thing. "$S$ covers $c$" is "$S$ is a dense truth value at $c$".

For a finite category we can find all operators by a search. At each object $c$ the program lists the maps on the sieves on $c$ that satisfy the three rules there, and it keeps the families that are natural. The test for an operator reads as follows.

```go file=examples/F10/operators/operator.go region=rules
// IsOperator tests the three rules of a Lawvere-Tierney topology at each
// stage, j(true) = true, j(j(S)) = j(S) and j(S and R) = j(S) and j(R),
// and the naturality of j: j(f*S) = f*(j(S)) for each arrow f.
func (C *Cat) IsOperator(j Op) bool {
    for c := 0; c < C.Objects; c++ {
        if !localRules(C.Sieves(c), C.Max(c), j[c]) {
            return false
        }
        for _, f := range C.Into(c) {
            for _, S := range C.Sieves(c) {
                if j[C.Dom[f]][C.Pullback(S, f)] != C.Pullback(j[c][S], f) {
                    return false
                }
            }
        }
    }
    return true
}
```

The tests compare the operators with the topologies, which the program finds by a separate search over sets of sieves. The counts agree. There are $2$ for the category with one arrow, $4$ for the graphs and $2^n$ for the chains with $n \le 4$ elements. There are $8$ for the poset $0 < 2$, $1 < 2$, and $16$ for the square $\{0, 1\} \times \{0, 1\}$ with the product order. Each operator found also has $S \subseteq j_c S$, as Section 8.2 says it must.

## The four operators on graphs

Let $\mathbb{G}$ be the category with the objects $V$ and $E$ and the arrows $s, t \colon V \to E$, so that $\mathsf{PSh}(\mathbb{G})$ is the topos of directed graphs. At $V$ there are two sieves, $\varnothing$ and $\top_V$. At $E$ there are five, the five edges of $\Omega$ (@ex:pshf-omega-graph): we write $1$ for $\{1_E, s, t\}$, then $st$, $s$, $t$ and $0$.

::: example ex:lawt-graph-operators (The four operators on graphs)
Chapter 2 found four topologies on $\mathbb{G}$. By @thm:lawt-grothendieck these are the four operators. Here they are at $E$, as the program prints them, with the answer to the question "does $\varnothing$ cover $V$?".

| operator | $1$ | $st$ | $s$ | $t$ | $0$ | $\varnothing$ covers $V$ |
|---|---|---|---|---|---|---|
| $1_\Omega$ | $1$ | $st$ | $s$ | $t$ | $0$ | no |
| $\neg\neg$ | $1$ | $1$ | $s$ | $t$ | $0$ | no |
| $v \vee {-}$ | $1$ | $st$ | $st$ | $st$ | $st$ | yes |
| $\top \, !_\Omega$ | $1$ | $1$ | $1$ | $1$ | $1$ | yes |

A subterminal graph is a subpresheaf of $1$, the graph with one vertex and one loop. There are three: the empty graph $0$, the graph $v$ with one vertex and no edge, and $1$. The program checks that $1_\Omega = (1 \Rightarrow {-}) = (0 \vee {-})$, that $\top \, !_\Omega = (0 \Rightarrow {-}) = (1 \vee {-})$, and that $\neg\neg = (v \Rightarrow {-})$. Each of the four operators is "$u$ or" or "$u$ implies" for a subterminal $u$.

The operator $\neg\neg$ is the topology in which $\{s, t\}$ covers $E$. The operator $v \vee {-}$ is the topology in which $\varnothing$ covers $V$. In the order of operators, $1_\Omega$ is the least and $\top \, !_\Omega$ the largest, and $\neg\neg$ and $v \vee {-}$ lie between them, neither below the other. So the four operators form a square, and the meet of $\neg\neg$ and $v \vee {-}$ at each stage is $1_\Omega$.
:::

@fig:lawt-graph-operators draws the table: each operator moves the five edges of $\Omega$.

::: figure fig:lawt-graph-operators {fig=f10-lawt-graph-operators width=0.9}
The four operators on the five edges $1, st, s, t, 0$ of the truth values of graphs. Each panel draws the edges as dots in a row and an arrow from each edge to its image. An edge that does not move has no arrow. The program finds the four operators by the search of this section, and it checks that each panel is the table of one of them.
:::

Now take a graph $X$ with the vertices $a, b, c$ and the edges $e \colon a \to b$, $f \colon b \to c$ and $g \colon c \to c$. Let $A$ be the subgraph with the vertices $a, b$ and no edge. By the formula of @thm:lawt-grothendieck, a vertex or an edge $x$ lies in $\overline{A}$ when $\chi_A(x)$ covers. Here $\chi_A(a) = \chi_A(b) = \top_V$ and $\chi_A(c) = \varnothing$, while $\chi_A(e) = st$, $\chi_A(f) = s$ and $\chi_A(g) = 0$.

1. For $1_\Omega$, only the maximal sieves cover, so $\overline{A} = A$.
2. For $\neg\neg$, the sieve $st$ covers too. So $\overline{A}$ is $A$ with the edge $e$, the edge whose two ends lie in $A$.
3. For $v \vee {-}$, all sieves on $V$ cover, and at $E$ only $1$ covers. So $\overline{A}$ has all three vertices and no edge.
4. For $\top \, !_\Omega$, each sieve covers, so $\overline{A} = X$.

::: check chk:lawt-grothendieck
For the graph $X$ above, let $B$ be the subgraph with the vertex $c$ and the loop $g$. Compute the closure of $B$ for each of the four operators. For which operators is $B$ closed?
:::
