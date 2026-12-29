---
title: Solutions
---

## Check yourself

::: answer chk:lawt-opening
For $W = \mathbb{R} \setminus \mathbb{Z}$, the complement $\mathbb{Z}$ has no interior, so $\neg W = \varnothing$ and $\neg\neg W = \mathbb{R}$. For $W = (0, 1) \cup (2, 3)$, $\neg W = (-\infty, 0) \cup (1, 2) \cup (3, \infty)$, and $\neg\neg W$ is the interior of $[0, 1] \cup [2, 3]$, which is $W$. So only the second set is equal to its double negation.
:::

::: answer chk:lawt-operators
If $A$ is dense and closed, then $A = \overline{A} = X$. In $\mathsf{Sh}(\mathbb{R})$ the closure of $U$ in $1$ is $\neg\neg U = \operatorname{int} \overline{U} = (0, 1)$. The closure in the subobject $(0, 1)$ is $(0, 1) \cap \neg\neg U = (0, 1)$, so $U$ is dense in $(0, 1)$. It is not closed in $1$, since $\neg\neg U \ne U$.
:::

::: answer chk:lawt-grothendieck
A vertex lies in the closure when the operator at $V$ sends its truth value to the maximal sieve. An edge lies in it when the operator at $E$ sends its truth value to $1$. For $1_\Omega$ the closure is $B$. For $\neg\neg$ an edge joins the closure when both ends lie in $B$; the only such edge is $g$, so the closure is $B$. For $v \vee {-}$ each vertex joins, and the edges stay those of $B$: the closure has $a, b, c$ and $g$. For $\top \, !_\Omega$ the closure is $X$. So $B$ is closed for $1_\Omega$ and for $\neg\neg$.
:::

::: answer chk:lawt-sheaves
The closure of $0$ in $u$ is $u_u \vee 0 = u \times u = u$, since $u$ is subterminal. So $0 \rightarrowtail u$ is dense. A sheaf $F$ has the extension property for it, so restriction $\mathcal{E}(u, F) \to \mathcal{E}(0, F)$ is a bijection, and the right side has one element.
:::

::: answer chk:lawt-associated
For $v \vee {-}$ each sieve on $V$ goes to the maximal sieve, so the closed diagonal contains each pair of vertices, and $u$ and $v$ become equal. On $E$ only the sieve $1$ goes to $1$, so two edges become equal only when they are equal. So $I_G$ has one vertex and three loops. A graph with one vertex is a sheaf for $v \vee {-}$ (Section 8.4), so $\mathbf{a} G = I_G$, with the sizes $(1, 3)$.
:::

::: answer chk:lawt-sheaf-topos
On $V$ both sieves go to the maximal sieve, so only the maximal sieve is closed. On $E$ the closed sieves are $st$ and $1$. The source and the target of an edge sieve $S$ are its pullbacks along $s$ and $t$, and both are maximal for $st$ and for $1$. So $\Omega_j$ has one vertex and two loops.
:::

::: answer chk:lawt-factorization
The closure of $U$ is the largest open $V$ with $V \cap \mathbb{Z} = U \cap \mathbb{Z}$, which is $\mathbb{R} \setminus (\mathbb{Z} \setminus U)$. So $U$ is closed exactly when its complement is a set of integers. The set $\mathbb{R} \setminus \{\tfrac12\}$ contains $\mathbb{Z}$, so its closure is $\mathbb{R}$, and it is dense. The open sets that are closed for this operator match the subsets of $\mathbb{Z}$, the open sets of the discrete space.
:::

::: answer chk:lawt-double-negation
The map $\bot$ is the empty sieve at each stage. The operators $1_\Omega$ and $\neg\neg$ send it to itself, so they give dense subtoposes. For $v \vee {-}$ and for $\top \, !_\Omega$ the empty sieve on $V$ goes to the maximal sieve, so these subtoposes are not dense: in them the empty graph is not a sheaf.
:::

::: answer chk:lawt-subtoposes
For $u = \{0, 1\}$ the four sieves $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$ go to $\varnothing$, $\{0\}$, $\{0, 1, 2\}$, $\{0, 1, 2\}$ under $u \Rightarrow {-}$, and to $\{0, 1\}$, $\{0, 1\}$, $\{0, 1\}$, $\{0, 1, 2\}$ under $u \vee {-}$. The open subtopos is the one of $X = \{0, 1\}$, and the closed subtopos is the one of $X = \{2\}$.
:::

