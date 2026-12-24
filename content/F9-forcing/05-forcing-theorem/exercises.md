---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC, $\mathbb{P} \in M$ is a forcing poset, and $G$ is generic on $\mathbb{P}$ over $M$. The poset $\{\mathbb{1}, a, b\}$ has $a \perp b$, with the generic filters $G_a = \{\mathbb{1}, a\}$ and $G_b = \{\mathbb{1}, b\}$.

::: exercise exr:fnam-level-three {level=1}
Over $\{\mathbb{1}, a, b\}$ let $\sigma = \{(\emptyset, b)\}$, $\rho = \{(\sigma, \mathbb{1}), (\emptyset, a)\}$ and $\tau = \{(\rho, \mathbb{1}), (\sigma, a), (\check{1}, b)\}$. Find the levels of the three names and their values for $G_a$ and for $G_b$.
:::

::: exercise exr:fnam-check-two {level=1}
Write the canonical name $\check{2}$ as a set, with only $\emptyset$, $\mathbb{1}$, braces and pairs. How many times does $\mathbb{1}$ occur in it?
:::

::: exercise exr:fnam-other-name {level=1}
Let $\mathbb{P}$ have a condition $p \ne \mathbb{1}$. Give a name that is different from $\check{1}$ and has the value $\{0\}$ for each generic filter. Give a second one whose entries all have conditions different from $\mathbb{1}$, for the poset $\{\mathbb{1}, a, b\}$.
:::

::: exercise exr:fnam-old-membership {level=1}
Let $x, y \in M$. Show that $\mathbb{1} \Vdash \check{x} \in \check{y}$ if $x \in y$, and $\mathbb{1} \Vdash \check{x} \notin \check{y}$ if $x \notin y$. Use only values and not part 6 of @lem:fnam-forces-rules.
:::

::: exercise exr:fnam-dense-decision {level=2}
Let $\varphi$ be a statement of the forcing language. Show that $D = \{p \in \mathbb{P} : p \Vdash \varphi \text{ or } p \Vdash \neg \varphi\}$ is in $M$ and is open and dense. Which part of the proof needs @thm:fnam-definability?
:::

::: exercise exr:fnam-or {level=2}
1. Show that $p \Vdash \varphi$ or $p \Vdash \psi$ implies $p \Vdash \varphi \vee \psi$.
2. Give a poset, a condition and two statements for which the converse is false.
3. Suppose that $p$ has no two incompatible extensions. Show that $p$ forces $\varphi \vee \psi$ only if it forces one of the two.
:::

::: exercise exr:fnam-union {level=2}
Let $\tau \in M^{\mathbb{P}}$. The name for the union in the proof of @thm:fnam-zfc can have a value that is too large.

1. Give an example with $\{\mathbb{1}, a, b\}$ where this happens.
2. Show that the name
$$ \nu = \{(\rho, p) : \text{there are } (\sigma, r) \in \tau \text{ and } (\rho, s) \in \sigma \text{ with } p \le r \text{ and } p \le s\} $$
has the value $\nu_G = \bigcup \tau_G$ for each generic filter $G$. Why is it not enough to ask for $p = r = s$?
:::

::: exercise exr:fnam-ordinals {level=2}
1. Let $\tau$ be a name of level $\alpha$. Show that $\operatorname{rank}(\tau_G) \le \alpha$.
2. Show that there is a name of level $\alpha$ for each ordinal $\alpha \in M$. Conclude that the ordinals of $M[G]$ are the levels of the names in $M^{\mathbb{P}}$.
3. Show that $\bigl( V_\alpha \bigr)^M \subseteq \bigl( V_\alpha \bigr)^{M[G]}$ for each $\alpha \in M$. For which $\alpha$ is this an equality for every poset?
:::

::: exercise exr:fnam-old-filter {level=2}
1. Show that $M[G] = M$ if $G \in M$.
2. Show that $M[G] = M$ if and only if $G \in M$.
3. Conclude that $M[G] \ne M$ if each condition of $\mathbb{P}$ has two incompatible extensions.
:::

