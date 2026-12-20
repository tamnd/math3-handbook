---
title: Maximal consistent sets
---

An assignment decides each formula. In this section we find sets of formulas that do the same: they are consistent, and they contain $\varphi$ or $\neg \varphi$ for each $\varphi$. Such a set behaves like the set of formulas that are true under one assignment, and Lindenbaum's lemma says that each consistent set is part of one.

## Maximal consistent sets

::: definition def:psc-maximal-consistent (Maximal consistent set)
A set $\Gamma$ of formulas is a **maximal consistent set** if $\Gamma$ is consistent and, for each formula $\varphi \notin \Gamma$, the set $\Gamma \cup \{\varphi\}$ is inconsistent.
:::

::: lean def:psc-maximal-consistent
:::

So no formula can be added to $\Gamma$ without loss of consistency. One example comes from an assignment. Let $v$ be an assignment, and let $\Gamma_v$ be the set of formulas $\varphi$ with $\overline{v}(\varphi) = 1$. Then $\Gamma_v$ is consistent by @cor:psc-satisfiable-consistent, since $v$ satisfies it. If $\varphi \notin \Gamma_v$, then $\overline{v}(\neg \varphi) = 1$, so $\neg \varphi \in \Gamma_v$, and $\Gamma_v \cup \{\varphi\}$ contains $\varphi$ and $\neg \varphi$, which derive $\bot$. So $\Gamma_v$ is maximal consistent. The truth lemma of @sec:psc-completeness shows that each maximal consistent set is of this form (@exr:psc-maximal-is-assignment).

::: proposition prop:psc-maximal-properties (Properties of maximal consistent sets)
Let $\Gamma$ be a maximal consistent set. For all formulas $\varphi$ and $\psi$:

1. if $\Gamma \vdash \varphi$, then $\varphi \in \Gamma$;
2. $\bot \notin \Gamma$;
3. exactly one of $\varphi$ and $\neg \varphi$ lies in $\Gamma$;
4. $\varphi \wedge \psi \in \Gamma$ if and only if $\varphi \in \Gamma$ and $\psi \in \Gamma$;
5. $\varphi \vee \psi \in \Gamma$ if and only if $\varphi \in \Gamma$ or $\psi \in \Gamma$;
6. $\varphi \to \psi \in \Gamma$ if and only if $\varphi \notin \Gamma$ or $\psi \in \Gamma$.
:::

::: proof
1. Suppose that $\Gamma \vdash \varphi$ and $\varphi \notin \Gamma$. Then $\Gamma \cup \{\varphi\} \vdash \bot$ by maximality, and cut (@prop:pnd-cut) gives $\Gamma \vdash \bot$, against consistency.
2. If $\bot \in \Gamma$, then $\Gamma \vdash \bot$.
3. Not both: $\varphi$ and $\neg \varphi$ derive $\bot$ by ${\to}\mathrm{E}$. At least one: if $\varphi \notin \Gamma$, then $\Gamma \cup \{\varphi\}$ is inconsistent, so $\Gamma \vdash \neg \varphi$ by part 3 of @prop:psc-consistent-iff, and $\neg \varphi \in \Gamma$ by part 1.
4. If $\varphi \wedge \psi \in \Gamma$, then ${\wedge}\mathrm{E}$ gives $\Gamma \vdash \varphi$ and $\Gamma \vdash \psi$, and part 1 puts both in $\Gamma$. Conversely, ${\wedge}\mathrm{I}$ gives $\Gamma \vdash \varphi \wedge \psi$.
5. If $\varphi \in \Gamma$ or $\psi \in \Gamma$, then ${\vee}\mathrm{I}$ gives $\Gamma \vdash \varphi \vee \psi$. Conversely, let $\varphi \vee \psi \in \Gamma$, and suppose that $\varphi \notin \Gamma$ and $\psi \notin \Gamma$. By part 3, $\neg \varphi \in \Gamma$ and $\neg \psi \in \Gamma$. Apply ${\vee}\mathrm{E}$ to $\varphi \vee \psi$: in the case $[\varphi]^1$, ${\to}\mathrm{E}$ with $\neg \varphi$ gives $\bot$, and in the case $[\psi]^2$, ${\to}\mathrm{E}$ with $\neg \psi$ gives $\bot$. So $\Gamma \vdash \bot$, which is false.
6. If $\psi \in \Gamma$, then ${\to}\mathrm{I}$ with no discharged leaf gives $\Gamma \vdash \varphi \to \psi$. If $\varphi \notin \Gamma$, then $\neg \varphi \in \Gamma$ by part 3. From $[\varphi]^1$ and $\neg \varphi$, ${\to}\mathrm{E}$ gives $\bot$, ${\bot}\mathrm{E}$ gives $\psi$, and ${\to}\mathrm{I}^1$ gives $\varphi \to \psi$. Conversely, if $\varphi \to \psi \in \Gamma$ and $\varphi \in \Gamma$, then ${\to}\mathrm{E}$ gives $\Gamma \vdash \psi$, so $\psi \in \Gamma$.
:::

::: lean prop:psc-maximal-properties
:::

Compare parts 3 to 6 with the truth tables. Read "$\varphi \in \Gamma$" as "$\varphi$ is true". Then part 3 is the table of $\neg$, part 4 the table of $\wedge$, part 5 the table of $\vee$ and part 6 the table of $\to$. Part 5 is the one that fails for consistent sets in general: $\{p \vee q\}$ contains a disjunction and neither of its parts.

## Lindenbaum's lemma

We now enlarge a consistent set to a maximal consistent one. The idea is to go through all formulas one by one, and to add each formula when it keeps the set consistent. For this we need the formulas in a list.