## Exercises

::: solution exr:lawt-implies
Let $c(A) = (u_X \Rightarrow A)$. Since $A \wedge u_X \le A$, we get $A \le c(A)$. The adjunction gives $x \le (a \Rightarrow (a \Rightarrow b))$ exactly when $x \wedge a \le b$, so $u_X \Rightarrow (u_X \Rightarrow A) = u_X \Rightarrow A$. The functor $u_X \Rightarrow {-}$ is a right adjoint, so it keeps meets. By item 3 of @prop:etop-internal-heyting, $f^{-1}$ keeps $\Rightarrow$, and $f^{-1}(u_X) = u_Y$. So $c$ is a universal closure operator. By @thm:lawt-closure and item 1 of @prop:etop-internal-heyting, its operator is $p \mapsto (\chi_u \, ! \Rightarrow p)$, which satisfies the three rules.
:::

::: solution exr:lawt-or-empty
The closure of $0$ in $X$ is $u_X \vee 0 = u_X$. So $0$ is closed in $X$ exactly when $X \times u \cong 0$. For $X = 1$ this happens only when $u = 0$.
:::

::: solution exr:lawt-two-values
The rules say $j(1) = 1$, $j j = j$ and $j(p \wedge q) = j p \wedge j q$. With $j(1) = 1$, only $j(0)$ is free. If $j(0) = 0$, then $j$ is the identity. If $j(0) = 1$, then $j$ is constant at $1$. Both satisfy the rules. The first gives $\mathsf{Set}$ itself, and the second gives the trivial subtopos, in which only the one-point sets are sheaves.
:::

::: solution exr:lawt-dense-graphs
By the table of @ex:lawt-graph-operators, $\neg\neg$ fixes each sieve on $V$ and sends only $st$ and $1$ to $1$ on $E$. So a vertex lies in $\overline{A}$ exactly when it lies in $A$, and an edge lies in $\overline{A}$ exactly when both its ends lie in $A$. So $\overline{A} = X$ exactly when $A$ contains each vertex of $X$.
:::

::: solution exr:lawt-implication
Closures keep meets, so $\overline{A \Rightarrow B} \wedge \overline{A} = \overline{(A \Rightarrow B) \wedge A} \le \overline{B}$, since $(A \Rightarrow B) \wedge A \le B$ and closure is monotone. The adjunction gives the claim. In $\mathsf{Sub}(1) = \mathsf{Open}(\mathbb{R})$ take $A = u$ and $B = \varnothing$. Then $A \Rightarrow B = \operatorname{int}(\mathbb{R} \setminus u) = (-\infty, 0)$, and its closure is $u \cup (-\infty, 0) = \mathbb{R} \setminus \{0\}$. But $\overline{A} \Rightarrow \overline{B} = u \Rightarrow u = \mathbb{R}$. For $\neg\neg$ the two sides are always equal, since $\neg\neg (a \Rightarrow b) = \neg\neg a \Rightarrow \neg\neg b$ in each Heyting algebra.
:::

::: solution exr:lawt-closed-union
If $A$ and $B$ are closed, then $\overline{A \wedge B} = \overline{A} \wedge \overline{B} = A \wedge B$. Now $\neg (0, 1) = (-\infty, 0) \cup (1, \infty)$, and $\neg\neg (0, 1) = (0, 1)$. In the same way $(1, 2)$ is closed. The union $W = (0, 1) \cup (1, 2)$ has $\neg W = (-\infty, 0) \cup (2, \infty)$ and $\neg\neg W = (0, 2) \ne W$.
:::

::: solution exr:lawt-separated-graph
The covering sieves for $\neg\neg$ are the maximal sieves and $\{s, t\}$ on $E$. A matching family on $\{s, t\}$ in a graph $P$ is a pair of vertices $(x, y)$, with no condition, since only identities end at $V$. An amalgamation is an edge from $x$ to $y$. So $P$ is separated exactly when it has at most one edge from each vertex to each vertex. The graph $P$ with one vertex and no edge is separated and not a sheaf. The mono $P \rightarrowtail 1$ into the graph with one vertex and one loop is dense by @exr:lawt-dense-graphs, and $1$ is a sheaf. So restriction along it is a bijection $\mathcal{E}(1, F) \to \mathcal{E}(P, F)$ for each sheaf $F$, and $1$ has the universal property of $\mathbf{a} P$ (@thm:lawt-associated-sheaf). So $\mathbf{a} P$ is the graph with one vertex and one loop.
:::

