---
title: Knowledge and agreement
---

A Bayesian game has beliefs of every order. The type $t_1$ has a belief about $t_2$; it also has a belief about what $t_2$ believes about $t_1$, and so on. This section gives a language for such statements in a finite model, with knowledge in place of belief, and proves Aumann's theorem: players with a common prior cannot agree to disagree.

## Partitions and knowledge

Let $\Omega$ be a finite set of *states*, with a probability $p$ on $\Omega$, the common prior. Each player $i$ has a partition $\Pi_i$ of $\Omega$, and $\Pi_i(\omega)$ is the cell that contains $\omega$. At the state $\omega$ player $i$ learns $\Pi_i(\omega)$ and nothing more. So she cannot tell apart two states in the same cell. An event is a subset of $\Omega$.

A finite Bayesian game is a model of this kind. Take $\Omega = T$, the prior $p$, and let $\Pi_i$ be the partition of $T$ by the type of player $i$, whose cells are the sets $\{t_i\} \times T_{-i}$. Conversely, in a model $(\Omega, p, \Pi_1, \dots, \Pi_n)$ the cell $\Pi_i(\omega)$ can serve as the type of player $i$ at $\omega$.

::: definition def:bayg-knowledge (Knowledge operator) {lean="none: no Lean tie is planned"}
The **knowledge operator** of player $i$ maps an event $E$ to the event
$$ K_i(E) = \{ \omega \in \Omega : \Pi_i(\omega) \subseteq E \} . $$
At the state $\omega$ player $i$ *knows* $E$ if $\omega \in K_i(E)$.
:::

So $K_i(E)$ is the union of the cells of $\Pi_i$ that lie inside $E$. Player $i$ knows $E$ at $\omega$ when every state that she cannot tell apart from $\omega$ is in $E$.

::: proposition prop:bayg-knowledge (Properties of knowledge) {lean="none: no Lean tie is planned"}
For all events $E$ and $F$ and every player $i$:

1. $K_i(\Omega) = \Omega$, and $K_i(E) \subseteq E$;
2. $K_i(E \cap F) = K_i(E) \cap K_i(F)$, so $E \subseteq F$ implies $K_i(E) \subseteq K_i(F)$;
3. $K_i(K_i(E)) = K_i(E)$;
4. $\Omega \setminus K_i(E) = K_i(\Omega \setminus K_i(E))$.
:::

::: proof
1. Every cell lies in $\Omega$. Since $\omega \in \Pi_i(\omega)$, the inclusion $\Pi_i(\omega) \subseteq E$ gives $\omega \in E$.
2. A set lies in $E \cap F$ if and only if it lies in $E$ and in $F$.
3. $K_i(E)$ and $\Omega \setminus K_i(E)$ are unions of cells of $\Pi_i$. If $\omega \in K_i(E)$, the cell $\Pi_i(\omega)$ lies in $K_i(E)$, so $\omega \in K_i(K_i(E))$; part 1 gives the other inclusion.
4. If $\omega \notin K_i(E)$, then the whole cell $\Pi_i(\omega)$ lies outside $K_i(E)$, since $K_i(E)$ is a union of cells. So $\omega \in K_i(\Omega \setminus K_i(E))$. Part 1 gives the other inclusion.
:::

Part 1 says that what is known is true, part 3 that a player knows what she knows, and part 4 that she knows what she does not know.

## Common knowledge

An event is common knowledge when all players know it, all know that all know it, and so on without end. Let $K(E) = K_1(E) \cap \dots \cap K_n(E)$, the event that everybody knows $E$, and let $K^m$ be the $m$-fold composition of $K$. There is a second description through one partition.

Call two states $\omega$ and $\omega'$ *connected* if there is a chain $\omega = \omega_0, \omega_1, \dots, \omega_k = \omega'$ in which each pair $\omega_{j - 1}, \omega_j$ lies in one cell of some $\Pi_i$. Connection is an equivalence relation: a chain can be reversed, and two chains can be joined. Its classes form a partition $\mathcal{M}$ of $\Omega$, the *meet* of $\Pi_1, \dots, \Pi_n$, and $\mathcal{M}(\omega)$ is the class of $\omega$.

