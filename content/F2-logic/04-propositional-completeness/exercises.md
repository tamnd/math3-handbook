---
title: Exercises
---

::: exercise exr:psc-not-derivable {level=1}
Use soundness to show each claim. Give the countermodel.

1. $p \to q \nvdash \neg p \to \neg q$
2. $\nvdash (p \to q) \to (q \to p)$
3. $\neg (p \wedge q) \nvdash \neg p$
4. $p \vee q, \ p \to r \nvdash r$
:::

::: exercise exr:psc-consistent-sets {level=1}
Which of these sets are consistent? For a consistent set give a satisfying assignment, and for an inconsistent set give a derivation of $\bot$.

1. $\{p \vee q, \ \neg p, \ \neg q\}$
2. $\{p \to q, \ \neg q, \ p \vee q\}$
3. $\{p_n \vee p_{n + 1} : n \in \mathbb{N}\} \cup \{\neg p_n \vee \neg p_{n + 1} : n \in \mathbb{N}\}$
4. $\{p_0\} \cup \{p_n \to \neg p_{n + 1} : n \in \mathbb{N}\} \cup \{p_2 \to p_3\}$
:::

::: exercise exr:psc-maximal-basic {level=1}
Let $\Gamma$ be a maximal consistent set. Show:

1. $\Gamma$ contains each tautology;
2. if $\varphi \vee \psi \in \Gamma$ and $\neg \varphi \in \Gamma$, then $\psi \in \Gamma$;
3. $\neg (\varphi \wedge \psi) \in \Gamma$ if and only if $\neg \varphi \in \Gamma$ or $\neg \psi \in \Gamma$;
4. the set $\Gamma \setminus \{\varphi\}$ is not maximal consistent, for each $\varphi \in \Gamma$.
:::

::: exercise exr:psc-completeness-converse {level=2}
1. Prove the converse of @prop:psc-completeness-form: if $\Gamma \models \varphi$ implies $\Gamma \vdash \varphi$ for all $\Gamma$ and $\varphi$, then each consistent set is satisfiable.
2. Show that $\Gamma$ is inconsistent if and only if $\Gamma \vdash \varphi$ and $\Gamma \vdash \neg \varphi$ for some formula $\varphi$.
3. Show that $\Gamma$ is consistent if and only if $\Gamma \nvdash \varphi \wedge \neg \varphi$ for each $\varphi$.
:::

::: exercise exr:psc-iff-case {level=2}
Chapter 3 reads $\varphi \leftrightarrow \psi$ as $(\varphi \to \psi) \wedge (\psi \to \varphi)$. Let $\Gamma$ be maximal consistent.

1. Show that $\varphi \leftrightarrow \psi \in \Gamma$ if and only if both or neither of $\varphi$ and $\psi$ lie in $\Gamma$.
2. Deduce the case $\leftrightarrow$ of the truth lemma (@lem:psc-truth-lemma) with no reference to the case $\wedge$.
:::

::: exercise exr:psc-maximal-is-assignment {level=2}
For an assignment $v$, let $\Gamma_v$ be the set of the formulas $\varphi$ with $\overline{v}(\varphi) = 1$.

1. Let $\Gamma$ be maximal consistent and $v$ the assignment of @sec:psc-completeness. Show that $\Gamma = \Gamma_v$.
2. Show that $v \neq u$ implies $\Gamma_v \neq \Gamma_u$.
3. Conclude that $v \mapsto \Gamma_v$ is a bijection from the assignments to the maximal consistent sets.
:::

::: exercise exr:psc-infinite-path {level=2}
For each set, decide whether it is a tree of binary strings. For each infinite tree, find all its infinite paths.

1. The strings in which each symbol $1$ is followed at once by a $0$, or is the last symbol.
2. The strings $0^n 1^m$ with $m \leq n$, where $0^n$ is the string of $n$ symbols $0$.
3. The strings that have at least as many symbols $0$ as symbols $1$.
4. The strings $\sigma$ such that each initial segment of $\sigma$ has at most one more symbol $1$ than symbols $0$.
:::