::: solution exr:lawt-omega-graphs
On $V$ both sieves are closed. On $E$ the closed sieves are $0$, $s$, $t$ and $1$, since only $st$ moves. The source of an edge sieve $S$ is its pullback along $s$, which is maximal exactly when $s \in S$, and the target is maximal exactly when $t \in S$. So the edge $0$ goes from the empty sieve to itself, and $s$ goes from the maximal sieve to the empty sieve. The edge $t$ goes the other way, and $1$ is a loop at the maximal sieve. This is the graph with two vertices and one edge from each vertex to each vertex. Under $\mathsf{Sh}_{\neg\neg} \simeq \mathsf{Set}$ by vertices, it is $\{0, 1\}$.
:::

::: solution exr:lawt-boolean
If $A$ is $j$-closed, then $\neg\neg A \le \overline{A}^j = A$, so $A$ is regular. Let $S$ be a $j$-sheaf. As in @thm:lawt-double-negation, its subobjects in $\mathsf{Sh}_j(\mathcal{E})$ are the $j$-closed subobjects, with the meet of $\operatorname{Sub}(S)$, the least element $\overline{0}^j$ and the join $\overline{A \vee B}^j$. Let $A$ be $j$-closed and $C = \overline{\neg A}^j$. Then $A \wedge C = \overline{A \wedge \neg A}^j = \overline{0}^j$. Since $j \ge \neg\neg$ and closure is idempotent and monotone, $\overline{D}^j = \overline{\overline{D}^j}^j \ge \overline{\neg\neg D}^j$ for each $D$. With $D = A \vee C \ge A \vee \neg A$ this gives $\overline{A \vee C}^j \ge \overline{\neg\neg (A \vee \neg A)}^j = S$, by the computation in the proof of @thm:lawt-double-negation. So $C$ is a complement of $A$, and $\mathsf{Sh}_j(\mathcal{E})$ is Boolean.
:::

::: solution exr:lawt-point
The point has $p^\ast F = F_x$, and $p_\ast S$ is the sheaf with $p_\ast S(V) = S$ when $x \in V$ and a one-point set otherwise. A map $\psi \colon F \to p_\ast S$ is a family of maps $F(V) \to S$ for $V \ni x$ that agree with restriction, that is, a map $F_x \to S$. So $p^\ast \dashv p_\ast$. Since $p_\ast p^\ast 1 = 1$, the unit at $1$ is an isomorphism, and the closure of $U$ in $1$ is $p_\ast p^\ast U$. If $x \in U$, then $p^\ast U = 1$ and the closure is $X$. If $x \notin U$, then $p^\ast U = \varnothing$, and $p_\ast \varnothing (V)$ is empty when $x \in V$ and one point otherwise. An open set misses $x$ exactly when it misses $\overline{\{x\}}$. So the closure is the union of the open sets that miss $x$, which is $X \setminus \overline{\{x\}}$. If $\{x\}$ is closed, then $u \cup U$ is $X$ when $x \in U$ and $X \setminus \{x\}$ otherwise. This is the same closure in $1$.
:::

::: solution exr:lawt-discrete
Let $h \colon X_d \to X$ be the identity map. For $y \in X_d$, the composite of $h$ with the stalk point at $y$ is the stalk point at $h(y) = y$ (@exr:gmor-composite). So the stalk of $h^\ast F$ at $y$ is $F_y$, naturally in $F$. If $h^\ast \varphi = h^\ast \psi$ for $\varphi, \psi \colon F \to G$, then $\varphi_y = \psi_y$ for each $y$. The stalks separate maps in $\mathsf{Sh}(X)$, as Section 7.7 shows, so $\varphi = \psi$. So $h^\ast$ is faithful.
:::

::: solution exr:lawt-constant
Let $f \ne g \colon S \to T$, with $f(s) \ne g(s)$, and let $\iota_t \colon 1 \to \coprod_T 1$ be the injections. Then $\gamma^\ast f \, \iota_s = \iota_{f(s)}$ and $\gamma^\ast g \, \iota_s = \iota_{g(s)}$. Coproducts in $\mathcal{E}$ are disjoint (@prop:gira-sums), so the pullback of $\iota_{f(s)}$ and $\iota_{g(s)}$ is initial. If $\gamma^\ast f = \gamma^\ast g$, the two injections are equal, and their pullback is $1$. Then $1 \cong 0$, and each object $X$ has a map $X \to 0$, so $X \cong 0$ since $0$ is strict. This makes $\mathcal{E}$ trivial, which is false. So $\gamma^\ast$ is faithful.
:::