Each cell of $\Pi_i$ lies inside one class, since its states are connected by chains of length $1$. So each class of $\mathcal{M}$ is a union of cells of each $\Pi_i$. Conversely, let $\mathcal{Q}$ be a partition whose cells are unions of cells of each $\Pi_i$. Then the two states of each link of a chain lie in one cell of $\mathcal{Q}$, so a whole chain does, and $\mathcal{M}(\omega) \subseteq \mathcal{Q}(\omega)$. So the meet is the finest partition that is coarser than each $\Pi_i$: the finest common coarsening.

::: definition def:bayg-common-knowledge (Common knowledge) {lean="none: no Lean tie is planned"}
An event $E$ is **common knowledge** at the state $\omega$ if $\mathcal{M}(\omega) \subseteq E$.
:::

::: proposition prop:bayg-common-knowledge (Common knowledge as knowledge of all orders) {lean="none: no Lean tie is planned"}
An event $E$ is common knowledge at $\omega$ if and only if $\omega \in K^m(E)$ for every $m \ge 1$.
:::

::: proof
Let $\mathcal{M}(\omega) \subseteq E$, and let $\omega' \in \mathcal{M}(\omega)$. For each $i$, $\Pi_i(\omega') \subseteq \mathcal{M}(\omega') = \mathcal{M}(\omega) \subseteq E$, so $\omega' \in K_i(E)$. So $\mathcal{M}(\omega) \subseteq K(E)$. The same argument with $K(E)$ in place of $E$ gives $\mathcal{M}(\omega) \subseteq K^2(E)$, and by induction $\mathcal{M}(\omega) \subseteq K^m(E)$ for all $m$.

Conversely, let $\omega \in K^m(E)$ for all $m \ge 1$. We show by induction on $k$ that every state $\omega'$ at the end of a chain of length $k$ from $\omega$ lies in $K^m(E)$ for all $m$. For $k = 0$ this is the assumption. Let $\omega'$ be such a state, and let $\omega''$ lie in the cell $\Pi_i(\omega')$. For every $m$, $\omega' \in K^{m + 1}(E) \subseteq K_i(K^m(E))$, so $\Pi_i(\omega') \subseteq K^m(E)$ and $\omega'' \in K^m(E)$. This is the step. So $\mathcal{M}(\omega) \subseteq K(E) \subseteq E$, by part 1 of @prop:bayg-knowledge.
:::

::: example ex:bayg-nine-states (Nine states)
Let $\Omega = \{1, \dots, 9\}$ with two players and the partitions
$$ \Pi_1 : \{1, 2, 3\}, \{4, 5, 6\}, \{7, 8, 9\}, \qquad \Pi_2 : \{1, 2, 3, 4\}, \{5, 6\}, \{7, 8\}, \{9\} . $$
The chain $1, 4, 5$ uses the cells $\{1, 2, 3, 4\}$ and $\{4, 5, 6\}$, so the meet has the two classes $\{1, \dots, 6\}$ and $\{7, 8, 9\}$. @fig:bayg-partitions draws the three partitions.

Let $E = \{1, 2, 3, 4\}$. Then $K_1(E) = \{1, 2, 3\}$ and $K_2(E) = E$. Next, $K_1(K_2(E)) = \{1, 2, 3\}$, but $K_2(K_1(E)) = \varnothing$, since no cell of $\Pi_2$ lies in $\{1, 2, 3\}$. So at the state $1$ both players know $E$, and player $1$ knows that player $2$ knows $E$, but player $2$ does not know that player $1$ knows $E$. Indeed $K(E) = \{1, 2, 3\}$ and $K^2(E) = \varnothing$. In agreement with @prop:bayg-common-knowledge, $E$ is not common knowledge at $1$, since $\mathcal{M}(1) = \{1, \dots, 6\} \not\subseteq E$. The event $\{1, \dots, 6\}$ is common knowledge at each of its states.
:::

::: figure fig:bayg-partitions {fig=c21-bayg-partitions width=0.9}
The nine states of @ex:bayg-nine-states in a $3 \times 3$ grid. Left: the partition $\Pi_1$, whose cells are the rows. Middle: the partition $\Pi_2$. Right: the meet, with the two classes $\{1, \dots, 6\}$ and $\{7, 8, 9\}$. The shaded states form the event $\{3, 4\}$ of @ex:bayg-dialogue.
:::

## Agreeing to disagree

From now on there are two players. For an event $E$ and a state $\omega$ with $p(\Pi_i(\omega)) > 0$, the *posterior* of player $i$ at $\omega$ is $q_i(\omega) = \mathbb{P}(E \mid \Pi_i(\omega))$. The posterior is constant on each cell of $\Pi_i$. We say that at $\omega$ it is **common knowledge that the posterior of player $i$ is $q_i$** if $q_i(\omega') = q_i$ for every $\omega' \in \mathcal{M}(\omega)$ with $p(\Pi_i(\omega')) > 0$. If $p$ gives every state a positive probability, this says that the event $\{\omega' : q_i(\omega') = q_i\}$ is common knowledge at $\omega$ in the sense of @def:bayg-common-knowledge.

::: lemma lem:bayg-averaging (Averaging over a partition) {lean="none: the Lean proof is exercise exr:bayg-lean-averaging"}
Let $C_1, \dots, C_r$ be disjoint events with the union $M$, let $p(M) > 0$, and let $E$ be an event with $\mathbb{P}(E \mid C_j) = q$ for every $j$ with $p(C_j) > 0$. Then $\mathbb{P}(E \mid M) = q$.
:::

::: proof
If $p(C_j) > 0$, then $p(E \cap C_j) = q \, p(C_j)$. If $p(C_j) = 0$, then $p(E \cap C_j) = 0 = q \, p(C_j)$. Add over $j$: $p(E \cap M) = q \, p(M)$, and divide by $p(M)$.
:::

::: theorem thm:bayg-aumann-agreement (Aumann's agreement theorem) {lean="none: no Lean tie is planned"}
Let $(\Omega, p, \Pi_1, \Pi_2)$ be a finite model with a common prior, let $E$ be an event, and let $\omega$ be a state with $p(\mathcal{M}(\omega)) > 0$. If at $\omega$ it is common knowledge that the posterior of player $1$ is $q_1$ and that the posterior of player $2$ is $q_2$, then
$$ q_1 = q_2 = \mathbb{P}(E \mid \mathcal{M}(\omega)) . $$
:::

::: proof
Let $M = \mathcal{M}(\omega)$. By the construction of the meet, $M$ is the union of the cells $C_1, \dots, C_r$ of $\Pi_1$ that lie in $M$, and they are disjoint. For each $C_j$ with $p(C_j) > 0$, pick $\omega' \in C_j$; then $\mathbb{P}(E \mid C_j) = q_1(\omega') = q_1$ by the assumption. By @lem:bayg-averaging, $\mathbb{P}(E \mid M) = q_1$. The same argument with the cells of $\Pi_2$ gives $\mathbb{P}(E \mid M) = q_2$.
:::

The theorem is often called the **agreement theorem**.

So two players who start from a common prior and whose posteriors are common knowledge have the same posteriors, even if their information differs. Aumann proved the theorem in 1976 [@aumann1976]. The assumption of common knowledge cannot be weakened to "each knows the posterior of the other". Take $\Omega = \{1, 2, 3, 4\}$ with the uniform prior, $\Pi_1 : \{1, 2\}, \{3, 4\}$, $\Pi_2 : \{1, 2, 3\}, \{4\}$ and $E = \{1, 4\}$. The posterior of player $1$ is $\frac12$ at every state, and that of player $2$ is $\frac13$ on $\{1, 2, 3\}$ and $1$ at $4$. At the state $1$ each player knows the posterior of the other, and the posteriors are $\frac12$ and $\frac13$. But player $2$ does not know that player $1$ knows her posterior: at the state $3$, which player $2$ cannot tell from $1$, player $1$ cannot tell $3$ from $4$. @exr:bayg-no-common-prior shows that the common prior is needed too.

::: example ex:bayg-dialogue (A dialogue)
Take the model of @ex:bayg-nine-states with the uniform prior and the event $E = \{3, 4\}$. The posteriors of player $1$ are $\frac13$ on $\{1, 2, 3\}$, $\frac13$ on $\{4, 5, 6\}$ and $0$ on $\{7, 8, 9\}$. The posteriors of player $2$ are $\frac12$ on $\{1, 2, 3, 4\}$ and $0$ on the other cells. At the state $1$ they are $\frac13$ and $\frac12$. This does not contradict the theorem: player $2$ has the posterior $\frac12$ at $1$ and $0$ at $5$, and both states lie in $\mathcal{M}(1)$, so her posterior is not common knowledge at $1$.

Now let the players announce their posteriors in turn, and let each announcement refine the partition of the listener. Player $1$ says $\frac13$; this tells player $2$ that the state is in $\{1, \dots, 6\}$, and her posterior stays $\frac12$. Player $2$ says $\frac12$; this tells player $1$ that the state is in $\{1, 2, 3, 4\}$. Her cell $\{1, 2, 3\}$ stays, and $\{4, 5, 6\}$ splits into $\{4\}$ and $\{5, 6\}$, so at the state $1$ she says $\frac13$ again. This tells player $2$ that the state is in $\{1, 2, 3\}$, and her posterior becomes $\frac13$. Now the posteriors agree. The program of this chapter runs such dialogues on random partitions, and @exr:bayg-dialogue proves that every dialogue ends with equal posteriors. This is the result named in the title of the paper of Geanakoplos and Polemarchakis, "We can't disagree forever" [@geanakoplospolemarchakis1982].
:::

## Trade and higher beliefs

A consequence concerns trade. Let $g : \Omega \to \mathbb{R}$ be the gain of player $1$ from a trade, so that player $2$ gains $-g$. A player who accepts the trade at a state expects a gain of at least $0$ there. Can both accept, and know it? Milgrom and Stokey treat this question in "Information, trade and common knowledge", to judge from its title; we know only its catalog data [@milgromstokey1982]. Here is a simple form, with a proof.

::: proposition prop:bayg-no-trade (No trade from private information) {lean="none: no Lean tie is planned"}
Let $p(\omega) > 0$ for every state, and let $A$ be the event that both players accept:
$$ A = \{ \omega : \mathbb{E}[g \mid \Pi_1(\omega)] \ge 0 \text{ and } \mathbb{E}[-g \mid \Pi_2(\omega)] \ge 0 \} . $$
If $A$ is common knowledge at $\omega$, then $\mathbb{E}[g \mid C] = 0$ for every cell $C$ of $\Pi_1$ or of $\Pi_2$ inside $\mathcal{M}(\omega)$. So no player expects a positive gain.
:::

::: proof
Let $M = \mathcal{M}(\omega) \subseteq A$. Each cell $C$ of $\Pi_1$ inside $M$ has $\mathbb{E}[g \, \mathbf{1}_C] = p(C) \, \mathbb{E}[g \mid C] \ge 0$. The cells of $\Pi_1$ inside $M$ have the union $M$, so $\mathbb{E}[g \, \mathbf{1}_M] \ge 0$. In the same way the cells of $\Pi_2$ give $\mathbb{E}[-g \, \mathbf{1}_M] \ge 0$. So $\mathbb{E}[g \, \mathbf{1}_M] = 0$. It is a sum of the numbers $\mathbb{E}[g \, \mathbf{1}_C] \ge 0$ over the cells of $\Pi_1$, so each of them is $0$; the same holds for $\Pi_2$.
:::

So if the players start from a common prior and the trade is zero-sum, private information by itself cannot make a trade that both know to be good for them. Trade needs a reason outside the model, such as a need for cash or different tastes.

The finite models of this section have one more use. In a Bayesian game a type holds beliefs about the types of others, and through them beliefs about their beliefs, of every order. One can ask the converse: can such hierarchies of beliefs serve as the types of a Bayesian game? Mertens and Zamir gave a formal model of these hierarchies and showed that it closes with a Bayesian game, and that such a game can be approximated by one with finitely many states [@mertenszamir1985].

::: theorem thm:bayg-mertens-zamir (Mertens and Zamir, stated) {lean="none: stated only"}
Harsanyi's infinite hierarchies of beliefs have a formal model, and this model closes with a Bayesian game with incomplete information: the hierarchies themselves serve as the types. Every such game can be approximated by one with a finite number of states of the world.
:::

We state the theorem as the abstract of the paper of 1985 states it [@mertenszamir1985]. We have not opened the paper, so we do not give the topology on the hierarchies or the exact sense of the approximation. The theorem justifies the start of this chapter. Whatever the players believe about each other, there is a type space that carries it, and a finite one comes close.

::: check chk:bayg-knowledge
1. In @ex:bayg-nine-states, compute $K_1(\{1, \dots, 6\})$, $K_2(\{7, 8\})$ and $K_1(\{7, 8\})$.
2. Is the event $\{7, 8, 9\}$ common knowledge at the state $8$? Is $\{7, 8\}$?
3. In @ex:bayg-dialogue, what are the posteriors at the state $7$, and are they common knowledge there?
:::