::: exercise exr:fnam-function {level=2}
Let $A, B \in M$, let $C$ be a maximal antichain with $C \in M$, and for each $q \in C$ let $f_q: A \to B$ be a function, with $(f_q)_{q \in C} \in M$. Write a name $\dot{f}$ with entries $(\operatorname{op}(\check{x}, \check{y}), q)$ whose value is $f_q$ for the only $q \in C \cap G$. Then write such a name when we have a maximal antichain $C_x$ and values $y_{x, q}$ with $q \in C_x$ for each $x \in A$ separately. Is the value in the second case always in $M$?
:::

::: exercise exr:fnam-count-nice {level=2}
We work in $M$. Let $\mathbb{P}$ be an infinite poset with $|\mathbb{P}| = \lambda$, and suppose that each antichain of $\mathbb{P}$ is countable.

1. Show that there are at most $\lambda^{\aleph_0}$ nice names for subsets of $\omega$.
2. Let $\kappa$ be an infinite cardinal of $M$. Show that there are at most $\lambda^\kappa$ nice names for subsets of $\kappa$.
3. What is the bound in part 1 if we know only $|\mathbb{P}| = \lambda$?
:::

::: exercise exr:fnam-trivial-poset {level=2}
Let $\mathbb{P} = \{\mathbb{1}\}$.

1. Find the generic filters and $M[G]$. What does $\mathbb{1} \Vdash \varphi(\tau)$ mean?
2. Show that each name $\tau$ has $\mathbb{1} \Vdash \tau = \check{x}$ for exactly one $x$.
3. Now let $\mathbb{P}$ be any poset in which every two conditions are compatible. Show that $M[G] = M$, and that each statement is decided by $\mathbb{1}$.
:::

::: exercise exr:fnam-minimal {level=3}
Let $N$ be a transitive model of ZF with $M \subseteq N \subseteq M[G]$ and $G \in N$.

1. Show that $N = M[G]$. Which axioms do you need in $N$?
2. Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, let $c$ be the new set of @ex:fnam-cohen-name, and let $N$ be a transitive model of ZF with $M \subseteq N$ and $c \in N$. Show that $M[G] \subseteq N$. So it is meaningful to write $M[c]$ for $M[G]$.
3. Let $g = \bigcup G$, and let $c_0 = \{n \in \omega : g(2n) = 1\}$. Show that $c_0 \notin M$.
:::

::: exercise exr:fnam-well-order {level=3}
Let $\tau \in M^{\mathbb{P}}$ and let $\operatorname{dom}(\tau) = \{\sigma_\xi : \xi < \alpha\}$ be a list in $M$, with $\alpha$ an ordinal.

1. For $x \in \tau_G$ let $\xi(x)$ be the least $\xi < \alpha$ with $(\sigma_\xi)_G = x$. Show that $x \prec y \iff \xi(x) < \xi(y)$ defines a well-order on $\tau_G$.
2. Write a name $\dot{R} \in M^{\mathbb{P}}$ whose value is this well-order as a set of ordered pairs. The conditions in its entries may be defined with the forcing relation.
3. Suppose that $M$ satisfies only ZF, and that $\operatorname{dom}(\tau)$ has a well-order in $M$. What do parts 1 and 2 show about $M[G]$?
:::

::: exercise exr:fnam-maximum-choice {level=3}
We work in ZF. Let $(X_i)_{i \in I}$ be a family of nonempty sets that are pairwise disjoint, with $I \ne \emptyset$. Let $\mathbb{P}$ be the poset with the elements of $I$ and one more element $\mathbb{1}$, where $i \le \mathbb{1}$ for all $i \in I$ and there are no other relations except $p \le p$. The relation $\Vdash^*$ is that of @def:fnam-star, for the class of all sets.

