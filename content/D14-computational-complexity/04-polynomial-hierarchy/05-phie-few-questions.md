---
title: Few questions
---

The question "is $\alpha(G) = k$?" of @sec:phie-opening joins a statement in $\mathrm{NP}$ and a statement in $\mathrm{coNP}$. So a machine with an oracle in $\mathrm{NP}$ decides it with two questions.

## The class DP

::: definition def:phie-dp (The class DP) {lean="none: Mathlib has no classes defined by time"}
The class $\mathrm{DP}$ consists of the sets $L_1 \cap L_2$ with $L_1 \in \mathrm{NP}$ and $L_2 \in \mathrm{coNP}$.
:::

This is the [[complexity-class-dp|**class DP**]]. It contains $\mathrm{NP}$ and $\mathrm{coNP}$, since $L_2$ or $L_1$ may be the set of all words. A machine asks one question for $L_1$ and one for the complement of $L_2$, so $\mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}}$.

::: pitfall pit:phie-dp (DP is not NP intersected with coNP)
A set of $\mathrm{NP} \cap \mathrm{coNP}$ is in both classes. A set of $\mathrm{DP}$ is an intersection of two sets, one from each class. Since $\mathrm{DP}$ contains $\mathrm{NP}$, the two classes are equal exactly if $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proposition prop:phie-dp (A complete set for DP) {lean="none: Mathlib has no classes defined by time"}
Let $C$ be complete for $\mathrm{NP}$ under $\leq_p$. Then the set $C_{\mathrm{DP}} = \{ \langle u, v \rangle : u \in C, \ v \notin C \}$ is complete for $\mathrm{DP}$ under $\leq_p$.
:::

::: proof
The set of the pairs $\langle u, v \rangle$ with $u \in C$ is in $\mathrm{NP}$, and the set of the pairs with $v \notin C$ is in $\mathrm{coNP}$. The intersection is $C_{\mathrm{DP}}$, so $C_{\mathrm{DP}} \in \mathrm{DP}$.

Let $A = L_1 \cap L_2$ with $L_1 \in \mathrm{NP}$ and $L_2 \in \mathrm{coNP}$. Then $L_1 \leq_p C$ by a function $f$, and $\overline{L_2} \leq_p C$ by a function $g$. So $x \in A$ exactly if $\langle f(x), g(x) \rangle \in C_{\mathrm{DP}}$.
:::

With $C = \mathrm{SAT}$ the set $C_{\mathrm{DP}}$ is often called SAT-UNSAT. Problems with exact numbers led to the class $\mathrm{DP}$ (@papadimitriouyannakakis1984).

::: proposition prop:phie-exact-independence (Exact independence is complete for DP) {lean="none: Mathlib has no classes defined by time"}
The set EXACT-INDEPENDENT-SET of the pairs $\langle G, k \rangle$ with $\alpha(G) = k$ is complete for $\mathrm{DP}$ under $\leq_p$.
:::

A formula $\varphi$ with $m$ clauses will give a graph with independence number $m$ if $\varphi$ is satisfiable and $m - 1$ if not. Two such graphs, one counted twice, give a sum that reveals both answers.

::: proof
*Membership.* $\alpha(G) \geq k$ is in $\mathrm{NP}$ and $\alpha(G) \leq k$ is in $\mathrm{coNP}$ (@sec:phie-opening).

*The graph for one formula.* Let $\varphi$ be a formula of 3-SAT with $m \geq 1$ clauses (@def:ckl-three-sat), and let $G_\varphi$ be the graph of @prop:ckl-independent-set with $3m$ vertices. A triangle holds at most one vertex of an independent set, so $\alpha(G_\varphi) \leq m$, with equality exactly if $\varphi$ is satisfiable. Let $G'_\varphi$ be $G_\varphi$ with $m - 1$ new vertices, no edge between two new vertices, and an edge from each new vertex to each old vertex. An independent set lies in the old part or in the new part, so $\alpha(G'_\varphi) = \max(\alpha(G_\varphi), m - 1)$. This is $m$ if $\varphi$ is satisfiable, and $m - 1$ if not.

*The reduction.* By @thm:ckl-three-sat and @prop:phie-dp the set $C_{\mathrm{DP}}$ for $C$ = 3-SAT is complete for $\mathrm{DP}$. We reduce it to EXACT-INDEPENDENT-SET. If the input is not a pair $\langle \varphi, \psi \rangle$ or $\varphi$ is not a formula of 3-SAT, the output is a fixed pair not in the set. If $\psi$ is not such a formula, we replace it by the formula with all $8$ clauses on $x_1, x_2, x_3$, which is not satisfiable. A formula without clauses is replaced by $x_1 \vee x_2 \vee x_3$. Now let $\varphi$ and $\psi$ have $m_1 \geq 1$ and $m_2 \geq 1$ clauses. Let $H$ consist of two copies of $G'_\varphi$ and one copy of $G'_\psi$, with no edges between the copies, and let $k = 2 m_1 + m_2 - 1$.

