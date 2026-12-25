---
title: Few questions
---

The question "is $\alpha(G) = k$?" of @sec:phie-opening is the conjunction of a statement in $\mathrm{NP}$ and a statement in $\mathrm{coNP}$. A machine with an oracle in $\mathrm{NP}$ decides it with two questions, and the binary search of @ex:phie-binary-search finds $\alpha(G)$ with about $\log n$ questions. This section sorts the problems by the number of such questions.

## The class DP

A set in $\mathrm{DP}$ has two certificates: one that the input has a property in $\mathrm{NP}$, and one, in the form of a check of all candidates, that it has a property in $\mathrm{coNP}$.

::: definition def:phie-dp (The class DP) {lean="none: Mathlib has no classes defined by time"}
The class $\mathrm{DP}$ consists of the sets $L_1 \cap L_2$ with $L_1 \in \mathrm{NP}$ and $L_2 \in \mathrm{coNP}$.
:::

This is the [[complexity-class-dp|**class DP**]]. With $L_2 = \{0, 1\}^*$ or $L_1 = \{0, 1\}^*$ we see $\mathrm{NP} \cup \mathrm{coNP} \subseteq \mathrm{DP}$. A machine asks one question for $L_1$ and one for the complement of $L_2$, so $\mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}}$.

::: pitfall pit:phie-dp (DP is not NP intersected with coNP)
The class $\mathrm{NP} \cap \mathrm{coNP}$ consists of the sets that are in both classes. A set of $\mathrm{DP}$ is an intersection of two sets, one from each class. These are different things: $\mathrm{DP}$ contains $\mathrm{NP}$, and if $\mathrm{DP} = \mathrm{NP} \cap \mathrm{coNP}$, then $\mathrm{NP} \subseteq \mathrm{coNP}$, which gives $\mathrm{NP} = \mathrm{coNP}$ by complements. The converse also holds, so the two classes are equal exactly if $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proposition prop:phie-dp (A complete set for DP) {lean="none: Mathlib has no classes defined by time"}
Let $C$ be complete for $\mathrm{NP}$ under $\leq_p$. Then the set
$$ C_{\mathrm{DP}} = \{ \langle u, v \rangle : u \in C, \ v \notin C \} $$
is complete for $\mathrm{DP}$ under $\leq_p$.
:::

::: proof
The set of the pairs $\langle u, v \rangle$ with $u \in C$ is in $\mathrm{NP}$. The set of the words that are not pairs or are pairs $\langle u, v \rangle$ with $v \notin C$ is in $\mathrm{coNP}$. The intersection is $C_{\mathrm{DP}}$, so $C_{\mathrm{DP}} \in \mathrm{DP}$.

Let $A = L_1 \cap L_2$ with $L_1 \in \mathrm{NP}$ and $L_2 \in \mathrm{coNP}$. Then $L_1 \leq_p C$ by a function $f$, and $\overline{L_2} \leq_p C$ by a function $g$, since $\overline{L_2} \in \mathrm{NP}$. Now $x \in A$ exactly if $f(x) \in C$ and $g(x) \notin C$, that is, if $\langle f(x), g(x) \rangle \in C_{\mathrm{DP}}$.
:::

With $C = \mathrm{SAT}$ the set $C_{\mathrm{DP}}$ is often called SAT-UNSAT. Papadimitriou and Yannakakis defined $\mathrm{DP}$ for problems with exact numbers such as the next one (@papadimitriouyannakakis1984).

::: proposition prop:phie-exact-independence (Exact independence is complete for DP) {lean="none: Mathlib has no classes defined by time"}
The set EXACT-INDEPENDENT-SET of the pairs $\langle G, k \rangle$ with $\alpha(G) = k$ is complete for $\mathrm{DP}$ under $\leq_p$.
:::

The idea is to shift the independence number into a range with two values. A formula $\varphi$ with $m$ clauses gives a graph with independence number $m$ if $\varphi$ is satisfiable and $m - 1$ if not. Two such graphs, one counted twice, give a sum that reveals both answers.

::: proof
*Membership.* $\alpha(G) \geq k$ is in $\mathrm{NP}$ and $\alpha(G) \leq k$ is in $\mathrm{coNP}$ (@sec:phie-opening).

