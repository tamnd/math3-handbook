---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC.

::: exercise exr:cnch-chain {level=1}
Find a Δ-system with three members among the sets $\{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 5\}, \{5, 6\}, \{6, 7\}, \{7, 8\}$. Can its root be nonempty? How many members can a Δ-system in this family have?
:::

::: exercise exr:cnch-countable-family {level=1}
1. Show that the family $\{0\}, \{0, 1\}, \{0, 1, 2\}, \dots$ contains no Δ-system with three members, and so no infinite one.
2. Let $n \in \omega$, and let $(A_i)_{i \in I}$ be an infinite family of sets with at most $n$ elements. Show that there is an infinite $J \subseteq I$ such that $(A_i)_{i \in J}$ is a Δ-system. Where does your proof use the bound $n$?
:::

::: exercise exr:cnch-collapse-antichain {level=1}
Find an antichain of size $\aleph_1$ in $\operatorname{Fn}(\omega, \omega_1)$. Then find a *maximal* antichain of this size in which each condition has exactly two elements. Why is there no antichain of size $\aleph_2$?
:::

::: exercise exr:cnch-aleph-three {level=1}
Let GCH be true in $M$, and let $G$ be generic on $\operatorname{Fn}(\omega_3^M \times \omega, 2)$ over $M$. What is $2^{\aleph_0}$ in $M[G]$? In $M[G]$, how many reals are in $M$, and how many are not?
:::

::: exercise exr:cnch-power-omega-one {level=2}
Let GCH be true in $M$, and let $G$ be generic on $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ over $M$. Show that $2^{\aleph_1} = \aleph_2$ is true in $M[G]$. So $\omega$ and $\omega_1$ have equally many subsets there. What is $2^{\aleph_2}$ in $M[G]$?
:::

::: exercise exr:cnch-aleph-omega-rows {level=2}
Let $\kappa$ be an infinite cardinal of $M$, and let $G$ be generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$. There is no other hypothesis.

1. Show that $2^{\aleph_0}$ of $M[G]$ is the cardinal that $M$ calls $\kappa^{\aleph_0}$.
2. Let $2^{\aleph_0} = \aleph_{\omega + 5}$ in $M$, and let $\kappa = \omega_\omega^M$. What is $2^{\aleph_0}$ in $M[G]$?
:::

::: hint exr:cnch-aleph-omega-rows
In $M[G]$ we have $2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} \ge \kappa^{\aleph_0}$.
:::

::: exercise exr:cnch-perfect-set {level=2}
Let $c$ be a Cohen real over $M$. A tree $T \subseteq 2^{< \omega}$ is *perfect* if it is not empty and each element of $T$ has two incompatible extensions in $T$. Show that $M[c]$ contains a perfect tree $T$ such that each $x \in [T]$ is a Cohen real over $M$.
:::

::: hint exr:cnch-perfect-set
The conditions $\operatorname{Fn}(2^{< \omega}, 2^{< \omega})$ give a function $d$ that writes a finite word at each node of the tree $2^{< \omega}$. Read the words along a branch $y$, and write the digits of $y$ between them.
:::

::: exercise exr:cnch-null-sets {level=2}
Let $c$ be a Cohen real over $M$.

1. Show that $c$ is in no closed set of measure zero with a code in $M$: if $T \in M$ is a tree and $[T]$ has measure zero, then $c \notin [T]$.
2. Find a set $H$ of measure zero with $c \in H$ that has a code in $M$. The code is a sequence in $M$ of sequences of finite words $s$. It says which sets $N_s$ cover $H$.
:::

::: exercise exr:cnch-ch-stays {level=2}
Let $c$ be a Cohen real over $M$. Show that $2^{\aleph_0}$ is the same cardinal in $M$ and in $M[c]$. So if CH is true in $M$, then it is true in $M[c]$. In this case, show that $M[c]$ has a set of reals of size $2^{\aleph_0}$ and of measure zero that contains all reals of $M$.
:::

::: exercise exr:cnch-stationary {level=2}
Let $\mathbb{P}$ have the ccc in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. Let $C \in M[G]$ be a club in $\omega_1$. Show that there is a club $D \in M$ in $\omega_1$ with $D \subseteq C$.
2. Let $S \in M$ be a stationary subset of $\omega_1$ in $M$. Show that $S$ is stationary in $M[G]$.
:::

::: hint exr:cnch-stationary
Approximate the function that sends $\alpha$ to the least element of $C$ above $\alpha$.
:::

::: exercise exr:cnch-diamond {level=2}
Let $\mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$, let $G$ be generic on $\mathbb{P}$ over $M$, and let $g = \bigcup G$. For $\alpha < \omega_1$ let $A_\alpha = \{\xi < \alpha : g(\alpha + \xi) = 1\}$. Show that $(A_\alpha : \alpha < \omega_1)$ is a diamond sequence in $M[G]$. So $\Diamond$ is true in $M[G]$, and by @thm:gchl-suslin-tree there is a Suslin tree in $M[G]$.
:::

::: hint exr:cnch-diamond
Given names for a set $A \subseteq \omega_1$ and a club $C$, build $p_0 \ge p_1 \ge \dots$ so that $q = \bigcup_n p_n$ knows $A \cap \delta$ and forces $\delta \in C$, where $\delta$ is a limit ordinal with $\operatorname{dom}(q) \subseteq \delta$. What can you still add to $q$?
:::

::: exercise exr:cnch-no-list {level=2}
Let $N$ and $A = \{a_n : n \in \omega\}$ be as in @sec:cnch-symmetric.

1. Show directly that the name $\dot{\ell}$ in @ex:cnch-list-name has no support. Why does this not yet prove that the list $n \mapsto a_n$ is not in $N$?
2. Show that $A \in N$, and that each function $f: \omega \to A$ in $N$ has a finite range.
3. Show that in $N$ the set $A$ is not the union of a sequence $(F_n)_{n \in \omega}$ of finite sets.
:::

