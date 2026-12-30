---
title: Connected matroids
---

Some matroids fall apart into pieces that do not interact: no circuit meets two of the pieces. This section finds the pieces, shows that duality keeps them, and links them to 2-connected graphs.

::: definition def:mdm-connected (Connected matroid) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$. For $x, y \in E$ write $x \sim y$ when $x = y$ or some circuit contains both $x$ and $y$. A **connected matroid** is a matroid in which $x \sim y$ for all $x, y \in E$.
:::

So the matroid on the empty set and each matroid on one element are connected.

::: definition def:mdm-direct-sum (Direct sum) {lean="none: Mathlib has `Matroid.disjointSum`; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M_1$ and $M_2$ be matroids on disjoint sets $E_1$ and $E_2$, with rank functions $r_1$ and $r_2$. The **direct sum of matroids** $M_1 \oplus M_2$ is the matroid on $E_1 \cup E_2$ with the rank function $r(X) = r_1(X \cap E_1) + r_2(X \cap E_2)$.
:::

Each of (R1), (R2), (R3) holds for $r_1$ and $r_2$, so it holds for the sum $r$. A set is independent in $M_1 \oplus M_2$ exactly when it is $I_1 \cup I_2$ with $I_j$ independent in $M_j$. So the circuits of $M_1 \oplus M_2$ are the circuits of $M_1$ and those of $M_2$. We repeat the construction for more than two matroids; the order does not matter.

::: proposition prop:mdm-components (Components) {lean="none: Mathlib has `Matroid.IsCircuit.strong_elimination` but no components of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid on $E$.

1. The relation $\sim$ is an equivalence relation on $E$. Its classes are the *components* of $M$.
2. If $T$ is a union of components, then $r(X) = r(X \cap T) + r(X \setminus T)$ for each $X \subseteq E$. So $M$ is the direct sum of its restrictions to its components.
3. $M$ and $M^{*}$ have the same components.
4. Each loop and each coloop of $M$ forms a component with one element.
:::

::: proof
Part 1. The relation is reflexive and symmetric. For transitivity we show: if circuits $C_1 \ni x$ and $C_2 \ni z$ have a common element, then some circuit contains $x$ and $z$. We use induction on $\lvert C_1 \cup C_2 \rvert$. If $x \in C_2$ or $z \in C_1$, we are done. Otherwise take $y \in C_1 \cap C_2$. By @prop:mtd-strong-elimination, some circuit $C_3$ has $x \in C_3 \subseteq (C_1 \cup C_2) \setminus \{y\}$. If $z \in C_3$, we are done. Otherwise some $f \in C_3$ lies in $C_2 \setminus C_1$, since no circuit lies in $C_1 \setminus \{y\}$. Now $f \in C_2 \cap C_3$ and $z \in C_2 \setminus C_3$. By @prop:mtd-strong-elimination, some circuit $C_4$ has $z \in C_4 \subseteq (C_2 \cup C_3) \setminus \{f\}$. No circuit lies in $C_2 \setminus \{f\}$, so $C_4$ meets $C_3 \setminus C_2 \subseteq C_1$. So $C_1$ and $C_4$ have a common element, and $C_1 \cup C_4 \subseteq (C_1 \cup C_2) \setminus \{f\}$. By induction, some circuit contains $x$ and $z$.

Part 2. Let $I_1$ be a base of $X \cap T$ and $I_2$ a base of $X \setminus T$. The elements of a circuit are related, so each circuit lies in $T$ or in $E \setminus T$. So $I_1 \cup I_2$ contains no circuit, and $r(X) \ge \lvert I_1 \rvert + \lvert I_2 \rvert$. The other inequality is (R3).

Part 3. Let $T$ be a component. By part 2 and @eq:mdm-dual-rank, $r^{*}(X) = r^{*}(X \cap T) + r^{*}(X \setminus T)$ for each $X$. A circuit $C$ of $M^{*}$ that meets $T$ and $E \setminus T$ would have $r^{*}(C) = \lvert C \cap T \rvert + \lvert C \setminus T \rvert = \lvert C \rvert$, since its proper subsets are independent in $M^{*}$. So each component of $M^{*}$ lies in a component of $M$. Since $(M^{*})^{*} = M$, the reverse holds too.

Part 4. A loop $e$ forms the circuit $\{e\}$, and no other circuit contains $e$. A coloop of $M$ is a loop of $M^{*}$, so part 3 applies.
:::

Conversely, if $M = M_1 \oplus M_2$, then each circuit lies in $E_1$ or $E_2$, so each component lies in $E_1$ or in $E_2$. We also need a test with ranks. *If $E = P \cup Q$ with $P \cap Q = \emptyset$ and $r(P) + r(Q) = r(E)$, then no circuit meets both $P$ and $Q$.* Indeed, for $X \subseteq E$ apply (R3) to $X \cup P$ and $Q$, and then to $X$ and $P$:
$$ r(E) + r(X \cap Q) \le r(P \cup (X \cap Q)) + r(Q) , \qquad r(P \cup (X \cap Q)) + r(X \cap P) \le r(X) + r(P) . $$
Adding gives $r(X \cap P) + r(X \cap Q) \le r(X)$. For a circuit $X$ meeting $P$ and $Q$ the left side is $\lvert X \rvert$, a contradiction. So in a connected matroid, each such split with $P, Q \neq \emptyset$ has $r(P) + r(Q) \ge r(E) + 1$.

::: theorem thm:mdm-connected (Deletion or contraction stays connected) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a connected matroid on $E$ with $\lvert E \rvert \ge 2$, and let $e \in E$. Then $M \setminus e$ or $M / e$ is connected.
:::

::: proof
By part 4 of @prop:mdm-components, $e$ is neither a loop nor a coloop. So $r(\{e\}) = 1$ and $r(E \setminus \{e\}) = r(E)$. Suppose that both minors are not connected. Their ground set $E \setminus \{e\}$ is not empty. By part 2 of @prop:mdm-components, it splits into nonempty sets $X_1, X_2$ with $r(X_1) + r(X_2) = r(E)$, and into nonempty sets $Y_1, Y_2$ with $r_{M/e}(Y_1) + r_{M/e}(Y_2) = r_{M/e}(E \setminus \{e\})$. By @eq:mdm-contraction-rank the second equation says $r(Y_1 \cup \{e\}) + r(Y_2 \cup \{e\}) = r(E) + 1$.

For $P \subseteq E$ put $\lambda(P) = r(P) + r(E \setminus P) - r(E)$. By the test above, $\lambda(P) \ge 1$ when $P \neq \emptyset$ and $P \neq E$. Apply (R3) to $X_1$ and $Y_1 \cup \{e\}$, and to $X_2$ and $Y_2 \cup \{e\}$, and add:
$$ 2 r(E) + 1 \ge r(X_1 \cup Y_1 \cup \{e\}) + r(X_1 \cap Y_1) + r(X_2 \cup Y_2 \cup \{e\}) + r(X_2 \cap Y_2) . $$
The sets $X_1 \cap Y_1$ and $X_2 \cup Y_2 \cup \{e\}$ are complements in $E$, and so are $X_2 \cap Y_2$ and $X_1 \cup Y_1 \cup \{e\}$. So the inequality says $\lambda(X_1 \cap Y_1) + \lambda(X_2 \cap Y_2) \le 1$. Hence $X_1 \cap Y_1 = \emptyset$ or $X_2 \cap Y_2 = \emptyset$. In the same way, $X_1 \cap Y_2 = \emptyset$ or $X_2 \cap Y_1 = \emptyset$.

Suppose that $X_1 \cap Y_1 = \emptyset$. Then $X_1 \subseteq Y_2$, so $X_1 \cap Y_2 = X_1 \neq \emptyset$, and so $X_2 \cap Y_1 = \emptyset$. Then $Y_1$ misses $X_1$ and $X_2$, so $Y_1 = \emptyset$, a contradiction. If $X_2 \cap Y_2 = \emptyset$, the same steps with the indices exchanged give $Y_2 = \emptyset$.
:::

For example, $U_{n-1,n}$ with $n \ge 3$ is connected, since $E$ is a circuit. Its deletion $U_{n-1,n-1}$ has only coloops and is not connected. Its contraction $U_{n-2,n-1}$ is connected.

## Graphs

Let $G$ be a graph without loops and without isolated vertices. A loop would form a component by itself, and an isolated vertex does not change $M(G)$. If $G$ has two vertices, then $M(G) = U_{1,k}$ for its $k$ parallel edges, and $M(G)$ is connected.

::: proposition prop:mdm-graph-connected (Connected cycle matroids) {lean="none: Mathlib has no connectivity of matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $G$ be a graph with at least three vertices, without loops and without isolated vertices. Then $M(G)$ is connected exactly when $G$ is 2-connected (@def:kcon-k-connected).
:::

Parallel edges do not matter for this definition: it speaks only of vertices and of being connected.

::: proof
Suppose that $M(G)$ is connected. If $G$ had two components, an edge in each would lie on no common cycle. Suppose that $G - v$ is not connected, and let $E_1$ be the set of edges with an end in one component $K$ of $G - v$. An edge in $E_1$ and an edge outside $E_1$ lie on a cycle $C$. So $C$ has a vertex in $K$ and a vertex in another component of $G - v$. Then $C - v$ contains a path between them in $G - v$, a contradiction. So $G$ is 2-connected.

Conversely, let $G$ be 2-connected and suppose that $M(G)$ has a component $T$ with $T \neq E$. Let $n$ be the number of vertices. Let $V_1$ be the set of ends of edges in $T$, with $c_1$ components of $(V_1, T)$, and define $V_2$ and $c_2$ in the same way for $E \setminus T$. By @eq:mtd-graph-rank and part 2 of @prop:mdm-components,
$$ n - 1 = r(E) = r(T) + r(E \setminus T) = (\lvert V_1 \rvert - c_1) + (\lvert V_2 \rvert - c_2) . $$
Since $V_1 \cup V_2$ holds all $n$ vertices, $\lvert V_1 \cap V_2 \rvert = c_1 + c_2 - 1$. Each $v \in V_1 \cap V_2$ lies in one of the $c_1$ components and in one of the $c_2$ components. So the $c_1 + c_2$ components hold $2(c_1 + c_2) - 2$ such vertices in total. Each component $K$ holds at least one of them: otherwise each edge at a vertex of $K$ lies in $K$, and $K$ is all of the connected graph $G$. So some component $K$ holds exactly one vertex $v \in V_1 \cap V_2$. Each edge at a vertex of $K$ other than $v$ lies in $K$, and $K$ has such a vertex. An edge of the other side has an end outside $K$. So $G - v$ is not connected, a contradiction.
:::

::: check chk:mdm-connected

1. Find the components of the cycle matroid of two triangles that share one vertex.
2. Let $e$ be an edge of $K_4$. Which of $M(K_4) \setminus e$ and $M(K_4) / e$ are connected? Use @ex:mdm-k4-minors.
3. Is $U_{0,2}$ connected? Is $U_{1,1} \oplus U_{1,1}$ connected?
:::
