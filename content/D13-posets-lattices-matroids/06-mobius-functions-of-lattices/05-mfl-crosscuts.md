---
title: Crosscuts
---

Weisner's theorem uses one atom. This section uses all atoms at once. The value $\mu(\hat{0}, \hat{1})$ turns out to be a signed count of the sets of atoms whose join is $\hat{1}$. Here the join of the empty set is $\hat{0}$, and the join of a set $S$ is written $\bigvee S$.

## Sets of atoms

::: theorem thm:mfl-crosscut (The crosscut theorem for atoms) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice, and let $A$ be its set of atoms. For $k \ge 0$ let $N_k$ be the number of sets $S \subseteq A$ with $\lvert S \rvert = k$ and $\bigvee S = \hat{1}$. Then

$$ \mu(\hat{0}, \hat{1}) = \sum_{k \ge 0} (-1)^k N_k . $$ {#eq:mfl-crosscut}
:::

The term $k = 0$ counts the empty set, whose join is $\hat{0}$. So $N_0 = 1$ when $L$ has one element, and $N_0 = 0$ otherwise. For $L$ with one element, $A = \varnothing$ and the theorem says $\mu(\hat{0}, \hat{0}) = 1$. For $L$ with two elements, $A = \{\hat{1}\}$, $N_1 = 1$, and the theorem says $\mu(\hat{0}, \hat{1}) = -1$.

::: proof
For $y \in L$ let $g(y)$ be the sum of $(-1)^{\lvert S \rvert}$ over the sets $S \subseteq A$ with $\bigvee S = y$. We show $g(y) = \mu(\hat{0}, y)$ for all $y$. The case $y = \hat{1}$ is the theorem.

Fix $z \in L$, and let $A_z$ be the set of atoms below $z$. A set $S$ of atoms has $\bigvee S \le z$ exactly when $S \subseteq A_z$. So

$$ \sum_{y \le z} g(y) = \sum_{S \subseteq A_z} (-1)^{\lvert S \rvert} . $$

The right side is $1$ if $A_z = \varnothing$, and $0$ otherwise, since a nonempty finite set has as many subsets of even size as of odd size. In a finite lattice each $z \ne \hat{0}$ is above some atom, so $A_z = \varnothing$ exactly when $z = \hat{0}$. Hence $\sum_{y \le z} g(y) = \delta(\hat{0}, z)$ for each $z$. The function $y \mapsto \mu(\hat{0}, y)$ satisfies the same equations, by $\mu \zeta = \delta$. These equations fix the values one by one along a linear extension, as in @eq:mob-recursion. So $g(y) = \mu(\hat{0}, y)$ for all $y$.
:::

The proof gives more: $\mu(\hat{0}, y)$ is the signed count of the sets of atoms with join $y$, for each $y$. The function `MuAtoms` of `examples/D13/mobiuslat` computes $\mu$ in this way, with one pass over the subsets of $A$. The proof also works for a set $X \subseteq L \setminus \{\hat{0}\}$ in the place of $A$, as long as $X$ contains all atoms. That is all it needs: each $z \ne \hat{0}$ is then above some element of $X$. The book [@stanley2012, Corollary 3.9.4] calls this form, with the order reversed, the crosscut theorem.

::: corollary cor:mfl-atoms (Elements that are not joins of atoms) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice, and let $x \in L$ be an element that is not a join of atoms. Then $\mu(\hat{0}, x) = 0$.
:::

::: proof
No set of atoms has the join $x$. So $g(x) = 0$ in the proof of @thm:mfl-crosscut, and $g(x) = \mu(\hat{0}, x)$.
:::

In particular, $\mu(\hat{0}, \hat{1}) = 0$ when $\hat{1}$ is not a join of atoms.

::: example ex:mfl-divisor-crosscut (The divisors of 12 and of 30)
In $D_{12}$ the atoms are $2$ and $3$. The four sets of atoms have the joins $1$, $2$, $3$ and $6$, and none of them has the join $12$. So every $N_k$ is $0$, and $\mu(1, 12) = 0$. In $D_{30}$ the atoms are $2$, $3$ and $5$. A set of atoms has the join $30$ only if it holds all three. So $N_3 = 1$, the other $N_k$ are $0$, and $\mu(1, 30) = -1$.
:::

@fig:mfl-crosscut shows a lattice where several sets count. Take four points $1, 2, 3, 4$ in the plane, with $1, 2, 3$ on a line and $4$ off it. The closed sets are $\varnothing$, the four points, the lines $123$, $14$, $24$, $34$, and the whole set. They form a closure system (@def:dml-closure-system), so they form a lattice. Two atoms have a line as their join, so $N_2 = 0$. Three atoms have the join $\hat{1}$ unless they are $1, 2, 3$. So $N_3 = 3$, $N_4 = 1$, and $\mu(\hat{0}, \hat{1}) = -3 + 1 = -2$. The recursion gives the same value: $-(1 - 4 + 2 + 3 \cdot 1) = -2$.

::: figure fig:mfl-crosscut {fig=d13-mfl-crosscut width=0.85}
Left: the lattice of the closed sets of four points, where $1, 2, 3$ lie on a line and $4$ does not. Right: the four sets of atoms with the join $\hat{1}$, with their signs $(-1)^k$. The sum is $-3 + 1 = -2$.
:::

## General crosscuts

The atoms cut each maximal chain of $L$ directly above $\hat{0}$. Other sets can do the same work.

::: definition def:mfl-crosscut (Crosscut) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice. A **crosscut** of $L$ is a set $C \subseteq L$ with three properties:

1. $\hat{0} \notin C$ and $\hat{1} \notin C$;
2. $C$ is an antichain;
3. each maximal chain of $L$ contains an element of $C$.
:::

Let us test the definition on the atoms. Property 2 holds, since two different atoms are incomparable. Property 3 holds when $\lvert L \rvert \ge 2$, since a maximal chain starts with $\hat{0} \lessdot c_1$, and $c_1$ is an atom. Property 1 fails only if $\hat{1}$ is an atom, that is, if $\lvert L \rvert = 2$. So the atoms form a crosscut exactly when $\lvert L \rvert \ge 3$. By the same argument with the order reversed, the same holds for the *coatoms*, the elements that $\hat{1}$ covers. A lattice with one or two elements has no crosscut at all, since its only maximal chain holds no element besides $\hat{0}$ and $\hat{1}$.

For a set $S \subseteq L$ we write $\bigwedge S$ for its meet, with $\bigwedge \varnothing = \hat{1}$.

::: theorem thm:mfl-crosscut-general (The crosscut theorem) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $C$ be a crosscut of a finite lattice $L$. Then

$$ \mu(\hat{0}, \hat{1}) = \sum_{S} (-1)^{\lvert S \rvert} , $$ {#eq:mfl-crosscut-general}

where $S$ runs over the subsets of $C$ with $\bigvee S = \hat{1}$ and $\bigwedge S = \hat{0}$.
:::

This is the **crosscut theorem**. For the crosscut of atoms, a set $S$ with $\bigvee S = \hat{1}$ has at least two elements, since $\lvert L \rvert \ge 3$. Then $\bigwedge S = \hat{0}$, and @eq:mfl-crosscut-general is @eq:mfl-crosscut. For the crosscut of coatoms, a set $S$ with $\bigwedge S = \hat{0}$ has at least two elements, since $\lvert L \rvert \ge 3$, and then $\bigvee S = \hat{1}$. So only the condition $\bigwedge S = \hat{0}$ counts.

::: proof
Plan: write $\delta(\hat{0}, \bigwedge S) \, \delta(\bigvee S, \hat{1})$ as a product of two sums of values of $\mu$, change the order of summation, and show that only pairs inside one down-set $Q$ survive.

Let $U$ be the set of the elements above some element of $C$, and $D$ the set of the elements below some element of $C$. Each $y \in L$ lies on a maximal chain, and this chain meets $C$ in an element comparable with $y$, so $L = D \cup U$. If $c \le y \le c'$ with $c, c' \in C$, then $c = c'$, since $C$ is an antichain, and so $y \in C$. So $D \cap U = C$. Let $Q = L \setminus U$. It is a down-set, since $U$ is an up-set, and $Q = D \setminus C$. Since $C$ is not empty and $\hat{0} \notin C$, we get $\hat{0} \in Q$ and $\hat{1} \in U$.

Step 1. Let $w \in Q$, and let $C_w$ be the set of the elements of $C$ above $w$. We show: for $y \ge w$, some element of $C_w$ is below $y$ if and only if $y \notin Q$. If $c \le y$ with $c \in C_w$, then $y \in U$. Conversely let $y \ge w$ with $y \in U$. A maximal chain through $w$ and $y$ meets $C$ in some $c$. If $c \le w$, then $w \in U$, which is false. So $c > w$. If $c \le y$, we are done. If $c > y$, then $y \in D \cap U = C$, and $y \in C_w$ is below $y$.

Step 2. For $T \subseteq C$ we have $\delta(\hat{0}, \bigwedge T) = \sum_{w \le \bigwedge T} \mu(\hat{0}, w)$ and $\delta(\bigvee T, \hat{1}) = \sum_{y \ge \bigvee T} \mu(y, \hat{1})$. Let $h$ be the right side of @eq:mfl-crosscut-general. Then

$$ h = \sum_{T \subseteq C} (-1)^{\lvert T \rvert} \delta \Bigl( \hat{0}, \bigwedge T \Bigr) \, \delta \Bigl( \bigvee T, \hat{1} \Bigr) = \sum_{w, y \in L} \mu(\hat{0}, w) \, \mu(y, \hat{1}) \, s(w, y) , $$

where $s(w, y)$ is the sum of $(-1)^{\lvert T \rvert}$ over the sets $T \subseteq C$ with $w \le \bigwedge T$ and $\bigvee T \le y$. The empty set satisfies both conditions. A nonempty $T$ satisfies them exactly when $w \le c \le y$ for each $c \in T$. So $s(w, y) = 1$ if no $c \in C$ has $w \le c \le y$, and $s(w, y) = 0$ otherwise. The pairs $w$, $y$ run over all of $L \times L$, also when $w \not\le y$.

Step 3. Fix $w$, and let $\sigma(w) = \sum_y \mu(y, \hat{1}) \, s(w, y)$. We use $\sum_{y \in L} \mu(y, \hat{1}) = \delta(\hat{0}, \hat{1}) = 0$, since $\lvert L \rvert \ge 3$, and $\sum_{y \ge v} \mu(y, \hat{1}) = \delta(v, \hat{1})$ for each $v$.

- If $w \in U \setminus C$, then no $c \in C$ is above $w$: such a $c$ would be above an element of $C$ below $w$, so equal to it, and then $w \in C$. So $s(w, y) = 1$ for all $y$, and $\sigma(w) = 0$.
- If $w \in C$, then $w$ is the only element of $C$ above $w$. So $s(w, y) = 1$ exactly when $y \not\ge w$, and $\sigma(w) = 0 - \delta(w, \hat{1}) = 0$.
- If $w \in Q$, then $s(w, y) = 1$ for $y \not\ge w$. For $y \ge w$, Step 1 gives $s(w, y) = 1$ exactly when $y \in Q$. So $\sigma(w) = -\delta(w, \hat{1}) + \sum_{y \in Q, \, y \ge w} \mu(y, \hat{1})$, and $\delta(w, \hat{1}) = 0$ since $\hat{1} \notin Q$.

Step 4. So only $w \in Q$ and $y \in Q$ with $w \le y$ remain. Since $Q$ is a down-set, each $w \le y$ with $y \in Q$ lies in $Q$. Hence

$$ h = \sum_{y \in Q} \mu(y, \hat{1}) \sum_{w \le y} \mu(\hat{0}, w) = \sum_{y \in Q} \mu(y, \hat{1}) \, \delta(\hat{0}, y) = \mu(\hat{0}, \hat{1}) , $$

because $\hat{0} \in Q$.
:::

The tests of `examples/D13/mobiuslat` list every crosscut of every lattice with at most 7 elements and check @eq:mfl-crosscut-general for each of them.

::: check chk:mfl-crosscuts

1. In $\Pi_4$ a set of atoms is a set of pairs, that is, the set of edges of a graph on the points $1, 2, 3, 4$. Its join is $\hat{1}$ exactly when the graph is connected. There are 16 connected graphs with three edges, 15 with four, 6 with five and 1 with six. Find $\mu(\hat{0}, \hat{1})$.
2. In $N_5$, with the names of @ex:mfl-pentagon-algebra, which of the sets $\{a, b\}$, $\{b, c\}$, $\{a, c\}$ are crosscuts? Check @eq:mfl-crosscut-general for each crosscut among them.
3. Why does the proof of @thm:mfl-crosscut need each $z \ne \hat{0}$ to be above an atom?
:::
