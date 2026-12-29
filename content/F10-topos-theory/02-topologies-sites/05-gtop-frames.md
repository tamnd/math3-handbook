---
title: Frames and locales
---

The open cover topology on $\mathsf{Open}(X)$ uses only the order of the open sets. A family covers $U$ when its join is $U$. This section asks which posets carry such a topology. The answer is the frames, and the frames bring a logic with them.

## Frames

::: definition def:gtop-frame (Frame) {lean="none: Mathlib has frames as the class Order.Frame, and this chapter has no Lean ties"}
A **frame** is a complete lattice $L$ (@prop:lim-complete-lattice) in which finite meets distribute over all joins: for each $a \in L$ and each family $(b_i)_{i \in I}$ in $L$,
$$ a \wedge \bigvee_{i \in I} b_i = \bigvee_{i \in I} (a \wedge b_i) . $$
A *map of frames* $L \to M$ is a map that keeps finite meets and all joins.
:::

The category of *locales* is the opposite of the category of frames. A continuous map $X \to Y$ gives the map of frames $\mathsf{Open}(Y) \to \mathsf{Open}(X)$ that takes inverse images, so a locale behaves like a space. We do not need locales in this chapter. Chapter 7 uses them.

::: example ex:gtop-frames (Frames and a lattice that is not one)
1. *Open sets.* In $\mathsf{Open}(X)$ the join of a family is its union, and the meet of two open sets is their intersection. The law is $U \cap \bigcup_i V_i = \bigcup_i (U \cap V_i)$. The meet of an infinite family is the interior of the intersection, and the law says nothing about it.
2. *Sieves.* The sieves on an object $c$ are the subpresheaves of $\mathsf{y}(c)$ by @prop:pshf-omega-forced. By @prop:pshf-sub-lattice they form a frame, with unions as joins and intersections as meets.
3. *Chains and finite lattices.* A complete chain such as the interval $[0, 1]$ is a frame, since $\min(a, \sup_i b_i) = \sup_i \min(a, b_i)$. A finite lattice is complete, so it is a frame if and only if it is distributive.
4. *A lattice that is not a frame.* Let $M_3$ have the elements $0$, $a$, $b$, $c$, $1$, where $a$, $b$ and $c$ are not comparable. Then $a \wedge (b \vee c) = a$, but $(a \wedge b) \vee (a \wedge c) = 0$.
:::

## The join topology

A frame is a poset, so it is a small category, and a sieve on $a$ is a down-set of elements below $a$.

::: proposition prop:gtop-join-topology (The join topology of a frame) {lean="none: the proof is a short check of the three axioms, and this chapter has no Lean ties"}
Let $L$ be a frame. For each $a \in L$, let $J(a)$ be the set of the sieves $S$ on $a$ with $\bigvee S = a$. Then $J$ is a Grothendieck topology on $L$, the *join topology*. On $\mathsf{Open}(X)$ it is the open cover topology.
:::

::: proof
We check the axioms of @def:gtop-topology. *Maximality.* The join of all elements below $a$ is $a$. *Stability.* Let $S \in J(a)$ and $b \le a$. The pullback $b^* S$ is the set of the $s \in S$ with $s \le b$. Since $S$ is a down-set, $b^* S$ is also the set of the $s \wedge b$ for $s \in S$. The frame law gives
$$ \bigvee b^* S = \bigvee_{s \in S} (b \wedge s) = b \wedge \bigvee S = b \wedge a = b . $$
*Transitivity.* Let $S \in J(a)$, and let $R$ be a sieve on $a$ with $s^* R \in J(s)$ for each $s \in S$. Then $s = \bigvee s^* R \le \bigvee R$ for each $s \in S$, so $a = \bigvee S \le \bigvee R \le a$. In $\mathsf{Open}(X)$ the join is the union, so $J$ is the topology of @ex:gtop-open-cover.
:::

Only stability uses the frame law. In @exr:gtop-frame-iff you show the converse. If the sieves with join $a$ form a topology on a complete lattice, then the lattice is a frame.

## The logic of a frame

By @prop:pshf-complete-heyting, each frame is a Heyting algebra, with
$$ a \Rightarrow b = \bigvee \{ x \in L : x \wedge a \le b \} . $$
So $\neg a = a \Rightarrow 0$ is the largest $x$ with $x \wedge a = 0$. In $\mathsf{Open}(X)$, the negation $\neg U$ is the interior of $X \setminus U$. An element $a$ is *regular* if $\neg\neg a = a$. In @fig:gtop-regular, the set $U = (0, 1) \cup (1, 2) \cup (3, 4)$ is not regular, and $\neg\neg U = (0, 2) \cup (3, 4)$.

::: figure fig:gtop-regular {fig=f10-gtop-regular width=0.9}
An open set $U$ of the line, its negation $\neg U$, and its double negation $\neg\neg U$. The negation is the interior of the complement. The point $1$ is not in $U$, but it comes back in $\neg\neg U$. The program computes the three sets from the intervals and checks that $\neg\neg\neg U = \neg U$.
:::

::: proposition prop:gtop-regular-elements (Regular elements form a Boolean algebra) {lean="none: Mathlib has the regular elements of a Heyting algebra as Heyting.Regular, and this chapter has no Lean ties"}
Let $L$ be a frame, and let $L_{\neg\neg}$ be the set of its regular elements. Then $L_{\neg\neg}$ is a complete lattice. Its meets are the meets in $L$, and the join of a family $(a_i)$ is $\neg\neg \bigvee_i a_i$. With the complement $a' = \neg a$, it is a Boolean algebra (@def:bool-algebra), except that $0 = 1$ when $L$ has one element.
:::

