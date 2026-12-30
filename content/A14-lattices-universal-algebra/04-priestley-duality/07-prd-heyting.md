---
title: Heyting algebras
---

A Heyting algebra is a bounded lattice $L$ in which, for all $a, b \in L$, there is a largest $c$ with $a \wedge c \le b$; this $c$ is written $a \to b$. F10 is the home of this notion. Each Heyting algebra is distributive (@exr:prd-heyting-distributive). In a Boolean algebra, $a \to b = a' \vee b$.

Two families of examples come from spaces and orders.

- The open sets of a topological space $X$ form a Heyting algebra, with $U \to V$ the interior of $(X \setminus U) \cup V$ (@exr:prd-open-heyting).
- The down-sets of a poset $P$ form a Heyting algebra, with $D \to E = \{x \in P : \mathord{\downarrow} x \cap D \subseteq E\}$. This set is a down-set, and its meet with $D$ lies in $E$. If $B$ is a down-set with $B \cap D \subseteq E$ and $x \in B$, then $\mathord{\downarrow} x \subseteq B$, so $x \in D \to E$.

By @prop:mdi-finite-birkhoff, each finite distributive lattice is a Heyting algebra. An infinite one need not be. In the lattice of @exr:prd-finite-subsets, no largest $c$ has $\{0\} \wedge c = \varnothing$.

The proof of Esakia's condition needs one more fact about clopen sets.