::: exercise exr:cnch-continuity {level=3}
Show that in $N$ there are a point $b \in \mathbb{R}$ and a function $f: \mathbb{R} \to \mathbb{R}$ with these two properties: $f(x_n) \to f(b)$ for each sequence with $x_n \to b$, and $f$ is not continuous at $b$. Where does the usual proof that this is impossible use choice?
:::

::: hint exr:cnch-continuity
Send $a \subseteq \omega$ to the number $\sum_{n \in a} 2 \cdot 3^{-n-1}$. The image of $A$ is an infinite bounded set of real numbers without a one-to-one sequence.
:::

::: exercise exr:cnch-one-real {level=3}
Let $\kappa$ be an infinite cardinal of $M$, and let $G$ be generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$. Show that each $x \subseteq \omega$ in $M[G]$ is in $M[c]$ for some Cohen real $c \in M[G]$ over $M$.
:::

::: hint exr:cnch-one-real
How many rows does a nice name for $x$ use?
:::

::: exercise exr:cnch-aleph-omega-one {level=3}
Let GCH be true in $M$, and let $\kappa = \omega_{\omega_1}^M$, the supremum of the $\omega_\alpha^M$ with $\alpha < \omega_1^M$.

1. Show in $M$ that $\kappa^{\aleph_0} = \kappa$. Do not use @prop:cof-gch-powers for $\kappa$. Ask where the range of a function $\omega \to \kappa$ can lie.
2. Conclude: if ZF is consistent, then so is ZFC with $2^{\aleph_0} = \aleph_{\omega_1}$. So the continuum can be a singular cardinal.
3. Show that $2^{\aleph_1} = \aleph_{\omega_1 + 1}$ is true in $M[G]$, for $G$ generic on $\operatorname{Fn}(\kappa \times \omega, 2)$.
:::

::: exercise exr:cnch-linear-order {level=4 source=halpernlevy1971}
Halpern and Lévy proved that in $N$ each Boolean algebra has a prime ideal. Their proof is long, and we do not give it. In ZF the prime ideal theorem implies that each set has a linear order. This exercise proves the last statement for $N$ directly. We use the notation of @sec:cnch-symmetric. For a finite $E \subseteq \omega$ let $p \restriction E$ be the part of the condition $p$ in the rows of $E$.

1. Let $E$ be a support of all names in $\bar{\tau}$. Show that $p \Vdash_N \varphi(\bar{\tau})$ implies $p \restriction E \Vdash_N \varphi(\bar{\tau})$.
2. Let $x \in N$ be the value of a name in $\mathrm{HS}$ with the support $E_1$, and also of one with the support $E_2$. Show that $x$ is the value of a name in $\mathrm{HS}$ with the support $E_1 \cap E_2$. So there is a least finite set $e(x)$ that supports a name of $x$.
3. Let $X \in N$. Find an ordinal $\alpha$ and a function $K \in N$ with these properties: the arguments of $K$ are pairs $(s, \xi)$, where $s$ is a finite sequence of different elements of $A$ and $\xi < \alpha$; and for each $x \in X$ and each support $E$ of a name of $x$ there is an argument $(s, \xi)$ with $K(s, \xi) = x$ such that the terms of $s$ are the rows $a_n$ with $n \in E$.
4. Show that in $N$ there is a one-to-one function from $X$ into $A^{< \omega} \times \alpha$, where $A^{< \omega}$ is the set of the finite sequences in $A$. Conclude that $X$ has a linear order in $N$.
5. Why does this not contradict @thm:cnch-no-choice?
:::

::: hint exr:cnch-linear-order
For part 2 let $p$ force that the two names are equal, and use only the rows of $E_1 \cup E_2$. Suppose that $\pi, \pi' \in \operatorname{fix}(E_1 \cap E_2)$ and $\pi(p), \pi'(p) \in G$. Show that $\pi \sigma_1$ and $\pi' \sigma_1$ have the same value: move $E_2 \setminus E_1$ to fresh rows. For part 3 number the orbits of the pairs $(\sigma, t)$, where $t$ is a finite sequence of numbers whose range supports $\sigma$.
:::

::: exercise exr:cnch-largest {level=2 compute=true}
Use the package `examples/F9/cohen`, or write your own program.

1. Find the size of a largest family of pairs without a Δ-system of three members on $3, 4, 5, 6$ and $7$ points, and the same for triples on $4$, $5$ and $6$ points.
2. For triples on $6$ points the number is smaller than $20$. Explain why. Then check the family of $20$ triples in @ex:cnch-twenty, and check that each other triple on its $12$ points makes a Δ-system with two of its members.
:::

::: exercise exr:cnch-lean {level=2 lean=true}
Prove in Lean the finite Δ-system lemma for pairs: if `F : Finset (Finset ℕ)` has at least seven members and each member has two elements, then `F` has three different members `A`, `B`, `C` with `A ∩ B = A ∩ C` and `A ∩ B = B ∩ C`. Follow the proof at the start of @sec:cnch-delta-system.
:::

## Talk about it

- *Explain to a friend.* A countable set $M[G]$ contains "$\aleph_2$ real numbers". Explain what this says, without the word "forcing".
- Is CH now settled, open, or a bad question? Collect one argument for each answer.
- *Teach it.* Write two different numbers from $1$ to $6$ on each card, and no card twice. How many cards guarantee three cards that share one number or are pairwise disjoint? Let the group find the two triangles.
- Project: draw a table with $4$ rows and $20$ columns. Fill it with coin tosses, and mark in each pair of rows the first column with a difference. How many entries of the table do you need to see that all rows are different?