1. Let $\tau = \{(\check{x}, i) : i \in I, x \in X_i\}$. Show that $\mathbb{1} \Vdash^* \exists x\, (x \in \tau)$.
2. Suppose that there is a name $\pi$ with $\mathbb{1} \Vdash^* \pi \in \tau$. Show that for each $i \in I$ there is exactly one $x \in X_i$ with $i \Vdash^* \pi = \check{x}$.
3. Conclude: if the maximum principle is true for all posets, then the axiom of choice is true.
:::

::: exercise exr:fnam-delta-zero {level=4 source=kunen2011}
Here is one definition of forcing for all $\Delta_0$ formulas together. Let $\ulcorner \varphi \urcorner$ be the code of a $\Delta_0$ formula, built from $=$, $\in$, $\neg$, $\wedge$ and $\forall x \in y$, and let $s$ be a finite function from variables to $\mathbb{P}$-names. We look for a formula $F(\mathbb{P}, p, \ulcorner \varphi \urcorner, s)$ that says $p \Vdash^* \varphi(s)$, where the bounded quantifier has the clause of @prop:fnam-bounded.

1. For a transitive set $T$ of names, call a function $h$ a *forcing table* for $T$ if its domain is $T \times T$ and
$$ h(\sigma, \tau) = \{p \in \mathbb{P} : p \Vdash^* \sigma = \tau\} . $$
Here "transitive" means that $\sigma \in \operatorname{dom}(\tau)$ and $\tau \in T$ imply $\sigma \in T$. Write a condition for "$h$ is a forcing table for $T$" that speaks only about elements of $h$, $T$ and $\mathbb{P}$. Show that it is a $\Delta_0$ formula in $h$, $T$, $\mathbb{P}$, and that exactly one $h$ satisfies it.
2. Do the same for the formulas. For a set $C$ of codes that is closed under subformulas, define a table for all $\ulcorner \varphi \urcorner \in C$ and all assignments $s$ with values in $T$.
3. Conclude that $F$ can be written as a $\Sigma_1$ formula and as a $\Pi_1$ formula, and that ZFC proves that the two are equivalent. So $F$ is $\Delta_1$ in ZFC, and it is absolute for transitive models of ZFC.
4. Show: for a $\Delta_0$ formula $\varphi$ the relation "$p \Vdash \varphi(\bar{\tau})$" is the same for all countable transitive models $M$ of ZFC with $\mathbb{P}, \bar{\tau} \in M$.
5. Why does the argument not give one formula for all formulas $\varphi$?
:::

::: exercise exr:fnam-behaviours {level=2 compute=true}
Two names over $\{\mathbb{1}, a, b\}$ behave in the same way if they have the same value for $G_a$ and the same value for $G_b$.

1. How many names of level at most $2$ are there?
2. Write a program that finds how many pairs of values $(\tau_{G_a}, \tau_{G_b})$ occur for these names. Do not go through all names one by one.
3. How many names have the values $(\emptyset, \emptyset)$, and how many have the values $(2, 2)$? Explain the first number.
:::

::: exercise exr:fnam-lean {level=2 lean=true}
Define in Lean an inductive type `Name P` of the names over a type `P` of conditions. Define also the value of a name for a set `G` of conditions as an element of `ZFSet`. Prove that a name with entries $(\emptyset, p)$ for $p \in s$ has the value $\{\emptyset\}$ if $s$ meets $G$, and the value $\emptyset$ if it does not. Then check three rows of the table in Section 5.1.
:::

## Talk about it

- Explain to a friend how somebody can write down a list for a set without knowing which set it is. Use a game with one coin in place of a filter.
- "A person in $M$ can say what is true in $M[G]$." In which sense is this right, and in which sense is it wrong?
- *Teach it.* Show with the poset $\{\mathbb{1}, a, b\}$ why "$p$ does not force $\varphi$" and "$p$ forces $\neg \varphi$" are different.
- Project: Extend the program of Section 5.9 by the statement "$x$ is a function". Choose a poset with six conditions and find two names for functions on the set $2$ that have the same value for some generic filters and not for others.
