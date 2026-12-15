---
title: Exercises
---

::: exercise exr:bool-normal-forms {level=1}
Find a DNF and a CNF for each formula, once from the table and once by @alg:bool-cnf.

1. $p \to (q \wedge r)$
2. $\neg (p \to q) \vee r$
3. $(p \leftrightarrow q) \wedge \neg r$
:::

::: exercise exr:bool-complete-sets {level=1}
1. Which of these sets are functionally complete: $\{\neg, \to\}$, $\{\vee, \to\}$, $\{\wedge, \bot, \neg\}$, $\{\leftrightarrow, \bot\}$? For the last one, use @exr:bool-iff-incomplete.
2. Let $f$ be a monotone Boolean function that is not constant. Prove that $f$ is the function of a formula in $\wedge$ and $\vee$ only, by deleting the negative literals from the formula of @thm:bool-functional-completeness.
:::

::: exercise exr:bool-small-atoms {level=1}
1. Find the atoms of $\mathcal{P}(\{1, 2, 3, 4\})$ and write $\{1, 3, 4\}$ as a join of atoms.
2. The divisors of 30 with $a \vee b = \operatorname{lcm}(a, b)$, $a \wedge b = \gcd(a, b)$, $a' = 30/a$, $0 = 1$ and $1 = 30$ form a Boolean algebra. Find its atoms and the isomorphism of @thm:bool-finite-representation.
3. Explain why the divisors of 12, with gcd, lcm and $a' = 12/a$, do not form a Boolean algebra.
:::

::: exercise exr:bool-cnf-blowup {level=2}
1. Show that `product` gives exactly $2^n$ clauses for $\varphi_n$ of @prop:bool-cnf-blowup.
2. Let $\psi_n = (p_1 \vee q_1) \wedge \dots \wedge (p_n \vee q_n)$. Prove that each DNF equivalent to $\psi_n$ has at least $2^n$ conjunctions. Use the proof of @prop:bool-cnf-blowup and duality.
:::

::: exercise exr:bool-iff-incomplete {level=2}
Call a Boolean function affine if it has the form $f(a) = c_0 + c_1 a_1 + \dots + c_n a_n$ modulo 2, with constants $c_i \in \{0, 1\}$.

1. Show that the functions of $\neg p$, $p \leftrightarrow q$ and $\bot$ are affine.
2. Prove by induction that each formula in $\neg$, $\leftrightarrow$ and $\bot$ has an affine function.
3. Deduce that $\{\neg, \leftrightarrow, \bot\}$ is not functionally complete, since $p \wedge q$ is not affine.
:::

::: exercise exr:bool-finite-cofinite {level=2}
Let $B$ be the set of the subsets $A$ of $\mathbb{N}$ such that $A$ or $\mathbb{N} \setminus A$ is finite.

1. Prove that $B$ is closed under union, intersection and complement, so that it is a Boolean algebra.
2. Prove that the atoms of $B$ are the sets $\{n\}$, and that each nonzero element lies above an atom.
3. Prove that $B$ is countable, so it is not isomorphic to $\mathcal{P}(X)$ for any set $X$.
:::

::: exercise exr:bool-ring {level=2}
Prove @prop:bool-ring. Show first that $a \oplus 0 = a$, $a \oplus a = 0$ and $a \oplus b = (a \vee b) \wedge (a \wedge b)'$. For the associativity of $\oplus$, note that the joins of the eight meets $a_1 \wedge b_1 \wedge c_1$, with $a_1 \in \{a, a'\}$ and so on, form a finite Boolean algebra that contains $a$, $b$ and $c$. By @thm:bool-finite-representation you may compute in a power set.
:::

::: exercise exr:bool-dpll-hand {level=2}
Run @alg:bool-dpll by hand on the clauses $p \vee q \vee r$, $\neg p \vee q$, $\neg q \vee r$, $\neg r \vee p$, $\neg p \vee \neg q \vee \neg r$. Split on the first literal of the first clause. Draw the search tree, and give the answer.
:::

::: exercise exr:bool-ultrafilter-char {level=3}
1. Prove that conditions 2 and 3 of @prop:bool-ultrafilter-char are equivalent for a proper filter.
2. Prove that each ultrafilter of a finite Boolean algebra is the principal filter of an atom.
3. Prove that a proper filter $F$ is the intersection of the ultrafilters that contain it, when each proper filter lies in an ultrafilter.
:::

::: exercise exr:bool-tseitin {level=3}
Prove @prop:bool-tseitin. Show that, for an assignment $v$ on the variables of $\varphi$, there is exactly one extension $w$ that satisfies the clauses of the nodes, namely $w(x_\psi) = \overline{v}(\psi)$, by induction on the subformulas. Then look at the unit clause $x_\varphi$.
:::

::: exercise exr:bool-atomless {level=3}
Let $V = \{p_0, p_1, \dots\}$. Prove that $\mathcal{L}_V$ has no atoms. Given $[\varphi] \neq 0$, take a variable $p$ that does not occur in $\varphi$, and compare $[\varphi \wedge p]$ with $[\varphi]$ and with 0.
:::

