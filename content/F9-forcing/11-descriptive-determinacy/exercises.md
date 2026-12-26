---
title: Exercises
---

A real is an element of $\mathcal{N}$. The exercises use ZFC if no other theory is named.

::: exercise exr:dsdt-six-moves {level=1}
Two players write six bits in turn, and I begins. Player I wins if the number of ones is divisible by $4$. Who has a winning strategy? Give it. What changes if II begins?
:::

::: exercise exr:dsdt-rationals {level=1}
Show that the set $\mathbb{Q}$ of the rational numbers is a $\boldsymbol{\Sigma}^0_2$ subset of $\mathbb{R}$, and that it is not $\boldsymbol{\Pi}^0_2$. (The definition of the classes for $\mathbb{R}$ is the same.)
:::

::: exercise exr:dsdt-finite-win {level=1}
Let $A \subseteq \mathcal{N}$ be finite. Give a winning strategy for II in $G(A)$. How many moves of II are important? Do the same for a countable set $A$ with a list of its elements.
:::

::: exercise exr:dsdt-singletons {level=1}
Let $a \in \mathcal{N}$. Show that $\{a\}$ is closed. Describe its tree, that is the set of all $x \restriction n$ with $x \in \{a\}$. For which trees $T$ on $\omega$ does $[T]$ have exactly one element, if each node of $T$ is an initial segment of a branch?
:::

::: exercise exr:dsdt-countable-operations {level=2}
Let $A_0, A_1, \dots$ be analytic sets of reals with closed sets $F_i$ as in @def:dsdt-projective. Give closed sets whose projections are $\bigcup_i A_i$ and $\bigcap_i A_i$. Do not use programs or codes. Where do you use countable choice?
:::

::: exercise exr:dsdt-no-universal-borel {level=2}
Show that there is no Borel set $U \subseteq \mathcal{N}^2$ such that each Borel set of reals is a section $U_a$. Why does this not contradict @prop:dsdt-borel-strict?
:::

::: exercise exr:dsdt-borel-continuum {level=2}
Let $B$ be an uncountable Borel set of reals. Show in ZF with countable choice that there is a bijection between $B$ and $\mathcal{N}$. Then show in ZFC that there are only $2^{\aleph_0}$ Borel sets and $2^{2^{\aleph_0}}$ sets of reals.
:::

::: exercise exr:dsdt-cantor-bendixson {level=2}
Let $F \subseteq \mathcal{N}$ be closed, and let $T$ be the set of all $x \restriction n$ with $x \in F$. For a tree $S$ let $S'$ be the set of the nodes $s \in S$ that have two extensions in $S$, neither of which extends the other one. Let $T_0 = T$, $T_{\alpha + 1} = (T_\alpha)'$, and $T_\lambda = \bigcap_{\alpha < \lambda} T_\alpha$ for limit $\lambda$.

1. Show that $T_\alpha = T_{\alpha + 1}$ for some $\alpha < \omega_1$. Call this tree $T_\infty$.
2. Show that $[T_\alpha] \setminus [T_{\alpha + 1}]$ is countable for each $\alpha$.
3. Show: if $T_\infty = \emptyset$, then $F$ is countable, and if $T_\infty \ne \emptyset$, then $[T_\infty]$ is a perfect subset of $F$. Find $T_1$ and $T_2$ for the set of the $x \in \mathcal{C}$ with at most one $1$.
:::

::: exercise exr:dsdt-codes-of-omega {level=2}
Let $W$ be the set of the $x \in \mathrm{WO}$ for which $(\omega, <_x)$ has the order type $\omega$. Write a definition of $W$ that uses only quantifiers over numbers, and find a level of the Borel hierarchy that contains $W$. Compare this with @prop:dsdt-wo.
:::

::: exercise exr:dsdt-other-first {level=2}
For $A \subseteq \mathcal{N}$ let $A^+ = \{x \in \mathcal{N} : (x_1, x_2, x_3, \dots) \notin A\}$. Show that $G(A)$ is determined if and only if $G(A^+)$ is determined, and say who wins which game. Then find a set $A$ such that I wins both $G(A)$ and $G(\mathcal{N} \setminus A)$.
:::

::: exercise exr:dsdt-ad-no-wellorder {level=2}
Work in ZF with $\mathsf{AD}$, and use only @thm:dsdt-perfect-set-game. Suppose that the reals have a well-order. Construct a set $A \subseteq \mathcal{C}$ such that neither $A$ nor $\mathcal{C} \setminus A$ has a perfect subset, and get a contradiction.
:::

::: exercise exr:dsdt-ad-choice {level=2 source=mycielski1964}
Work in ZF with $\mathsf{AD}$. Let $A_0, A_1, A_2, \dots$ be nonempty sets of reals. Find a game in which a winning strategy of II gives a function $f$ with $f(n) \in A_n$ for all $n$. Why does the proof not work for a family $(A_x)_{x \in \mathcal{N}}$ or for sets that do not consist of reals?
:::

::: exercise exr:dsdt-real-in-l {level=3}
Show that the sentence "each real is in $\mathbf{L}$" is $\Pi^1_3$. Then show in ZFC: if it were equivalent in ZFC to a $\Sigma^1_2$ or a $\Pi^1_2$ sentence, then ZFC would have no countable transitive model.
:::

