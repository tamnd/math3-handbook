---
title: Sheaves for an operator
---

In this section $j$ is an operator on a topos $\mathcal{E}$, and "dense" and "closed" refer to $j$. A sheaf on a space is a presheaf for which each matching family on a cover glues in exactly one way. For an operator, a dense subobject plays the part of the cover.

::: definition def:lawt-sheaf (Sheaf for an operator) {lean="none: this chapter has no Lean ties"}
An object $F$ of $\mathcal{E}$ is *separated* for $j$ if, for each dense mono $m \colon A \rightarrowtail X$, two maps $X \to F$ that agree on $A$ are equal. It is a *sheaf* for $j$, or a $j$-sheaf, if for each dense mono $m \colon A \rightarrowtail X$ the map
$$ \mathcal{E}(X, F) \to \mathcal{E}(A, F) , \qquad \psi \mapsto \psi m $$
is a bijection. So each map $A \to F$ extends in exactly one way to $X$. We write $\mathsf{Sh}_j(\mathcal{E})$ for the full subcategory of the $j$-sheaves.
:::

@fig:lawt-sheaf-condition draws the condition.

::: figure fig:lawt-sheaf-condition {fig=f10-lawt-sheaf-condition width=0.9}
The sheaf condition for an operator. A dense part $A$ of $X$, a map $\varphi$ from $A$ to a sheaf $F$, shown by the colors of the vertices, and its only extension $\psi$ to $X$. The example is the graph operator $\neg\neg$: $A$ has all vertices of $X$ and only some of its edges, and $F$ is a complete graph. The program checks that $A$ is dense, that $F$ is a sheaf, and that exactly one extension exists.
:::

For $j = 1_\Omega$ only $X$ is dense in $X$, so each object is a sheaf. For $j = \top \, !_\Omega$ the mono $0 \rightarrowtail X$ is dense, so a sheaf $F$ has exactly one map $X \to F$ for each $X$, and $F$ is terminal. Each terminal object is a sheaf for each operator.

## Presheaves

For presheaves the new notion is the sheaf of Chapter 2.

::: proposition prop:lawt-sheaves-presheaves (Sheaves for an operator on presheaves) {lean="none: this chapter has no Lean ties"}
Let $j$ be an operator on $\mathsf{PSh}(\mathcal{C})$ and $J = J_j$ its topology (@thm:lawt-grothendieck). A presheaf is a $j$-sheaf exactly when it is a $J$-sheaf (@def:gtop-sheaf), and it is separated for $j$ exactly when it is separated for $J$.
:::

::: proof
A sieve $S$ on $c$ is a subpresheaf of $\mathsf{y}(c)$ with $\chi_S(f) = f^\ast S$. By @thm:lawt-grothendieck, $f \in \overline{S}$ exactly when $f^\ast S$ covers. So $\overline{S} = \mathsf{y}(c)$ exactly when $S$ covers $c$: the covering sieves are the dense subobjects of the representables. By @prop:gtop-matching-map, maps $S \to F$ are the matching families on $S$, and their extensions to $\mathsf{y}(c)$ are their amalgamations. So a $j$-sheaf is a $J$-sheaf, and the same holds for separated objects.

Conversely, let $F$ be a $J$-sheaf, $A \rightarrowtail X$ dense and $\varphi \colon A \to F$. For $x \in X(c)$ the sieve $S = \chi_A(x)$ covers $c$, and $(\varphi(x \cdot f))_{f \in S}$ is a matching family, since $\varphi(x \cdot f) \cdot g = \varphi(x \cdot f g)$. Let $\psi(x)$ be its amalgamation. For an arrow $g$ into $c$ and each $h \in g^\ast S$, we have $\psi(x) \cdot g h = \varphi(x \cdot g h)$. So $\psi(x) \cdot g$ and $\psi(x \cdot g)$ are amalgamations of one family on the covering sieve $g^\ast S = \chi_A(x \cdot g)$, and they are equal. So $\psi$ is a map of presheaves. If $x \in A(c)$, then $S = \top_c$ and $\psi(x) = \varphi(x)$. Each extension $\psi'$ of $\varphi$ has $\psi'(x) \cdot f = \varphi(x \cdot f)$ for $f \in S$, so $\psi'(x) = \psi(x)$. The same argument with "at most one amalgamation" treats separated objects.
:::

For the graph operators of @ex:lawt-graph-operators, the sheaves are those of the table in Section 2.6. For $\neg\neg$ they are the graphs with exactly one edge from each vertex to each vertex, and for $v \vee {-}$ the graphs with exactly one vertex.

## Separated objects and the diagonal

::: proposition prop:lawt-separated (Separated objects) {lean="none: this chapter has no Lean ties"}
An object $F$ is separated for $j$ exactly when the diagonal $\Delta \colon F \rightarrowtail F \times F$ is closed.
:::

::: proof
Let $\Delta$ be closed, and let $u, v \colon X \to F$ agree on a dense $A \rightarrowtail X$. Their equalizer is $E = (u, v)^{-1} (\Delta)$. By stability, $\overline{E} = (u, v)^{-1} (\overline{\Delta}) = E$, so $E$ is closed. Since $A \le E$, we get $X = \overline{A} \le \overline{E} = E$. So $u = v$.