::: exercise exr:bool-2sat {level=3}
A 2-CNF is a CNF whose clauses have at most two literals. Make a directed graph whose vertices are the literals, with the edges $\overline{\ell_1} \to \ell_2$ and $\overline{\ell_2} \to \ell_1$ for each clause $\ell_1 \vee \ell_2$. Treat a clause $\ell$ as $\ell \vee \ell$.

1. Show that if there is a path from $\ell$ to $m$, each assignment that satisfies the 2-CNF and makes $\ell$ true makes $m$ true.
2. Deduce that the 2-CNF is unsatisfiable if some $p$ has a path from $p$ to $\neg p$ and a path from $\neg p$ to $p$.
3. Prove the converse. If no such $p$ exists, set the variables one at a time: choose a literal $\ell$ with no path from $\ell$ to $\overline{\ell}$, make true each literal reachable from $\ell$, and repeat. Check that no clause becomes false.
4. Run the method on $p \vee q$, $\neg p \vee q$, $p \vee \neg q$, $\neg p \vee \neg q$.
:::

::: exercise exr:bool-huntington {level=4 source=huntington1904}
E. V. Huntington's first set of postulates for the algebra of logic is close to @def:bool-algebra, and it does not contain associativity. This exercise proves associativity from the four pairs of axioms of @def:bool-algebra and the laws 1 to 4 of @prop:bool-laws, whose proofs did not use it.

1. Prove: if $a \wedge x = a \wedge y$ and $a' \wedge x = a' \wedge y$, then $x = y$.
2. Let $x = a \vee (b \vee c)$ and $y = (a \vee b) \vee c$. Show that $a \wedge x = a = a \wedge y$.
3. Show that $a' \wedge x = a' \wedge (b \vee c) = a' \wedge y$. Conclude $x = y$, and get the associativity of $\wedge$ by duality.
:::

::: exercise exr:bool-stone-ideals {level=4 source=stone1936}
M. H. Stone worked with Boolean rings and their ideals. Let $B$ be a Boolean algebra seen as a ring, as in @prop:bool-ring.

1. Prove that a subset $I$ is an ideal of the ring, a subgroup under $\oplus$ with $ab \in I$ for $a \in I$ and $b \in B$, exactly when $0 \in I$, $a \vee b \in I$ for $a, b \in I$, and $b \leq a \in I$ implies $b \in I$.
2. Prove that $I$ is such an ideal exactly when $\{a' : a \in I\}$ is a filter, and that maximal ideals other than $B$ match ultrafilters.
3. Restate @thm:bool-stone in terms of maximal ideals.
:::

::: exercise exr:bool-shannon {level=4 source=shannon1938}
C. E. Shannon described circuits of switches by Boolean algebra. Two switches in series let current pass when both are closed, and two in parallel when one is closed.

1. Show that series is $\wedge$ and parallel is $\vee$ on the values closed $= 1$ and open $= 0$.
2. Prove Shannon's expansion: for each Boolean function $f$, $f(x, y) = (x \wedge f(1, y)) \vee (x' \wedge f(0, y))$, where $y$ stands for the other arguments.
3. A circuit is $(x \wedge y) \vee (x \wedge y') \vee (x' \wedge y)$. Use the laws of @prop:bool-laws to find a circuit with two switches that does the same.
:::

::: exercise exr:bool-quine {level=4 source=quine1952}
W. V. Quine studied the shortest DNF of a Boolean function. An implicant of $f$ is a conjunction $\mu$ of literals with $\mu \models f$, and it is prime if no conjunction of a proper subset of its literals is an implicant.

1. Prove that a shortest DNF of $f$, with the fewest literals in all, is a disjunction of prime implicants.
2. Find the prime implicants of the majority function of @fig:bool-dnf-from-table, and a shortest DNF.
3. Find the prime implicants of the function of $(p \wedge q) \vee (\neg p \wedge r)$. Show that $q \wedge r$ is one of them, and that a shortest DNF does not need it.
:::

::: exercise exr:bool-davis-putnam {level=4 source=davis1960}
The procedure of M. Davis and H. Putnam removes a variable without splitting. For a set $S$ of clauses and a variable $p$, let $S_p$ be the clauses that contain $p$, $S_{\neg p}$ those that contain $\neg p$, and $R$ the rest. The resolvent of $C \in S_p$ and $D \in S_{\neg p}$ is $(C \setminus \{p\}) \cup (D \setminus \{\neg p\})$.

1. Prove that $S$ is satisfiable exactly when $R$ together with all the resolvents is satisfiable.
2. Apply the rule to the six clauses of @fig:bool-opening, removing $p$ first.
3. Show that the rule can square the number of clauses. M. Davis, G. Logemann and D. Loveland replaced it by splitting [@davis1962]; explain why splitting needs less memory.
:::

::: exercise exr:bool-compute-dpll {level=2 compute=true}
Use examples/F2/sat, or write your own solver.

1. Check that DPLL agrees with the truth table on 1000 random formulas with at most 12 variables.
2. Count the calls of DPLL on $P_n$ for $n \leq 8$, and compare with @fig:bool-pigeonhole.
3. Change the choice of the split literal, and measure the effect on $P_n$ and on random CNFs with 3 literals per clause, 50 variables and 213 clauses.
:::