::: solution exr:lawt-set-operators
In the discrete category $I$ the only arrows are identities, so the sieves on $i$ are $\varnothing$ and $\{1_i\}$. A topology must contain the maximal sieves. Stability and transitivity hold for each choice of whether $\varnothing$ covers $i$, since all pullbacks are along identities. So the topologies, and the operators by @thm:lawt-grothendieck, correspond to the subsets $X = \{ i : \varnothing \text{ does not cover } i \}$. A sheaf has one element at each $i \notin X$ and any set at $i \in X$. So the subtopos is equivalent to $\mathsf{Set}^X$.
:::

::: solution exr:lawt-join
Each of the three conditions of a topology is kept by intersections, so the intersection of all topologies that contain $J$ and $K$ is the least such topology $J \vee K$. A $(J \vee K)$-sheaf is a $J$-sheaf and a $K$-sheaf, since $J, K \subseteq J \vee K$. Conversely, let $F$ be a $J$-sheaf and a $K$-sheaf. Let $L(c)$ be the set of sieves $S$ on $c$ such that $F$ has unique amalgamations on $h^\ast S$ for each $h$ into $c$. Then $L$ contains $J$ and $K$, since these are stable, and $L$ contains the maximal sieves and is stable. We show transitivity. Let $S \in L(c)$, and let $R$ be a sieve on $c$ with $f^\ast R \in L$ for each $f \in S$. Replacing $S$ and $R$ by $h^\ast S$ and $h^\ast R$, it is enough to show that $F$ has unique amalgamations on $R$. Let $(x_g)_{g \in R}$ be a matching family.

*Uniqueness.* If $x$ and $x'$ amalgamate it, then for $f \in S$ both $x \cdot f$ and $x' \cdot f$ amalgamate $(x_{f g})_{g \in f^\ast R}$, so they are equal. Then $x = x'$ by uniqueness on $S$.

*Existence.* For $f \in S$, let $y_f$ amalgamate $(x_{f g})_{g \in f^\ast R}$. For each $k$, $y_f \cdot k$ amalgamates the family on $(f k)^\ast R$, so $y_f \cdot k = y_{f k}$. So $(y_f)$ is a matching family on $S$, with an amalgamation $x$. Let $g \in R$. For $k \in g^\ast S$, we have $(x \cdot g) \cdot k = y_{g k}$. The sieve $(g k)^\ast R$ is maximal, so $y_{g k} = x_{g k} = x_g \cdot k$. So $x \cdot g$ and $x_g$ agree on $g^\ast S \in L$, and they are equal. So $L$ is a topology, $J \vee K \subseteq L$, and $F$ is a $(J \vee K)$-sheaf.
:::

