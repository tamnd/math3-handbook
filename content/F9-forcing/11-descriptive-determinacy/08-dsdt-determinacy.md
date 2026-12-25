---
title: What determinacy gives
---

Why should somebody who studies sets of reals care about games? For many properties of a set $A$ there is a game such that a winning strategy *is* a proof that $A$ has the property. This section shows two such games. It works in ZF with countable choice for sets of reals.

## The game for perfect sets

Let $A \subseteq \mathcal{C}$. In the *perfect set game* player I writes a finite sequence $s_0$ of bits, which can be empty. Player II writes one bit $b_0$. Then I writes a finite sequence $s_1$, and II writes a bit $b_1$, and so on. The result is

$$ x = s_0{}^\frown b_0{}^\frown s_1{}^\frown b_1{}^\frown s_2{}^\frown \cdots \in \mathcal{C} , $$ {#eq:dsdt-perfect-play}

and I wins if $x \in A$. So I can write much, but II decides again and again where the path goes.

::: theorem thm:dsdt-perfect-set-game (The perfect set game)
1. Player I has a winning strategy if and only if $A$ has a perfect subset.
2. Player II has a winning strategy if and only if $A$ is countable.
:::

::: proof
1. Let $\tau$ be a winning strategy of I. For each $z \in \mathcal{C}$ let II play the bits of $z$, and let $f(z)$ be the result. Then $f(z) \in A$. If $z$ and $z'$ differ first at the place $n$, then the plays agree up to $s_n$ and then differ. So $f$ is injective, and it is continuous. So $f(\mathcal{C})$ is a perfect subset of $A$. Conversely, let $P \subseteq A$ be perfect. Player I takes care that after each of her moves both answers $0$ and $1$ lead to a finite sequence $p$ with $[p] \cap P \ne \emptyset$. She can do this: if $[p] \cap P \ne \emptyset$, then this set has two points, and she plays up to the first place where they differ. In the end $x$ is a limit of points of the closed set $P$, so $x \in P \subseteq A$.

2. Let $A = \{a_0, a_1, \dots\}$. In his move $b_n$ player II writes the bit that $a_n$ does not have at this place. So $x \ne a_n$ for all $n$. Conversely, let $\rho$ be a winning strategy of II. Consider positions $p$ that follow $\rho$ and in which I has the move. Call $p$ *good* for $x$ if the bits written in $p$ form an initial segment of $x$. The empty position is good for each $x$. Suppose that each position that is good for $x$ has a longer one that extends it by one round and is good for $x$. Then $x$ is the result of a play that follows $\rho$, so $x \notin A$. So for each $x \in A$ there is a $p$ that is good for $x$ such that no extension by one round is good for $x$.

   Such a $p$ determines $x$. Let $n$ be the number of bits written in $p$. For each $i \ge 0$ player I could write $x_n, \dots, x_{n + i - 1}$. The answer $b$ of $\rho$ is not $x_{n + i}$, since otherwise the new position is good for $x$. So $x_{n + i} = 1 - b$. This computes $x_n, x_{n + 1}, \dots$ one after another from $p$ and $\rho$. There are only countably many positions $p$, so $A$ is countable.
:::

## The game of Banach and Mazur

Let $A \subseteq \mathcal{N}$. In the **Banach-Mazur game** the players in turn write *nonempty* finite sequences $s_0, s_1, s_2, \dots$ of numbers. Player I begins. She wins if $x = s_0{}^\frown s_1{}^\frown s_2{}^\frown \cdots$ is in $A$. In other words: the players choose basic open sets, each inside the last one, and I wins if the common point is in $A$.

::: figure fig:dsdt-banach-mazur {fig=f9-dsdt-banach-mazur width=0.95}
The game of Banach and Mazur on a line. Each player answers with a smaller interval inside the last one. The intervals shrink to one point. II avoids one nowhere dense set $F_n$ in each of his moves, so the point is outside of $\bigcup_n F_n$.
:::

::: example ex:dsdt-bm-strategy (A strategy for a meagre set)
Let $A$ be the set of the $x \in \mathcal{N}$ in which $0$ occurs only finitely often. Then $A = \bigcup_n F_n$, where $F_n$ is the closed set of the $x$ with $x_i \ne 0$ for all $i \ge n$. Each $F_n$ is nowhere dense, so $A$ is meagre. Player II always writes the sequence $(0)$. Then $x$ contains infinitely many zeros, so II wins. For a general meagre set his move number $n$ must avoid the set number $n$, as the next proof shows.
:::

::: theorem thm:dsdt-banach-mazur (Banach and Mazur)
1. Player II has a winning strategy if and only if $A$ is meagre.
2. Player I has a winning strategy if and only if $[s] \setminus A$ is meagre for some finite sequence $s$.
:::

::: proof
1. Let $A \subseteq \bigcup_n F_n$ with closed nowhere dense sets $F_n$. In his move number $n$ player II extends the position $p$ to a longer sequence $p'$ with $[p'] \cap F_n = \emptyset$. So $x \notin A$. Conversely, let $\rho$ be a winning strategy of II. As in the last proof, for each $x \in A$ there is a position $p$ that is good for $x$ and has no extension by one round that is good for $x$. Let $K_p$ be the set of all $x$ with this property for $p$. So $A \subseteq \bigcup_p K_p$, a countable union. We show that $K_p$ is nowhere dense. Let $q$ be the sequence written in $p$, and let $t$ be any proper extension of $q$. If I writes the rest of $t$, then $\rho$ answers with some $u$. The new position is good for each $x \in [t^\frown u]$. So $[t^\frown u] \cap K_p = \emptyset$. So each open set contains an open set that does not meet $K_p$.