Conversely, let $F$ be separated. The closure of $\Delta$ in $\overline{\Delta}$ is $\overline{\Delta} \wedge \overline{\Delta} = \overline{\Delta}$ (Section 8.2), so $\Delta$ is dense in $\overline{\Delta}$. The two projections $\overline{\Delta} \to F$ agree on $\Delta$, so they are equal. A subobject of $F \times F$ whose two projections are equal lies in $\Delta$. So $\overline{\Delta} = \Delta$.
:::

::: proposition prop:lawt-sheaf-facts (Limits, exponentials and subobjects of sheaves) {lean="none: this chapter has no Lean ties"}
1. A limit in $\mathcal{E}$ of a diagram of $j$-sheaves is a $j$-sheaf.
2. If $Y$ is a $j$-sheaf, then $Y^X$ is a $j$-sheaf for each object $X$.
3. A closed subobject of a $j$-sheaf is a $j$-sheaf.
4. If $F$ is separated and a subobject $C$ of $F$ is a $j$-sheaf, then $C$ is closed in $F$.
:::

::: proof
1. Let $F = \lim F_i$. For each $X$, $\mathcal{E}(X, F) \cong \lim_i \mathcal{E}(X, F_i)$, naturally in $X$. Restriction along a dense $m$ is a limit of bijections, so it is a bijection.
2. Let $m \colon A \rightarrowtail B$ be dense. Maps $B \to Y^X$ correspond to maps $B \times X \to Y$, naturally in $B$. The mono $m \times 1 \colon A \times X \rightarrowtail B \times X$ is $\pi^{-1}(A)$ for the projection $\pi \colon B \times X \to B$. By stability its closure is $\pi^{-1}(\overline{A}) = B \times X$, so it is dense. Since $Y$ is a sheaf, restriction along $m \times 1$ is a bijection.
3. Let $C \rightarrowtail F$ be closed, $m \colon A \rightarrowtail X$ dense and $\varphi \colon A \to C$. Extend $\varphi$, as a map into $F$, to $\psi \colon X \to F$. Then $\psi^{-1}(C)$ is closed by stability and contains $A$, so it is $X$, and $\psi$ factors through $C$. The extension is unique, since $C \rightarrowtail F$ is a mono and $F$ is separated.
4. $C$ is dense in $\overline{C}$. The identity of $C$ extends to a map $r \colon \overline{C} \to C$. The mono $\overline{C} \rightarrowtail F$ and the composite $\overline{C} \to C \rightarrowtail F$ agree on $C$, and $F$ is separated, so they are equal. Thus $\overline{C} \le C$.
:::

## The sheaf of closed truth values

::: proposition prop:lawt-closed-classifier (The sheaf of closed truth values) {lean="none: this chapter has no Lean ties"}
Let $\Omega_j \rightarrowtail \Omega$ be the equalizer of $j$ and $1_\Omega$.

1. The map $j$ factors through $\Omega_j$, and $\top$ factors through $\Omega_j$ as $\top_j \colon 1 \to \Omega_j$.
2. For each $X$, the maps $X \to \Omega_j$ correspond to the closed subobjects of $X$, by $\varphi \mapsto$ the subobject that $\varphi$ classifies as a map into $\Omega$. The correspondence is natural in $X$.
3. $\Omega_j$ is a $j$-sheaf.
:::

::: proof
1. $j j = j$ and $j \top = \top$.
2. A map $\varphi \colon X \to \Omega$ classifies a closed subobject $A$ exactly when $j \chi_A = \chi_A$, that is, when $\varphi$ factors through the equalizer $\Omega_j$. The factorization is unique, since $\Omega_j \rightarrowtail \Omega$ is a mono. Naturality is $\chi_A f = \chi_{f^{-1} A}$.
3. Let $m \colon A \rightarrowtail X$ be dense. By item 2, restriction along $m$ becomes the map $C \mapsto C \wedge A$ from the closed subobjects of $X$ to the closed subobjects of $A$. Send a closed subobject $D$ of $A$ to its closure $\overline{D}$ in $X$. The closure of $D$ in $A$ is $\overline{D} \wedge A$, and it is $D$ since $D$ is closed in $A$. For $C$ closed in $X$, $\overline{C \wedge A} = \overline{C} \wedge \overline{A} = C \wedge X = C$. So the two maps are inverse bijections.
:::

Let $i \colon \Omega_j \rightarrowtail \Omega$ be the mono, and write $j = i r$ with $r \colon \Omega \to \Omega_j$. Then $j i = i$. If $j$ factors through a subobject $B$ of $\Omega$, then so does $i = j i$. So $\Omega_j$ is the least subobject through which $j$ factors, the image of $j$ (@thm:etop-image). The map $r$ sends a truth value to its closure.

::: check chk:lawt-sheaves
Let $u$ be a subterminal object. Show that for the operator $u \vee {-}$, the mono $0 \rightarrowtail u$ is dense. Conclude that each map $u \to F$ into a sheaf $F$ is the same as the one map $0 \to F$, so that $\mathcal{E}(u, F)$ has exactly one element.
:::