*The graph for one formula.* Let $\varphi$ be a formula of 3-SAT with $m \geq 1$ clauses (@def:ckl-three-sat), and let $G_\varphi$ be the graph of @prop:ckl-independent-set with $3m$ vertices. A triangle holds at most one vertex of an independent set, so $\alpha(G_\varphi) \leq m$, with equality exactly if $\varphi$ is satisfiable. Let $G'_\varphi$ be $G_\varphi$ with $m - 1$ new vertices, no edge between two new vertices, and an edge from each new vertex to each old vertex. An independent set lies in the old part or in the new part, so
$$ \alpha(G'_\varphi) = \max(\alpha(G_\varphi), m - 1) = \begin{cases} m & \text{if } \varphi \text{ is satisfiable}, \\ m - 1 & \text{if not}. \end{cases} $$

*The reduction.* By @thm:ckl-three-sat and @prop:phie-dp the set $C_{\mathrm{DP}}$ for $C$ = 3-SAT is complete for $\mathrm{DP}$. We reduce it to EXACT-INDEPENDENT-SET. Let the input be $\langle \varphi, \psi \rangle$. If it is not a pair or $\varphi$ is not the code of a formula of 3-SAT, the output is a fixed pair not in the set, for example a graph with one vertex and $k = 0$. If $\psi$ is not such a code, then $\psi \notin C$, and we replace $\psi$ by the formula $\chi$ with all $8$ clauses on the variables $x_1, x_2, x_3$, which no assignment satisfies. A formula without clauses is satisfiable, and we replace it by the satisfiable formula $x_1 \vee x_2 \vee x_3$. Now let $\varphi$ and $\psi$ have $m_1 \geq 1$ and $m_2 \geq 1$ clauses. Let $H$ consist of two copies of $G'_\varphi$ and one copy of $G'_\psi$, with no edges between the copies, and let $k = 2 m_1 + m_2 - 1$.

The independence number of a graph without edges between its parts is the sum over the parts. So $\alpha(H) = 2a + b$ with $a \in \{m_1, m_1 - 1\}$ and $b \in \{m_2, m_2 - 1\}$. The four cases give the values $2m_1 + m_2 - d$ with $d = 0, 1, 2, 3$, one for each case, and $d = 1$ holds exactly for $a = m_1$ and $b = m_2 - 1$. So $\alpha(H) = k$ exactly if $\varphi$ is satisfiable and $\psi$ is not. The graph $H$ is built in polynomial time.
:::

The factor $2$ separates the cases: with one copy of each graph the values for "both satisfiable" and "neither satisfiable" would differ, but "only $\varphi$" and "only $\psi$" would both give $m_1 + m_2 - 1$.

## A logarithmic number of questions

How much can a machine do with an oracle in $\mathrm{NP}$, if it may ask only a few questions? Two ways to limit the questions turn out to give the same class.

::: definition def:phie-few (Few questions and questions in parallel) {lean="none: Mathlib has no classes defined by time"}
1. $\mathrm{P}^{\mathrm{NP}[\log]}$ is the class of the sets decided in polynomial time by a deterministic oracle machine with an oracle in $\mathrm{NP}$ that asks at most $c \log (n + 2)$ questions on each input of length $n$, for a constant $c$.
2. $\mathrm{P}_{\parallel}^{\mathrm{NP}}$ is the class of the sets $A$ for which there are a set $B \in \mathrm{NP}$, a function $g$ computed in polynomial time, and a set $E \in \mathrm{P}$, as follows. For each $x$, $g(x)$ is a list of words $u_1, \dots, u_m$, and $x \in A$ exactly if $\langle x, a_1 \cdots a_m \rangle \in E$, where $a_j = 1$ if $u_j \in B$ and $a_j = 0$ if not.
:::

In the second class the machine computes all questions before it sees any answer: it asks *in parallel*. It may ask polynomially many questions. A machine in the first class asks few questions, but each question may depend on the answers before.

::: proposition prop:phie-parallel (Few questions equal questions in parallel) {lean="none: Mathlib has no classes defined by time"}
$\mathrm{P}^{\mathrm{NP}[\log]} = \mathrm{P}_{\parallel}^{\mathrm{NP}}$.
:::

One direction tries all answers: with $c \log(n + 2)$ questions there are only polynomially many words of answers, and each gives its own questions. The other direction asks how many of the parallel questions have the answer yes. This count has a logarithmic number of bits, and one more question checks the rest.

::: proof
*$\mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}_{\parallel}^{\mathrm{NP}}$.* Let $M$ decide $A$ with the oracle $B \in \mathrm{NP}$, with at most $L = \lfloor c \log (n + 2) \rfloor$ questions, in time $p(n)$. For a word $a \in \{0, 1\}^L$ let $M_a$ be $M$ with the answer $a_j$ to its question $j$, in place of the oracle. The function $g$ runs $M_a$ on $x$ for each of the $2^L \leq (n + 2)^c$ words $a$ and lists all questions of these runs. This is at most $L \, (n + 2)^c$ questions, each of length at most $p(n)$, computed in polynomial time. Let $a^*$ be the word of the right answers to the questions of $M$, filled up with zeros. Then $M_{a^*}$ runs as $M$, and its questions are in the list. Given $x$ and the answers to the list, a machine finds $a^*$: it runs $M$ and takes each answer from the list. So $E$, "this run accepts", is in $\mathrm{P}$.