::: solution exr:lawt-glue
1. By item 3 of @prop:lawt-open-closed, the meet of the two operators is $1_\Omega$, and by @lem:lawt-meet its closure is $\overline{A}^{u \Rightarrow -} \wedge \overline{A}^{u \vee -}$. So the meet of the two closures is $A$. In $\mathsf{Sub}(1) = \mathsf{Open}(\mathbb{R})$, the first closure is $u \Rightarrow A = \operatorname{int}((-\infty, 0] \cup (-1, 1)) = (-\infty, 1)$, and the second is $u \cup A = (-1, \infty)$. Their meet is $(-1, 1) = A$.
2. The inclusion of the sheaves for $u \Rightarrow {-}$ has the operator $u \Rightarrow {-}$ (@thm:lawt-embedding). So by @lem:lawt-operator-of-morphism, the closure of $A \le B$ is the preimage of $\mathbf{o} A$ under $\eta^{\mathbf{o}}_B$. So if $\mathbf{o}$ sends $A \rightarrowtail B$ to an isomorphism, then $A$ is dense in $B$, and the same holds for $\mathbf{c}$. If both functors do this, then $A = B$ by item 1. Now let $K \rightarrowtail X \times X$ be the kernel pair of $g$. Both functors preserve finite limits, so they send $K$ to the kernel pair of an isomorphism, which is the diagonal. Then both send $\Delta_X \rightarrowtail K$ to an isomorphism, so $\Delta_X = K$, and $g$ is a mono. Now $g$ is a subobject of $Y$, and both functors send it to an isomorphism. So $g$ is an isomorphism.
3. Let $P$ be the pullback, with the projections $p$ to $\mathbf{o} X$ and $q$ to $\mathbf{c} X$. By naturality of $\eta^{\mathbf{c}}$ at $\eta^{\mathbf{o}}_X$, there is a map $g \colon X \to P$ with $p g = \eta^{\mathbf{o}}_X$ and $q g = \eta^{\mathbf{c}}_X$. We use item 2. By item 1 of @prop:lawt-open-closed and @thm:lawt-embedding, $\Pi_u$ is an equivalence of $\mathcal{E}/u$ with the sheaves for $u \Rightarrow {-}$. So $\mathbf{o} \cong \Pi_u u^\ast$ (@thm:adj-unique), and $\mathbf{o} F \cong F^u$ for each object $F$. Let $F$ be a sheaf for $u \vee {-}$. Maps $T \to F^u$ correspond to maps $T \times u \to F$. The mono $0 \rightarrowtail T \times u$ is dense for $u \vee {-}$, so there is exactly one such map, and $\mathbf{o} F \cong 1$. So $\mathbf{o}$ sends the pullback square of $P$ to a pullback over $1$ in which $\mathbf{o} \mathbf{c} X \cong 1$, and $\mathbf{o} p$ is an isomorphism. The map $\mathbf{o} \eta^{\mathbf{o}}_X$ is an isomorphism (@thm:adj-reflective), so $\mathbf{o} g$ is one. In the same way, $\mathbf{c} \eta^{\mathbf{c}}_{\mathbf{o} X}$ is an isomorphism, so its pullback $\mathbf{c} q$ is one. Since $\mathbf{c} \eta^{\mathbf{c}}_X = \mathbf{c} q \, \mathbf{c} g$ is an isomorphism, so is $\mathbf{c} g$. By item 2, $g$ is an isomorphism.
:::

::: solution exr:lawt-no-map
Let $\mathcal{O} = \mathsf{Open}(\mathbb{R})$ with the open cover topology $J$, so that $\mathsf{Sh}(\mathbb{R}) = \mathsf{Sh}(\mathcal{O}, J)$. The composite of the two inclusions is an embedding $f$ of $\mathcal{E} = \mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R}))$ into $\mathsf{PSh}(\mathcal{O})$, with $f^\ast = \mathbf{a}_{\neg\neg} \mathbf{a}_J$. By @thm:lawt-embedding, $\mathcal{E}$ is $\mathsf{Sh}(\mathcal{O}, K)$ for the topology $K$ of the operator of $f$. A mono is dense for the operator of a morphism exactly when $f^\ast$ sends it to an isomorphism: one direction is item 2 of @lem:lawt-operator-of-morphism, and if $f^\ast A = f^\ast X$, then $\overline{A} = \eta_X^{-1}(f_\ast f^\ast X) = X$. So by @thm:lawt-grothendieck, a sieve $S$ on $U$ lies in $K(U)$ exactly when $f^\ast$ sends $S \rightarrowtail \mathsf{y}(U)$ to an isomorphism.

Let $W = \bigcup S$. The $J$-closure of $S$ in $\mathsf{y}(U)$ is the sieve of the $V \subseteq W$, which is the sheaf $\mathsf{y}(W)$. So $\mathbf{a}_J$ sends $S \rightarrowtail \mathsf{y}(U)$ to $\mathsf{y}(W) \rightarrowtail \mathsf{y}(U)$. In $\mathsf{Sh}(\mathbb{R})$ the subobjects of $\mathsf{y}(U)$ are the open subsets of $U$, and the $\neg\neg$-closure of $W$ in $\mathsf{y}(U)$ is $U \cap \operatorname{int} \overline{W}$. So $S \in K(U)$ exactly when $U \subseteq \overline{W}$, that is, when $\bigcup S$ is dense in $U$.

Let $\mathcal{D} = B$, as a full subposet of $\mathcal{O}$. Each open $U$ is the union of the open intervals in it, which are regular, so $\mathcal{D}$ is dense for $K$. For $V \in B$ and a sieve $S$ on $V$ in $B$, $\langle S \rangle \in K(V)$ means $V \subseteq \overline{\bigcup S}$, that is, $V \subseteq \operatorname{int} \overline{\bigcup S} = \neg\neg \bigcup S$. Since $V$ is regular and contains $\bigcup S$, this says $V = \neg\neg \bigcup S$, the join of $S$ in $B$ (@prop:gtop-regular-elements). So $K_{\mathcal{D}}$ is the join topology of @prop:gtop-join-topology, and @thm:shfs-comparison gives $\mathcal{E} \simeq \mathsf{Sh}(B)$. The algebra $B$ is complete and Boolean and has no atom (@ex:gtop-pointless). By @prop:gmor-no-points, $\mathsf{Sh}(B)$ has no point.
:::