::: exercise exr:dsdt-coanalytic-thin {level=3 source=moschovakis2009}
This exercise proves @prop:dsdt-l-thin-set. Assume $\mathbf{V} = \mathbf{L}$. Let $D$ be the set of the $\delta < \omega_1$ such that $\sigma^+$ is true in $L_\delta$ and each element of $L_\delta$ is definable in $(L_\delta, \in)$ by a formula without parameters. For $\delta \in D$ let $t_\delta \in \mathcal{C}$ be the characteristic function of the set of the numbers of the sentences that are true in $L_\delta$. Let $A = \{t_\delta : \delta \in D\}$.

1. Show that $\delta \mapsto t_\delta$ is injective.
2. Show that $D$ is uncountable. Suppose that all members of $D$ are smaller than some countable ordinal, let $\gamma$ be the least such ordinal, and look at the definable elements of $L_{\omega_2}$.
3. For $t \in \mathcal{C}$ build a structure $H_t$ on $\omega$ from the formulas that define an element according to $t$. Show that $A$ is $\Pi^1_1$.
4. Suppose that $P \subseteq A$ is perfect. Show that the ordinals $\delta$ with $t_\delta \in P$ are not bounded below $\omega_1$. Conclude that $\mathrm{WO}$ is analytic, a contradiction.
:::

::: exercise exr:dsdt-covering-game {level=3 source=mycielskiswierczkowski1964}
Work in ZF with $\mathsf{AD}$. For $A \subseteq \mathcal{C}$ let $\mu^*(A)$ be the infimum of $\mu(O)$ over the open sets $O \supseteq A$. Let $\varepsilon > 0$ be rational. In the *covering game* player I plays bits $x_0, x_1, \dots$. In his move number $n$ player II plays a set $O_n$ that is a finite union of basic sets $[s]$ with $\mu(O_n) \le \varepsilon / 4^{n + 1}$. Player I wins if $x = (x_0, x_1, \dots) \in A$ and $x \notin \bigcup_n O_n$.

1. Code this as a game on $\omega$.
2. Show: if II has a winning strategy, then $\mu^*(A) \le \varepsilon$.
3. Show: if I has a winning strategy, then $A$ contains an analytic set that is not a null set.
4. Let $A \subseteq \mathcal{C}$ be any set. Find a Borel set $B \supseteq A$ such that $B \setminus A$ contains no analytic set of positive measure, and show that $A$ is measurable.
:::

::: exercise exr:dsdt-delta-two {level=4 source=moschovakis2009}
This exercise proves in steps: if $A \subseteq \mathcal{N}$ is $\boldsymbol{\Delta}^0_2$, then $G(A)$ is determined. For a position $p$ let $G(A, p)$ be the game that starts at $p$. Suppose that $G(A)$ is not determined, and let $S$ be the set of the positions $p$ such that each game $G(A, p \restriction i)$ with $i \le \operatorname{len}(p)$ is not determined.

1. Show that $S$ is a tree in which each node has a longer extension. If I has the move in $p \in S$, what do you know about the moves $p^\frown m$ with $p^\frown m \notin S$?
2. Use the Baire category theorem in the space $[S]$ to find a $p \in S$ such that $[S] \cap [p] \subseteq A$ or $[S] \cap [p] \cap A = \emptyset$.
3. Let $[S] \cap [p] \subseteq A$. Show that I has a winning strategy in $G(A, p)$. She stays in $S$ as long as II does. What does she do when II leaves $S$?
4. Finish the proof. Where does it fail for a $\boldsymbol{\Sigma}^0_2$ set $A$?
:::

::: exercise exr:dsdt-ones-program {level=2 compute=true}
Player I wins if the number of ones among $n$ bits is divisible by $m$. Use the package `examples/F9/games`, or write your own program, and find the winner for all $m \le 8$ and $n \le 20$. State a rule and prove it. (For $m \ge 2$ look at even and odd $n$ separately.)
:::

::: exercise exr:dsdt-lean {level=2 lean=true}
A finite game tree is a leaf that names the winner, or a node with finitely many, but at least one, next trees. Define this type in Lean. Define what it means that player I, or player II, can force a win, where the players move in turn. Prove that exactly one of the two can. Why is this the theorem for open games on finite trees?
:::

## Talk about it

- *Explain to a friend.* Explain with @fig:dsdt-opening why II loses the game with five bits. Then change the game so that II wins, and let your friend find his plan.
- Someone says: "The axiom of choice is true and the axiom of determinacy is false, so determinacy is not interesting." What do you answer? Use the class $\mathbf{L}(\mathbb{R})$.
- *Teach it.* Play the Banach-Mazur game on a drawn line with intervals. Player II wants to avoid all rational numbers. Which sentence describes his plan?
- Forcing cannot decide the Riemann hypothesis, but it decides CH in both directions. Is CH then a question about something real? Collect one argument for "yes" and one for "no".
- Project: extend the package to games in which the winner depends on the *longest block* of ones. For which lengths does I win? Which of your findings can you prove?