*$\mathrm{P}_{\parallel}^{\mathrm{NP}} \subseteq \mathrm{P}^{\mathrm{NP}[\log]}$.* Let $A$ be given by $B$, $g$ and $E$, with $m \leq p(n)$ questions. Let $t$ be the number of the $j$ with $u_j \in B$, the *census* of yes answers. Consider two sets:
$$ \begin{aligned} B_1 &= \{ \langle x, s \rangle : \text{at least } s \text{ of the words } u_j \text{ of } g(x) \text{ are in } B \} , \\ B_2 &= \{ \langle x, s \rangle : \text{there are } s \text{ indices } j \text{ with } u_j \in B \text{ such that } \langle x, a \rangle \in E \text{ for the word } a \\ &\qquad \text{with } a_j = 1 \text{ exactly at these indices} \} . \end{aligned} $$
Both are in $\mathrm{NP}$: a certificate lists $s$ different indices $j$ with a certificate for each $u_j \in B$. Let $B' = \{0w : w \in B_1\} \cup \{1w : w \in B_2\}$, which is in $\mathrm{NP}$. The machine computes $g(x)$ and finds $t$ by the binary search of @ex:phie-binary-search, with the questions $0 \langle x, s \rangle$ to $B'$. This takes $\lceil \log (m + 1) \rceil$ questions. Then it asks $1 \langle x, t \rangle$ and gives this answer.

The answer is right. Exactly $t$ of the words $u_j$ are in $B$. So $t$ indices $j$ with $u_j \in B$ are exactly these indices, and the word $a$ in the definition of $B_2$ is the word of the right answers. Thus $\langle x, t \rangle \in B_2$ exactly if $x \in A$. The machine asks $\lceil \log (p(n) + 1) \rceil + 1 \leq c \log (n + 2)$ questions for a constant $c$, and it runs in polynomial time.
:::

So $\mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$, since a set of $\mathrm{DP}$ needs two questions. The proofs of @prop:phie-dp and @prop:phie-parallel relativize. The proof of @prop:phie-exact-independence does not in this form, since it uses @thm:ckl-three-sat, whose formulas describe machines without an oracle.

On 25 December 2026 nobody knows whether any of the inclusions $\mathrm{NP} \subseteq \mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}^{\mathrm{NP}}$ is proper. Wagner studied the classes with few questions to $\mathrm{NP}$ and found complete problems for them among questions about maxima and minima (@wagner1987).

::: check chk:phie-few-questions
1. Show that the set of the pairs $\langle G, k \rangle$ with $\alpha(G) \neq k$ is in $\mathrm{P}_{\parallel}^{\mathrm{NP}}$. Is it in $\mathrm{DP}$?
2. In the proof of @prop:phie-exact-independence let $m_1 = 3$ and $m_2 = 2$. Which values can $\alpha(H)$ take, and which one is $k$?
3. In the second part of the proof of @prop:phie-parallel, why must the machine know $t$ exactly before the last question?
:::