::: lemma lem:psc-formulas-countable (The formulas are countable)
The set of all formulas is countably infinite. So there is a list $\varphi_0, \varphi_1, \varphi_2, \dots$ in which each formula occurs.
:::

::: proof
Give each symbol a natural number: $\bot$, $\neg$, $\wedge$, $\vee$, $\to$, $\leftrightarrow$, $($ and $)$ get $0$ to $7$, and the variable $p_i$ gets $8 + i$. This map from symbols to $\mathbb{N}$ is injective. Then each formula, a string of symbols, becomes a finite list of natural numbers, and different formulas give different lists. By @prop:card-finite-sequences the set of these lists is countable, so the set of formulas is countable. It is infinite, since it contains each $p_i$.
:::

::: lean lem:psc-formulas-countable
:::

::: theorem thm:psc-lindenbaum (Lindenbaum's lemma)
Each consistent set of formulas is contained in a maximal consistent set.
:::

::: proof
Let $\Gamma$ be consistent, and let $\varphi_0, \varphi_1, \dots$ be the list of @lem:psc-formulas-countable. Define sets $\Gamma_n$ by recursion:
$$ \Gamma_0 = \Gamma, \qquad \Gamma_{n + 1} = \begin{cases} \Gamma_n \cup \{\varphi_n\} & \text{if } \Gamma_n \cup \{\varphi_n\} \text{ is consistent}, \\ \Gamma_n & \text{otherwise}. \end{cases} $$
Let $\Gamma^*$ be the union of all $\Gamma_n$. Each $\Gamma_n$ is consistent, by induction on $n$: $\Gamma_0$ is consistent, and $\Gamma_{n + 1}$ is $\Gamma_n$ or a consistent set by the definition.

$\Gamma^*$ is consistent. If not, a finite subset $\Delta$ of $\Gamma^*$ derives $\bot$, by part 4 of @prop:psc-consistent-iff. Each formula of $\Delta$ lies in some $\Gamma_n$, and the sets $\Gamma_n$ grow with $n$. So $\Delta \subseteq \Gamma_N$ for the largest such $n$, call it $N$. Then $\Gamma_N \vdash \bot$ by weakening, which is false.

$\Gamma^*$ is maximal. Let $\varphi \notin \Gamma^*$. Then $\varphi = \varphi_n$ for some $n$, and $\varphi_n \notin \Gamma_{n + 1}$. So $\Gamma_n \cup \{\varphi_n\}$ is inconsistent, and so is the larger set $\Gamma^* \cup \{\varphi\}$, by weakening.
:::

::: lean thm:psc-lindenbaum
:::

**Lindenbaum's lemma** is the step from "consistent" to "decides each formula". @fig:psc-lindenbaum follows its first steps on an example.

::: example ex:psc-lindenbaum-steps (The first steps)
Let $\Gamma = \{p \vee q, \neg p\}$, and let the list begin with $p$, $\neg p$, $q$, $\neg q$, $q \to p$, $r$. To decide whether $\Gamma_n \cup \{\varphi_n\}$ is consistent, we use @cor:psc-satisfiable-consistent for "consistent" and a derivation of $\bot$ for "inconsistent".

1. $\Gamma \cup \{p\}$ contains $p$ and $\neg p$, so it is inconsistent; $p$ is skipped.
2. $\neg p$ is already in the set, which stays consistent.
3. $\Gamma \cup \{q\}$ is satisfied by $p = 0$, $q = 1$; $q$ is added.
4. $\neg q$ is skipped, since the set contains $q$.
5. $q \to p$ is skipped: with $q$ it gives $p$, and with $\neg p$ it gives $\bot$.
6. $r$ is added, since $p = 0$, $q = 1$, $r = 1$ satisfies the set.

After these steps the set contains $q$ and $r$, and it excludes $p$. The values of the assignment of @sec:psc-completeness are fixed for these three variables: $v(p) = 0$, $v(q) = 1$, $v(r) = 1$.
:::

::: figure fig:psc-lindenbaum {fig=f2-psc-lindenbaum width=0.95}
The first six steps of the proof of Lindenbaum's lemma for $\Gamma = \{p \vee q, \neg p\}$. Each column is one formula of the list. An added formula is marked and joins the growing set below it. A skipped formula is crossed out, with the reason under it. The sets $\Gamma_0 \subseteq \Gamma_1 \subseteq \dots$ form the bar at the bottom.
:::

The proof defines $\Gamma^*$, and it gives no method to compute it. To decide whether $\Gamma_n \cup \{\varphi_n\}$ is consistent, we would need to know whether some derivation of $\bot$ exists. For finite $\Gamma$, @cor:psc-decidable of the next section shows that a truth table decides this, and then each step can be computed. For an infinite $\Gamma$, no single computation can look at all of $\Gamma$. This does not matter for completeness: the proof needs only that $\Gamma^*$ exists.

The proof used the list of all formulas, and so it used that there are countably many variables. @sec:psc-zorn proves the lemma for any set of variables with Zorn's lemma of A2. Chapter 2 built an ultrafilter of a countable Boolean algebra with a list of decisions in the same way (@lem:bool-ultrafilter-exists).

::: check chk:psc-maximal
1. Let $\Gamma$ be maximal consistent with $p \in \Gamma$ and $q \notin \Gamma$. Which of $p \to q$, $q \to p$, $\neg q$, $p \wedge \neg q$ lie in $\Gamma$?
2. Can a maximal consistent set be finite?
3. In @ex:psc-lindenbaum-steps, what does step 7 do with the formula $q \wedge r$?
:::