::: exercise exr:psc-three-valued {level=2}
Use the three values of @prop:psc-peirce-not-intuitionistic.

1. Show $\nvdash_{\mathrm{i}} (\neg p \to \neg q) \to (q \to p)$.
2. Show that $(p \to q) \vee (q \to p)$ has the value $1$ under each three-valued assignment. Does it follow that $\vdash_{\mathrm{i}} (p \to q) \vee (q \to p)$?
3. Show that $\neg p \vee \neg \neg p$ has the value $1$ under each three-valued assignment. What do parts 2 and 3 say about the method?
:::

::: exercise exr:psc-finite-cover {level=2}
Let $\Gamma$ be a set of formulas such that each assignment satisfies at least one formula of $\Gamma$. Show that there are finitely many formulas $\varphi_1, \dots, \varphi_k \in \Gamma$ such that $\varphi_1 \vee \dots \vee \varphi_k$ is a tautology. Use @thm:psc-compactness for the set $\{\neg \varphi : \varphi \in \Gamma\}$.
:::

::: exercise exr:psc-konig-from-compactness {level=3}
Prove König's lemma (@thm:psc-konig) from the compactness theorem. Let $T$ be an infinite tree of binary strings, and take a variable $p_\sigma$ for each binary string $\sigma$, read "$\sigma$ is an initial segment of the path". Write a set $\Gamma$ of formulas that says three things. For each $n$, exactly one string of length $n$ in $T$ is on the path. No string outside $T$ is on the path. The initial segments of a string on the path are on the path. Show that $\Gamma$ is finitely satisfiable.
:::

::: exercise exr:psc-order-extension {level=3}
Complete @ex:psc-order.

1. Show that an assignment that satisfies $\Gamma$ defines a total order $\preceq$ on $X$, with $x \preceq y$ when $p_{x, y}$ is true, and that $x \leq y$ implies $x \preceq y$.
2. Show that a partial order on a finite set $Y$ is contained in a total order on $Y$. Use induction on the size of $Y$ and a minimal element.
3. Show that $\Gamma$ is finitely satisfiable, and conclude.
:::

::: exercise exr:psc-three-colors {level=3}
A graph here is a countable set $V$ of vertices with a set $E$ of edges, each edge a set of two vertices. A coloring with $k$ colors gives each vertex one of $k$ colors, with different colors at the two ends of each edge. Let $G$ be a graph such that each finite subset $W$ of $V$, with the edges of $E$ between vertices of $W$, has a coloring with $3$ colors. Show that $G$ has a coloring with $3$ colors. Write the set of formulas, and check that a finite subset of it is satisfiable.
:::

::: exercise exr:psc-interpolation {level=3}
Let $\models \varphi \to \psi$, and let $q_1, \dots, q_m$ be the variables that occur in both $\varphi$ and $\psi$. An interpolant is a formula $\chi$ whose variables are among $q_1, \dots, q_m$, with $\models \varphi \to \chi$ and $\models \chi \to \psi$. Write $\top$ for $\neg \bot$.

1. Suppose that the variable $p$ occurs in $\varphi$ and not in $\psi$. Let $\varphi' = \varphi[\top/p] \vee \varphi[\bot/p]$, with the substitution of @sec:plf-substitution. Show $\models \varphi \to \varphi'$ and $\models \varphi' \to \psi$.
2. Repeat the step of part 1 for each variable of $\varphi$ that does not occur in $\psi$, and conclude that an interpolant exists.
3. What is the interpolant when $\varphi$ and $\psi$ have no common variable?
:::

::: exercise exr:psc-rows {level=3}
This exercise builds a derivation of each tautology, and so it gives a second proof of weak completeness. For an assignment $v$ and a variable $p$, let $p^v = p$ if $v(p) = 1$ and $p^v = \neg p$ if $v(p) = 0$. For a formula $\varphi$ let $\varphi^v = \varphi$ if $\overline{v}(\varphi) = 1$ and $\varphi^v = \neg \varphi$ otherwise.