::: solution exr:lawt-orthogonal
(a) The uniqueness part of the proof of @thm:lawt-factorization uses only that $s$ is a surjection and that $b_\ast$ keeps pullbacks. So the closure of $A \le X$ for $b s$ is $(\eta^b_X)^{-1}(b_\ast b^\ast A)$, and $j_{bs} = j_b$.

(b) The unit of $e a$ at $X$ is $e_\ast(\eta^a_{e^\ast X}) \, \eta^e_X$. Let $A \le X$. The map $\eta^e_X$ sends $\overline{A}^e$ into $e_\ast e^\ast A$, and by naturality of $\eta^a$ at $e^\ast A \rightarrowtail e^\ast X$, the map $e_\ast \eta^a_{e^\ast X}$ sends $e_\ast e^\ast A$ into $e_\ast a_\ast a^\ast e^\ast A$. So $\overline{A}^e \le \overline{A}^{ea}$, and $j_e \le j_{ea}$.

(c) An isomorphism of morphisms keeps the operator, so $j_e \le j_{ea} = j_{bs} = j_b$. By @lem:lawt-order each $j_b$-sheaf is a $j_e$-sheaf, and $b_\ast$ takes values in the $j_b$-sheaves (@lem:lawt-operator-of-morphism). By @thm:lawt-embedding, $e_\ast$ is an equivalence of $\mathcal{H}$ with the $j_e$-sheaves. Let $\psi$ be an inverse equivalence, and let $d_\ast = \psi b_\ast$ and $d^\ast = b^\ast e_\ast$. Then
$$ \mathcal{G}(b^\ast e_\ast H, G) \cong \mathcal{E}(e_\ast H, b_\ast G) \cong \mathcal{E}(e_\ast H, e_\ast \psi b_\ast G) \cong \mathcal{H}(H, \psi b_\ast G) , $$
since $e_\ast$ is full and faithful. So $d^\ast \dashv d_\ast$, and $d^\ast$ keeps finite limits, since $e_\ast$ and $b^\ast$ do. Now $e_\ast d_\ast \cong b_\ast$, so $e d \cong b$ by @thm:adj-unique. Also $e_\ast d_\ast s_\ast \cong b_\ast s_\ast \cong e_\ast a_\ast$, and $e_\ast$ is full and faithful, so $d_\ast s_\ast \cong a_\ast$ and $d s \cong a$.
:::

::: solution exr:lawt-lean
The three fields of `Nucleus` beyond the function say that it keeps meets, that it is idempotent, and that $a \le j a$. The first two are rules of @def:lawt-topology. The third stands in the place of $j \top = \top$. On the chain $0 < a < 1$ the map with $0, a \mapsto 0$ and $1 \mapsto 1$ has the three rules of the definition, but $a \not\le j a$. Mathlib writes $\neg a$ as `aᶜ`. The facts $\neg\neg (a \wedge b) = \neg\neg a \wedge \neg\neg b$, $\neg\neg\neg a = \neg a$ and $a \le \neg\neg a$ are `compl_compl_inf_distrib`, `compl_compl_compl` and `le_compl_compl`. Regular elements are those with `aᶜᶜ = a`. We compiled this file with Mathlib on our test machine.

```lean
import Mathlib.Order.Nucleus
import Mathlib.Order.Heyting.Regular

/-- Double negation is a nucleus on each Heyting algebra. -/
def doubleNeg (H : Type*) [HeytingAlgebra H] : Nucleus H where
  toFun a := aᶜᶜ
  map_inf' a b := compl_compl_inf_distrib a b
  idempotent' a := le_of_eq (by rw [compl_compl_compl])
  le_apply' _ := le_compl_compl

/-- Its fixed points are the regular elements. -/
theorem doubleNeg_fixed {H : Type*} [HeytingAlgebra H] (a : H) :
    doubleNeg H a = a ↔ Heyting.IsRegular a :=
  Iff.rfl
```
:::