::: lemma lem:prd-clopen-pieces (Clopen sets) {lean="none: Mathlib at commit fc4f59e577f has no form of this lemma; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $X$ be a Priestley space. Each clopen set $K \subseteq X$ is a finite union of sets $U \setminus V$ with $U, V \in \operatorname{ClopUp} X$.
:::

::: proof
Let $x \in K$, and let $y \notin K$. Then $x \ne y$, so $x \not\le y$ or $y \not\le x$. If $x \not\le y$, choose a clopen up-set $W_y$ that contains $x$ and not $y$. Otherwise choose a clopen up-set $V_y$ that contains $y$ and not $x$, and put $W_y = X \setminus V_y$. In both cases $W_y$ is clopen, contains $x$ and misses $y$.

The open sets $X \setminus W_y$ cover $X \setminus K$, which is compact by @thm:tcpt-closed-subset. So finitely many of them cover it, for $y_1, \dots, y_n$. Let $U$ be the intersection of the sets $W_{y_i}$ of the first case, with $U = X$ when there are none. Let $V$ be the union of the sets $V_{y_i}$ of the second case, with $V = \varnothing$ when there are none. Then $U \setminus V = W_{y_1} \cap \dots \cap W_{y_n}$. It contains $x$ and lies in $K$.

So the open sets $U \setminus V$ that lie in $K$ cover $K$. The set $K$ is closed, so it is compact, and finitely many of them cover it.
:::

Esakia found the Priestley spaces of the Heyting algebras. In the order of this chapter his condition reads as follows.

::: theorem thm:prd-esakia (Esakia duality) {lean="none: Mathlib has HeytAlg, and EsakiaHom and PseudoEpimorphism for the maps of part 2, at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
1. Let $L$ be a bounded distributive lattice. For $K \subseteq X(L)$ let $\mathord{\downarrow} K$ be the set of the points below some point of $K$. Then $L$ is a Heyting algebra exactly when $\mathord{\downarrow} K$ is clopen for each clopen set $K$.
2. Let $h \colon L \to M$ be a bounded homomorphism of Heyting algebras. Then $h$ keeps $\to$ exactly when the following holds. For all $G \in X(M)$ and $F \in X(L)$ with $h^*(G) \subseteq F$, there is a $G' \supseteq G$ with $h^*(G') = F$.
:::

::: proof
(1) Let $X = X(L)$. Suppose first that $L$ is a Heyting algebra, and let $a, b \in L$. We show that
$$ \mathord{\downarrow} (\widehat{a} \setminus \widehat{b}) = X \setminus \widehat{a \to b} . $$ {#eq:prd-esakia-down}
Let $F \subseteq G$ with $a \in G$ and $b \notin G$. If $a \to b \in F$, then $G$ contains $a$ and $a \to b$. So it contains $a \wedge (a \to b)$, which lies below $b$, and $b \in G$. That is false, so $F \notin \widehat{a \to b}$.

Conversely, let $F$ be a prime filter with $a \to b \notin F$. Let $G_0$ be the set of the $c \in L$ with $c \ge f \wedge a$ for some $f \in F$. It is a filter that contains $F$ and $a$. If $b \in G_0$, then $f \wedge a \le b$ for some $f \in F$. Then $f \le a \to b$, and $a \to b \in F$, which is false. So $G_0$ and the ideal $\mathord{\downarrow} b$ are disjoint. By @thm:mdi-prime-ideal and @lem:mdi-prime-complement some prime filter $G$ contains $G_0$ and not $b$. Then $F \subseteq G$ and $G \in \widehat{a} \setminus \widehat{b}$. This proves the equation.

Let $K \subseteq X$ be clopen. By @lem:prd-clopen-pieces and @thm:prd-recover (1), $K$ is the union of finitely many sets $\widehat{a_i} \setminus \widehat{b_i}$. The operation $\mathord{\downarrow}$ commutes with unions. So $\mathord{\downarrow} K$ is the union of the clopen sets $X \setminus \widehat{a_i \to b_i}$, and it is clopen.

Now suppose that $\mathord{\downarrow} K$ is clopen for each clopen $K$. By @thm:prd-recover (1) it suffices to show that $\operatorname{ClopUp} X$ is a Heyting algebra. For $U, V \in \operatorname{ClopUp} X$ put $U \to V = X \setminus \mathord{\downarrow} (U \setminus V)$. The set $U \setminus V$ is clopen, so $\mathord{\downarrow} (U \setminus V)$ is a clopen down-set. Thus $U \to V$ is a clopen up-set.

Let $W$ be a clopen up-set. Suppose that $W$ meets $\mathord{\downarrow} (U \setminus V)$ at a point $w$, with $w \le z$ for some $z \in U \setminus V$. Then $z \in W$, since $W$ is an up-set, so $W \cap U \not\subseteq V$. Conversely, if $W \cap U \not\subseteq V$, then $W$ meets $U \setminus V$. So $W \cap U \subseteq V$ exactly when $W \subseteq U \to V$, and $U \to V$ is the largest such $W$.

(2) For all $a, b \in L$ we have $h(a) \wedge h(a \to b) = h(a \wedge (a \to b)) \le h(b)$. So $h(a \to b) \le h(a) \to h(b)$ always holds.

Suppose that $h$ keeps $\to$. Let $G \in X(M)$ and $F \in X(L)$ with $h^*(G) \subseteq F$. Let $G_0$ be the set of the $d \in M$ with $d \ge g \wedge h(f)$ for some $g \in G$ and $f \in F$. It is a filter that contains $G$ and $h(F)$. The set $L \setminus F$ is an ideal, since $F$ is prime. So the set $I$ of the $d \le h(c)$ with $c \notin F$ is an ideal of $M$.

The sets $G_0$ and $I$ are disjoint. Otherwise $g \wedge h(f) \le h(c)$ with $g \in G$, $f \in F$ and $c \notin F$. Then $g \le h(f) \to h(c) = h(f \to c)$, so $f \to c \in h^*(G) \subseteq F$. So $F$ contains $f \wedge (f \to c)$, which lies below $c$, and $c \in F$. That is false.

By @thm:mdi-prime-ideal and @lem:mdi-prime-complement some prime filter $G'$ contains $G_0$ and misses $I$. Then $G \subseteq G'$ and $F \subseteq h^*(G')$. If $c \notin F$, then $h(c) \in I$, so $c \notin h^*(G')$. Thus $h^*(G') = F$.

Conversely, suppose that the condition holds, and let $a, b \in L$. Suppose that $h(a) \to h(b) \not\le h(a \to b)$. By the remark after @thm:mdi-prime-ideal, some prime filter $G$ of $M$ contains $h(a) \to h(b)$ and not $h(a \to b)$. Then $a \to b \notin h^*(G)$. By @eq:prd-esakia-down there is an $F \supseteq h^*(G)$ with $a \in F$ and $b \notin F$.

The condition gives a $G' \supseteq G$ with $h^*(G') = F$. So $h(a) \in G'$ and $h(b) \notin G'$, while $h(a) \to h(b) \in G \subseteq G'$. Then $G'$ contains $h(a) \wedge (h(a) \to h(b))$, which lies below $h(b)$. That is false, so $h(a \to b) = h(a) \to h(b)$.
:::

::: example ex:prd-not-esakia (A Priestley space that fails the condition)
Let $X = \{x_0, x_1, x_2, \dots\} \cup \{x_\infty, t\}$. Give $\{x_0, x_1, \dots, x_\infty\}$ the topology of $\mathbb{N}^*$ from Chapter 3, with $x_\infty$ as the point at infinity. Make $t$ an isolated point. The only strict order relation is $x_\infty < t$, and @fig:prd-not-esakia shows the space.

This is a Priestley space. The set $\{t\}$ is a clopen up-set, and so is each $\{x_n\}$. For each $n$, the set $X \setminus \{x_n\}$ is a clopen up-set too. These sets separate $x$ from $y$ whenever $x \not\le y$.

The set $K = \{t\}$ is clopen, but $\mathord{\downarrow} K = \{x_\infty, t\}$ is not open. Since $X$ is the dual space of $\operatorname{ClopUp} X$ (@thm:prd-recover), part 1 shows that $\operatorname{ClopUp} X$ is not a Heyting algebra. Indeed, the missing object is $\{t\} \to \varnothing$, the largest clopen up-set disjoint from $\{t\}$. The clopen up-sets that miss $t$ are the finite sets of points $x_n$, and no largest one exists.

By contrast, the chain $C$ of @ex:prd-omega-dual is a Heyting algebra, with $a \to b = 1$ when $a \le b$ and $a \to b = b$ otherwise. F2 uses the same formula on the chain $0 < \tfrac{1}{2} < 1$ to show that Peirce's law needs the rule RAA (@prop:psc-peirce-not-intuitionistic). In $X(C)$ each nonempty clopen set $K$ contains some $\mathord{\uparrow} k$, since $\{\mathord{\uparrow} \omega\}$ is not open. For the least such $k$, $\mathord{\downarrow} K = \{\mathord{\uparrow} m : m \ge k\} \cup \{\mathord{\uparrow} \omega\}$. Its complement is a finite set of isolated points, so it is clopen, as part 1 predicts.
:::

::: figure fig:prd-not-esakia {fig=a14-prd-not-esakia width=0.75}
The space of @ex:prd-not-esakia. The points $x_n$ converge to $x_\infty$, and the line from $x_\infty$ up to $t$ is the only strict relation. For the clopen set $K = \{t\}$, the outlined set $\mathord{\downarrow} K$ is not open.
:::

Gehrke and van Gool prove @thm:prd-esakia from Priestley duality [@gehrkevangool2024, Propositions 4.71 and 4.72]. Their dual spaces carry the reversed order, so their conditions read $\mathord{\uparrow} K$ and $x' \le x$ [@gehrkevangool2024, Definition 4.73]. Their $x' \le x$ is $G' \supseteq G$ in the order of inclusion. They show that the Heyting algebras are dually equivalent to the spaces of part 1 with the maps of part 2. They write that this duality is originally due to Esakia in 1974 [@gehrkevangool2024, Section 4.6 and Theorem 4.74].

::: check chk:prd-heyting

1. In the down-sets of the chain $0 < 1 < 2$, find $\{0, 1\} \to \{0\}$.
2. In the open sets of $\mathbb{R}$, find $U \to \varnothing$ for $U = (0, \infty)$.
:::