2. Let $\tau$ be a winning strategy of I, and let $s$ be her first move. From then on II begins, and I answers with $\tau$ and always gets a point of $A$. So in the game inside $[s]$ in which II begins and wants a point of $[s] \setminus A$, the other player has a winning strategy. By part 1 this set is meagre. Conversely, let $[s] \setminus A$ be meagre. We can take $s$ longer, so $s \ne \emptyset$. Player I writes $s$. After that she avoids $[s] \setminus A$ with the strategy of part 1.
:::

Both games are games on $\omega$. We number the finite sequences, and a player names the number. If II must write a bit, he names any number, and only its parity counts. So the perfect set game for $A$ is a game $G(B)$, where $B$ is the preimage of $A$ under a continuous map. The same is true for the other game. This gives a method:

::: corollary cor:dsdt-regularity-from-games (Determinacy gives regularity)
Let $\Gamma$ be one of the classes $\mathbf{\Sigma}^1_n$ or $\mathbf{\Pi}^1_n$ with $n \ge 1$, or the class of all sets of reals. If $G(B)$ is determined for each $B \in \Gamma$, then each set in $\Gamma$ has the perfect set property and the property of Baire.
:::

::: proof
*Perfect subsets.* For $A \subseteq \mathcal{C}$ this is @thm:dsdt-perfect-set-game. We move a set $A \subseteq \mathcal{N}$ into $\mathcal{C}$ by the map $e$ that writes $x$ as $x_0$ ones, a zero, $x_1$ ones, a zero, and so on. This $e$ is a homeomorphism from $\mathcal{N}$ to the set of the sequences of bits with infinitely many zeros. By @prop:dsdt-closure $e(A)$ is in $\Gamma$. A perfect subset of $e(A)$ is compact, so its preimage under $e$ is a perfect subset of $A$.