::: proof
We first collect five rules for elements $a$, $b$, $x$, $y$ of $L$.

1. $a \le \neg\neg a$, since $a \wedge \neg a = 0$.
2. If $a \le b$, then $\neg b \le \neg a$, since $x \wedge b = 0$ implies $x \wedge a = 0$.
3. $\neg\neg\neg a = \neg a$. Rule 1 for $\neg a$ gives $\neg a \le \neg\neg\neg a$. Rule 2 applied to rule 1 gives the other inequality.
4. $\neg \bigvee_i a_i = \bigwedge_i \neg a_i$, since $x \wedge \bigvee_i a_i = 0$ if and only if each $x \wedge a_i = 0$, by the frame law.
5. $\neg\neg(x \wedge y) = \neg\neg x \wedge \neg\neg y$. Rule 2 gives $\le$. For $\ge$, let $z = \neg(x \wedge y)$. Then $z \wedge x \wedge y = 0$, so $z \wedge x \le \neg y = \neg\neg\neg y$ by rule 3. So $z \wedge x \wedge \neg\neg y = 0$, and in the same way $z \wedge \neg\neg y \wedge \neg\neg x = 0$. Hence $\neg\neg x \wedge \neg\neg y \le \neg z$.

*Meets.* Let $a_i \in L_{\neg\neg}$ and $m = \bigwedge_i a_i$ in $L$. Rule 2 gives $\neg\neg m \le \neg\neg a_i = a_i$ for each $i$, so $\neg\neg m \le m$, and $m$ is regular by rule 1. So $L_{\neg\neg}$ has all meets of $L$, the empty meet $1$ included. It is a complete lattice by @prop:lim-complete-lattice.

*Joins.* The element $\neg\neg \bigvee_i a_i$ is regular by rule 3 and lies above each $a_i$ by rule 1. If $b$ is regular and $b \ge a_i$ for each $i$, then $b = \neg\neg b \ge \neg\neg \bigvee_i a_i$ by rule 2. So $\neg\neg \bigvee_i a_i$ is the join in $L_{\neg\neg}$. We write $a \sqcup b$ for the join of two elements.

*Laws.* The commutative laws and the laws for $0$ and $1$ hold in each lattice, and $0 = \neg 1$ is regular. For $a$ regular, $\neg a$ is regular by rule 3. Then $a \wedge \neg a = 0$, and $a \sqcup \neg a = \neg(\neg a \wedge \neg\neg a) = \neg 0 = 1$ by rule 4. For regular $a$, $b$, $c$, rule 5 and the frame law give
$$ a \wedge (b \sqcup c) = \neg\neg a \wedge \neg\neg(b \vee c) = \neg\neg\bigl((a \wedge b) \vee (a \wedge c)\bigr) = (a \wedge b) \sqcup (a \wedge c) . $$
The other distributive law follows from this one in each lattice: $(a \sqcup b) \wedge (a \sqcup c) = a \sqcup (a \wedge c) \sqcup (b \wedge c) = a \sqcup (b \wedge c)$. Last, $0 = 1$ in $L_{\neg\neg}$ only if $0 = 1$ in $L$.
:::

So each frame has a Boolean part, and the operation $\neg\neg$ moves each element into it. In $\mathsf{Open}(X)$ we have $\neg\neg U = \operatorname{int}(\overline{U})$, so the regular elements are the interiors of closed sets. Chapter 8 turns $\neg\neg$ into the "not not" topology. The regular open sets of the line also give a frame that does not come from a space.

::: example ex:gtop-pointless (A frame without points)
Let $L$ be the frame of the regular open subsets of $\mathbb{R}$. It is a Boolean algebra by @prop:gtop-regular-elements, and it has no *atom*, that is, no minimal element other than $0$. Indeed, a regular $U \ne \varnothing$ contains an interval $(a, b)$, and $\operatorname{int}(\overline{(a, c)}) = (a, c)$ with $c = (a + b)/2$ is a smaller nonzero regular set.

Suppose that $L$ is isomorphic to $\mathsf{Open}(Y)$ for a space $Y$. Then $\mathsf{Open}(Y)$ is Boolean, so each open set $U$ has $U \cup \neg U = Y$, and each open set is closed. As $L \ne \{0\}$, there is a point $y \in Y$. Its closure $C = \overline{\{y\}}$ is closed, so open. Each open set that meets $C$ contains $y$, since $C$ is the closure of $\{y\}$. Let $U \subseteq C$ be open and nonempty. Then $y \in U$. The set $C \setminus U$ is open, since $U$ is closed. It misses $y$, so it is empty, and $U = C$. Thus $C$ is an atom of $\mathsf{Open}(Y)$. An isomorphism keeps atoms, so $L$ has an atom. This is false, so $L$ is not the frame of open sets of a space.
:::

Section 7.7 shows that the sheaves on this frame have no points.

::: check chk:gtop-frames
1. The chain $0 < a < 1$ is a frame. Compute $\neg a$ and $\neg\neg a$, and list the regular elements.
2. In $\mathsf{Open}(\mathbb{R})$, find $\neg U$ and $\neg\neg U$ for $U = \mathbb{R} \setminus \{0\}$.
3. Why does the transitivity step in @prop:gtop-join-topology not use the frame law?
:::
