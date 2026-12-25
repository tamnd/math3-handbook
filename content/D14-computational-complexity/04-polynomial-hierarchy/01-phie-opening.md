---
title: Exactly k
---

A graph $G$ and a number $k$ give three questions, and each needs a different kind of proof. An *independent set* of $G$ is a set of vertices with no edge between any two of them, and the *independence number* $\alpha(G)$ is the largest size of an independent set.

1. *Is $\alpha(G) \geq k$?* A proof is a set of $k$ vertices. A machine checks in polynomial time that no two of them are joined. This is the problem INDEPENDENT-SET of D12, which is NP-complete (@prop:ckl-independent-set).
2. *Is $\alpha(G) \leq k$?* Now the statement is about all sets of $k + 1$ vertices: none of them is independent. This is the complement of a problem in $\mathrm{NP}$, so it is in $\mathrm{coNP}$ (@def:npc-class-conp).
3. *Is $\alpha(G) = k$?* This is the conjunction of the first two statements. It asks for a set of $k$ vertices, and for a proof that no larger set exists.

::: example ex:phie-five-cycle (The 5-cycle)
Let $C_5$ have the vertices $0, 1, 2, 3, 4$ and the edges $\{i, i + 1\}$, with $i + 1$ taken modulo $5$. The set $\{1, 3\}$ is independent, so $\alpha(C_5) \geq 2$. Take any $3$ of the $5$ vertices. The other $2$ vertices cut the cycle into at most $2$ runs of consecutive vertices, and the $3$ chosen vertices lie in these runs. So one run holds at least $2$ of them, and two of these are neighbors. Thus each of the $\binom{5}{3} = 10$ sets of $3$ vertices contains an edge, and $\alpha(C_5) = 2$ (@fig:phie-exact).

The first proof has $2$ vertices. The second proof looks at $10$ sets. For a graph with $n$ vertices, a proof of the second kind that checks all sets of $k + 1$ vertices has $\binom{n}{k + 1}$ cases, which is not polynomial in $n$ when $k$ grows with $n$.
:::

Each question uses a quantifier over words of polynomial length, followed by a check in polynomial time. The first uses "there is", the second "for all", and the third uses one of each, side by side.

The quantifiers can also come one after the other. A *circuit* computes a Boolean function of its inputs with gates for $\wedge$, $\vee$ and $\neg$, and its size is the number of gates. Chapter 6 treats circuits; here we only need that a machine evaluates a circuit in polynomial time. Consider the question:

4. *Is the circuit $C$ the smallest for its function?* It says: for each circuit $D$ with fewer gates, there is an input $a$ with $D(a) \neq C(a)$.

Here "for all $D$" comes first, and "there is $a$" depends on $D$. On 25 December 2026 nobody knows how to write this question with one quantifier, or with two quantifiers side by side. The order matters, as it does for the formulas $\forall x \, \exists y \, (x \neq y)$ and $\exists y \, \forall x \, (x \neq y)$ of @sec:spcx-tqbf: the first is true and the second is false.

F5 sorts the sets of numbers by the number of alternating quantifiers in front of a decidable relation. These are the classes $\Sigma_n$ and $\Pi_n$ of the arithmetical hierarchy (@def:ahier-sigma-n). This chapter does the same with two changes. The quantified words have polynomial length, and the relation is decided in polynomial time. In F5 the levels are proved different (@thm:ahier-proper). For the levels of this chapter, nobody knows on 25 December 2026 if any two of them are different.

::: check chk:phie-opening
1. Which of the three questions on the independence number are in $\mathrm{NP}$, and which are in $\mathrm{coNP}$? Name the quantifiers of each.
2. A graph $G$ has $6$ vertices, and the sets $\{0, 2, 4\}$ and $\{1, 3, 5\}$ are independent. What must a proof of $\alpha(G) = 3$ contain besides one of these sets?
3. Write question 4 with the quantifiers in the order "there is, for all". What does it say then?
:::