*The property of Baire.* Let $A \in \Gamma$, and let $U$ be the union of all $[s]$ for which $[s] \setminus A$ is meagre. Then $U \setminus A$ is meagre, as a countable union. We play the Banach-Mazur game for $A \setminus U$. If I had a winning strategy, then $[s] \setminus (A \setminus U)$ would be meagre for some $s$. Then $[s] \setminus A$ is meagre, so $[s] \subseteq U$, and $[s] \setminus (A \setminus U) = [s]$ is meagre, which is false. So II has a winning strategy, and $A \setminus U$ is meagre. So $A \mathbin{\triangle} U$ is meagre.
:::

::: definition def:dsdt-ad (Axiom of determinacy)
The **axiom of determinacy**, $\mathsf{AD}$, says that the game $G(A)$ is determined for each set $A \subseteq \mathcal{N}$.
:::

::: theorem thm:dsdt-ad (Consequences of determinacy)
ZF with $\mathsf{AD}$ proves:

1. each countable family of nonempty sets of reals has a choice function;
2. each set of reals has the perfect set property and the property of Baire;
3. each set $A \subseteq \mathcal{C}$ is measurable;
4. there is no well-order of the set of all reals, and so the axiom of choice is false.
:::

::: proof
Part 1 is @exr:dsdt-ad-choice. So under $\mathsf{AD}$ we have the countable choice that this section uses, and part 2 is @cor:dsdt-regularity-from-games. Part 3 is @exr:dsdt-covering-game: there I tries to play a point of $A$, while II covers the points with open sets of small measure. For part 4, suppose that the reals have a well-order. Then the recursion in the proof of @prop:dsdt-undetermined works, since strategies are coded by reals and each choice can take the least play. So some game is not determined. The direct argument is @exr:dsdt-ad-no-wellorder.
:::

Part 2 has a consequence for cardinals. Under $\mathsf{AD}$ there is no injection from $\omega_1$ into the reals: its image would be uncountable, so it would have a perfect subset, and then all reals would have a well-order. So $\omega_1$ and $2^\omega$ are two uncountable cardinals that cannot be compared.

Is $\mathsf{AD}$ a good axiom then? As an axiom for all sets it costs the axiom of choice, and that is a high price. But look at the sets that come from the axiom of choice: nobody can define them. So the proposal of Mycielski and Steinhaus [@mycielskisteinhaus1962] is used today in another way. We keep ZFC for the universe, and we ask for determinacy only for *definable* sets of reals. For the projective sets we read it in $\mathbf{V}$. We also ask if $\mathsf{AD}$ is true in the inner model $\mathbf{L}(\mathbb{R})$ (@def:cstr-relative). It contains all reals and all sets that we can construct from them. If $\mathsf{AD}$ is true there, it contains no well-order of them.

## The model of Solovay

Regularity for all sets of reals is possible without games. Forcing gives it.

::: theorem thm:dsdt-solovay (Solovay)
Assume that ZFC has a countable transitive model with an inaccessible cardinal. Then:

1. there is a countable transitive model of ZFC in which each projective set of reals is measurable, has the property of Baire and has the perfect set property;
2. there is a countable transitive model of ZF with dependent choice in which *each* set of reals has these three properties.
:::

We only state this theorem [@solovay1970]. The first model is a generic extension by a poset that makes all ordinals below the inaccessible cardinal countable, as in Section 7.7. The second one is an inner model of it. The inaccessible cardinal cannot be left out: from a model of ZF and dependent choice in which each set of reals is measurable, we get a model of ZFC with an inaccessible cardinal. But for the property of Baire no large cardinal is needed. Both results are from Saharon Shelah [@shelah1984].

::: check chk:dsdt-determinacy
1. In the perfect set game for $A = \mathcal{C}$, describe all winning strategies of I.
2. In the Banach-Mazur game, why must the sequences be nonempty?
3. Let $A$ be a set for which the Banach-Mazur game is not determined. What do you know about the property of Baire for $A$?
4. Does $\mathsf{AD}$ say that $G_X(A)$ is determined for each set $X$? Give a set $X$ for which a game on $X$ is a statement of choice.
:::