1. Let the variables of $\varphi$ be $p_1, \dots, p_n$. Show $p_1^v, \dots, p_n^v \vdash \varphi^v$ for each $v$, by induction on $\varphi$.
2. Let $\varphi$ be a tautology. Show $p_1^v, \dots, p_{n - 1}^v \vdash \varphi$ for each $v$, with ${\vee}\mathrm{E}$ on $p_n \vee \neg p_n$ (@prop:pnd-excluded-middle). Repeat, and conclude $\vdash \varphi$.
3. How many derivations of part 1 does part 2 use for $n$ variables?
:::

::: exercise exr:psc-craig {level=4 source=craig1957}
W. Craig proved an interpolation theorem for first-order logic, and he used it to give a new proof of a theorem of E. W. Beth on definitions. This exercise proves the propositional form of that use. Let $\Gamma(p, q_1, \dots, q_m)$ be a finite set of formulas in the variables shown. Let $\Gamma(p', q_1, \dots, q_m)$ be the same set with a new variable $p'$ in place of $p$. Suppose that
$$ \Gamma(p, q_1, \dots, q_m) \cup \Gamma(p', q_1, \dots, q_m) \models p \leftrightarrow p'. $$
This says that $\Gamma$ fixes the value of $p$ from the values of $q_1, \dots, q_m$.

1. Let $\gamma$ and $\gamma'$ be the conjunctions of the two sets. Show $\models (\gamma \wedge p) \to (\gamma' \to p')$.
2. Use @exr:psc-interpolation to find a formula $\chi$ with its variables among $q_1, \dots, q_m$ and with $\Gamma(p, q_1, \dots, q_m) \models p \leftrightarrow \chi$.
3. Find $\chi$ for $\Gamma = \{p \to (q_1 \wedge q_2), \ (q_1 \wedge q_2) \to p\}$, and for $\Gamma = \{p \vee q_1, \ \neg p \vee \neg q_1\}$.
:::

::: exercise exr:psc-de-bruijn-erdos {level=4 source=debruijn1951}
N. G. de Bruijn and P. Erdős proved that an infinite graph has a coloring with $k$ colors when each of its finite subgraphs has one. Use the definitions of @exr:psc-three-colors, but let $V$ be a set of any size.

1. Prove the theorem with @thm:psc-lindenbaum-zorn and the completeness theorem for any set of variables of @sec:psc-zorn.
2. Show that the condition on the finite subgraphs cannot be weakened to this: for each finite subgraph there is some $k$, depending on the subgraph, such that it has a coloring with $k$ colors.
3. Join two points of the plane by an edge when their distance is $1$. Show: if this graph has no coloring with $k$ colors, then some finite set of points, with the edges between them, has none. Give such a set for $k = 2$.
:::

::: exercise exr:psc-post {level=4 source=post1921}
E. Post gave a second sense in which propositional logic is complete [@post1921]: no formula can be added to it as a new law without collapse. Let $\varphi$ be a formula that is not a tautology. Add to the rules of natural deduction the axiom scheme that allows each instance $\varphi[\psi_1/p_1, \dots, \psi_n/p_n]$ as a leaf with no assumption. Show that the new system derives $\bot$.

1. Choose an assignment $v$ with $\overline{v}(\varphi) = 0$. Replace each variable $p_i$ by $\top = \neg \bot$ if $v(p_i) = 1$ and by $\bot$ if $v(p_i) = 0$. Show that the instance $\varphi^\circ$ has the value $0$ under each assignment.
2. Show $\vdash \neg \varphi^\circ$ in the old system, and conclude.
:::

::: exercise exr:psc-compute-branch {level=2 compute=true}
Use the function `Branch` of examples/F2/sat, or write your own search through the tree of partial assignments.

1. Run it on $\Gamma = \{p \vee q, \neg p, q \to r\}$ in the order $r$, $q$, $p$. Report the branch and the number of nodes. Compare with @fig:psc-partial-assignments.
2. Let $\Gamma_n = \{p_n\} \cup \{p_n \to p_i : 1 \leq i < n\}$. Run the search in the order $p_1, \dots, p_n$ and in the order $p_n, \dots, p_1$, for $n = 4, 8, 12, 16$. Report the numbers of nodes, and explain them.
:::
