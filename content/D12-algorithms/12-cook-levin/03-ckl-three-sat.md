---
title: Three literals in each clause
---

## From CNF-SAT to 3-SAT

The reductions of the next sections start from formulas whose clauses all have the same small length. A gadget for a clause is then a fixed piece of a graph or a number.

::: definition def:ckl-three-sat (3-SAT)
**3-SAT** is the restriction of CNF-SAT to formulas in which each clause has exactly three literals, on three different variables.
:::

::: lean def:ckl-three-sat
:::

::: theorem thm:ckl-three-sat (3-SAT is NP-complete) {lean="none: the proof needs the theorem of Cook and Levin, which this library has not stated yet"}
3-SAT is NP-complete.
:::

::: proof
3-SAT is in NP, since it is a special case of CNF-SAT. We reduce CNF-SAT to it, clause by clause. First drop repeated literals from each clause, and drop each clause that holds a literal and its negation, since every assignment satisfies it. Let $C = (\ell_1 \vee \dots \vee \ell_k)$ be a clause that remains, and let $y$, $z$, $y_1, y_2, \dots$ be new variables, different for each clause.

- If $k = 3$, keep $C$.
- If $k = 2$, use $(\ell_1 \vee \ell_2 \vee y) \wedge (\ell_1 \vee \ell_2 \vee \neg y)$.
- If $k = 1$, use the four clauses $(\ell_1 \vee \pm y \vee \pm z)$ with all four choices of signs.
- If $k = 0$, use the eight clauses on three new variables with all choices of signs. No assignment satisfies them, and no assignment satisfies the empty clause either.
- If $k \ge 4$, use the chain
$$
(\ell_1 \vee \ell_2 \vee y_1) \wedge (\neg y_1 \vee \ell_3 \vee y_2) \wedge (\neg y_2 \vee \ell_4 \vee y_3) \wedge \dots \wedge (\neg y_{k-3} \vee \ell_{k-1} \vee \ell_k).
$$

For $k \le 2$, the new clauses with the same $\ell$ part differ only in the signs of the new variables. So some new clause has all its new literals false, and the group holds for an assignment exactly when it satisfies $C$.

For $k \ge 4$, suppose that an assignment makes $\ell_t$ true. Set $y_i$ true for $i \le t - 2$ and false for $i \ge t - 1$. Each clause of the chain then has a true literal: the clauses before $\ell_t$ by $y_i$, the clause of $\ell_t$ by $\ell_t$, and the clauses after it by $\neg y_i$. Conversely, suppose that all $\ell_i$ are false. Then the first clause forces $y_1$ true, the second forces $y_2$ true, and so on up to $y_{k-3}$, and the last clause is false. So the chain is satisfiable, with values for the $y_i$, exactly when $C$ is satisfied.

The new formula has at most $8$ clauses for each short clause and $k - 2$ clauses for a clause of length $k \ge 4$, so its size is $O(|\varphi|)$, and a single pass writes it. The original formula is satisfiable if and only if the new one is, since the new variables of each clause appear in no other clause.
:::

The function `ToThreeSAT` of the package follows the proof, case by case. The tests apply it to random formulas with clauses of 0 to 6 literals. They check that each result has three literals on different variables in each clause, and that it is satisfiable exactly when the input is.

The bound three is tight in a strong sense. C. A. Tovey showed in 1984 that 3-SAT stays NP-complete when each variable occurs in at most four clauses [@tovey1984]. He also showed that a formula of 3-SAT in which each variable occurs in at most three clauses is always satisfiable. @exr:ckl-four-occurrences asks for the first half.

## Two literals in each clause

With two literals in each clause the problem is in P. 2-SAT is the restriction of CNF-SAT to clauses of at most two literals.

::: proposition prop:ckl-two-sat (2-SAT is in P) {lean="none: the proof needs the implication graph of a formula and its strong components, which this library has not stated yet"}
2-SAT is decided in $O(n + m)$ steps for $n$ variables and $m$ clauses.
:::

::: proof
A clause of one literal $\ell$ is the same as $(\ell \vee \ell)$. Chapter 6 builds the implication graph, with an arc from $\neg a$ to $b$ and from $\neg b$ to $a$ for each clause $(a \vee b)$. It shows that the formula is satisfiable exactly when no variable lies in the same strong component as its negation (@exr:gra-two-sat). The strong components take $O(n + m)$ steps.
:::

So the step from two to three literals in a clause is the step from linear time to NP-complete, unless $\mathrm{P} = \mathrm{NP}$. The reason is visible in the reduction: a clause of two literals is two implications, and implications chain along paths of a graph. A clause of three literals says "if $a$ and $b$ are false, then $c$ is true", and a condition on two literals at once does not fit into a graph of single literals. The same pattern appears for colourings in @sec:ckl-colouring: two colours are easy and three are hard.

::: check chk:ckl-three-sat
1. Write the chain for the clause $(x_1 \vee x_2 \vee x_3 \vee x_4 \vee x_5)$, and give values to the new variables when only $x_4$ is true.
2. Why must the new variables of different clauses be different?
3. Write the implication graph of $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (\neg x_2 \vee x_1)$. Is the formula satisfiable?
:::