The independence number of $H$ is the sum over its parts. So $\alpha(H) = 2a + b$ with $a \in \{m_1, m_1 - 1\}$ and $b \in \{m_2, m_2 - 1\}$. The four cases give the values $2m_1 + m_2 - d$ with $d = 0, 1, 2, 3$, one for each case, and $d = 1$ holds exactly for $a = m_1$ and $b = m_2 - 1$. So $\alpha(H) = k$ exactly if $\varphi$ is satisfiable and $\psi$ is not. The graph $H$ is built in polynomial time.
:::

## A logarithmic number of questions

::: definition def:phie-few (Few questions and questions in parallel) {lean="none: Mathlib has no classes defined by time"}
1. $\mathrm{P}^{\mathrm{NP}[\log]}$ is the class of the sets decided in polynomial time by a deterministic oracle machine with an oracle in $\mathrm{NP}$ and few questions. For a constant $c$, the machine asks at most $c \log (n + 2)$ questions on each input of length $n$.
2. $\mathrm{P}_{\parallel}^{\mathrm{NP}}$ is the class of the sets $A$ for which there are a set $B \in \mathrm{NP}$, a function $g$ computed in polynomial time, and a set $E \in \mathrm{P}$, as follows. For each $x$, $g(x)$ is a list of words $u_1, \dots, u_m$, and $x \in A$ exactly if $\langle x, a_1 \cdots a_m \rangle \in E$, where $a_j = 1$ if $u_j \in B$ and $a_j = 0$ if not.
:::

In the second class the machine asks polynomially many questions *in parallel*: it computes all of them before it sees any answer. In the first class each question may depend on the answers before.

::: proposition prop:phie-parallel (Few questions equal questions in parallel) {lean="none: Mathlib has no classes defined by time"}
$\mathrm{P}^{\mathrm{NP}[\log]} = \mathrm{P}_{\parallel}^{\mathrm{NP}}$.
:::

::: proof
*$\mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}_{\parallel}^{\mathrm{NP}}$.* Let $M$ decide $A$ with the oracle $B \in \mathrm{NP}$, with at most $L = \lfloor c \log (n + 2) \rfloor$ questions, in time $p(n)$. The function $g$ runs $M$ on $x$ once for each word $a \in \{0, 1\}^L$, with the answer $a_j$ to the question $j$ in place of the oracle, and lists all questions of these runs. There are $2^L \leq (n + 2)^c$ words $a$, so $g$ is computed in polynomial time. One of the words $a$ holds the right answers, so all questions of $M$ with the oracle $B$ are in the list. Given $x$ and the answers to the list, a machine runs $M$ and takes each answer from the list. So $E$, "this run accepts", is in $\mathrm{P}$.

*$\mathrm{P}_{\parallel}^{\mathrm{NP}} \subseteq \mathrm{P}^{\mathrm{NP}[\log]}$.* Let $A$ be given by $B$, $g$ and $E$, with $m \leq p(n)$ questions. Let $t$ be the number of the $j$ with $u_j \in B$, the *census* of yes answers. Let $B_1$ be the set of the pairs $\langle x, s \rangle$ such that at least $s$ of the words $u_j$ of $g(x)$ are in $B$. Let $B_2$ be the set of the pairs $\langle x, s \rangle$ with $s$ indices $j$ as follows: $u_j \in B$ for each of them, and $\langle x, a \rangle \in E$ for the word $a$ with $a_j = 1$ exactly at these indices.

Both are in $\mathrm{NP}$: a certificate lists $s$ different indices $j$ with a certificate for each $u_j \in B$. So $B' = \{0w : w \in B_1\} \cup \{1w : w \in B_2\}$ is in $\mathrm{NP}$. The machine computes $g(x)$ and finds $t$ by the binary search of @ex:phie-binary-search, with $\lceil \log (m + 1) \rceil$ questions $0 \langle x, s \rangle$ to $B'$. Then it asks $1 \langle x, t \rangle$ and gives this answer.

Since exactly $t$ of the words $u_j$ are in $B$, for $s = t$ the word $a$ in the definition of $B_2$ is the word of the right answers. So $\langle x, t \rangle \in B_2$ exactly if $x \in A$. The machine asks at most $\lceil \log (p(n) + 1) \rceil + 1 \leq c \log (n + 2)$ questions, for a constant $c$.
:::

Two questions decide a set of $\mathrm{DP}$, so $\mathrm{NP} \subseteq \mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$. On 25 December 2026 nobody knows whether any of these inclusions is proper.

::: check chk:phie-few-questions
1. Show that the set of the pairs $\langle G, k \rangle$ with $\alpha(G) \neq k$ is in $\mathrm{P}_{\parallel}^{\mathrm{NP}}$. Is it in $\mathrm{DP}$?
2. In the proof of @prop:phie-exact-independence let $m_1 = 3$ and $m_2 = 2$. Which values can $\alpha(H)$ take, and which one is $k$?
3. In the second part of the proof of @prop:phie-parallel, why must the machine know $t$ exactly before the last question?
:::
