---
title: Quantified formulas
---

SAT asks if a formula has *some* good assignment. In this section the quantifiers can change: for each value of $x$ there is a value of $y$, and so on. The new problem is as hard as each problem in $\mathrm{PSPACE}$.

::: definition def:spcx-tqbf (Quantified Boolean formula) {lean="none: Mathlib has no such formulas"}
A [[quantified-boolean-formula|**quantified Boolean formula**]] is an expression $Q_1 x_1 \, Q_2 x_2 \dots Q_n x_n \; \varphi$. Here $\varphi$ is a propositional formula with variables among $x_1, \dots, x_n$, and each $Q_i$ is $\forall$ or $\exists$. The variables take the values $0$ (false) and $1$ (true). So $\forall x \, \psi$ is true if $\psi$ is true for $x = 0$ and for $x = 1$, and $\exists x \, \psi$ is true if $\psi$ is true for at least one of them. The set $\mathrm{TQBF}$ contains the true quantified Boolean formulas, written as words.
:::

The order of the quantifiers matters. The formula $\forall x \, \exists y \, (x \neq y)$ is true: take $y = \neg x$. The formula $\exists y \, \forall x \, (x \neq y)$ is false, since one value of $y$ cannot differ from both values of $x$. Here $x \neq y$ is short for $(x \vee y) \wedge (\neg x \vee \neg y)$.

SAT is the case in which all quantifiers are $\exists$. If all are $\forall$, the formula is true exactly if $\varphi$ is a tautology.

A set $B$ is *PSPACE-hard* if $A \le_p B$ for each $A \in \mathrm{PSPACE}$. It is *PSPACE-complete* if moreover $B \in \mathrm{PSPACE}$. If a PSPACE-complete set is in $\mathrm{P}$, then $\mathrm{P} = \mathrm{PSPACE}$, because a composition of two functions with polynomial time has polynomial time.

::: theorem thm:spcx-tqbf (TQBF is PSPACE-complete) {lean="none: Mathlib has no space classes"}
The set $\mathrm{TQBF}$ is PSPACE-complete.
:::

## TQBF needs little space

::: proof (of $\mathrm{TQBF} \in \mathrm{PSPACE}$)
The input is $Q_1 x_1 \dots Q_n x_n \, \varphi$. A machine evaluates it from left to right by a recursion. For $Q_1 x_1$ it tries $x_1 = 0$ and evaluates the rest, then it tries $x_1 = 1$ and evaluates the rest again. It joins the two answers with "and" for $\forall$ and with "or" for $\exists$. When all $n$ variables have values, it evaluates $\varphi$.

*The tapes.* One tape holds the present values of $x_1, \dots, x_n$, one bit for each. A second tape holds for each variable the answer for $x_i = 0$, as soon as it is known. A third tape has room for the evaluation of $\varphi$: a copy of $\varphi$ with values in place of the variables, in which the machine replaces subformulas by their values.

*The count.* The two evaluations for $x_i = 0$ and $x_i = 1$ use the same cells, one after the other. So the space is $O(N)$ for an input of length $N$. The machine goes through $2^n$ assignments, so it halts.
:::

## A short formula for a long computation

For the other half we need a formula that says "the machine $M$ accepts $x$". In the proof of the Cook-Levin theorem, the formula has variables for each step of the machine. A machine with polynomial space can make exponentially many steps, so this formula would be too long. We use the room in the middle of the way, from the opening of this chapter.

::: figure fig:spcx-tqbf {fig=d14-spcx-tqbf width=0.95}
Two ways to say that $D$ follows from $C$ in at most $2^i$ steps. Left, the formula has one copy of the formula for $2^{i-1}$ for each half, so after three levels there are eight copies. Right, the pair $(U, W)$ can be each of the two halves, and one copy speaks about $(U, W)$.
:::

::: proof (that $\mathrm{TQBF}$ is PSPACE-hard)
Let $M$ be a deterministic machine that decides $A$ in space $p(n)$, for a polynomial $p$ with $p(n) \geq n + 2$. We may suppose that $M$ erases its work tapes before it accepts and brings all heads back to the start. So it has only one accepting configuration. Let $x$ be an input of length $n$. We build a formula of polynomial length that is true exactly if $M$ accepts $x$.

*Configurations as bits.* The heads of $M$ stay on $O(p(n))$ cells of each work tape. We give a configuration by the following bits: for each state the bit "$M$ is in this state", for each $i = 0, \dots, n + 1$ the bit "the input head is at $i$", for each cell and each symbol the bit "the cell has this symbol", and for each cell the bit "the head is here". Together these are $m = O(p(n))$ bits. We write $C$, $D$, $E, \dots$ for blocks of $m$ variables, and $C = D$ for the formula $\bigwedge_{l} (C_l \leftrightarrow D_l)$ with $O(m)$ symbols.

*One step.* We need a formula $\operatorname{step}(C, D)$ as follows: if $C$ is a configuration in the run of $M$ on $x$, then $\operatorname{step}(C, D)$ is true exactly if $D = C$ or $D$ is the next configuration. Take a state $q$ that does not halt, a letter $a_0$, and one symbol $a_j$ for each work tape $j$. There are constantly many such choices. The following is a formula with $O(m)$ symbols: $C$ has the state $q$, the input head is at one of the places $i$ with $x_i = a_0$, and for each $j$ there is a cell of the tape $j$ that has the head and the symbol $a_j$. The table of $M$ gives the next state, the new symbols and the moves for this choice. So a second formula with $O(m)$ symbols says that $D$ is the result. It has a constant number of conditions for each cell: the head bits move by at most one place, the cell with the head gets its new symbol, and all other cells keep theirs. Then $\operatorname{step}(C, D)$ is the disjunction of $C = D$ and of the conjunctions of these two formulas over all choices. It has $O(m)$ symbols.

*Many steps.* Let $\operatorname{reach}_0 = \operatorname{step}$, and for $i \geq 1$
$$ \operatorname{reach}_i(C, D) = \exists E \; \forall U \; \forall W \; \Bigl( \bigl( (U = C \wedge W = E) \vee (U = E \wedge W = D) \bigr) \to \operatorname{reach}_{i-1}(U, W) \Bigr) . $$ {#eq:spcx-reach}
A quantifier for a block stands for $m$ quantifiers. The formula inside has to hold for the pairs $(C, E)$ and $(E, D)$, and for all other pairs $(U, W)$ it says nothing. So it says that some $E$ follows from $C$ in at most $2^{i-1}$ steps, and that $D$ follows from $E$ in at most $2^{i-1}$ steps. By induction on $i$: if $C$ is a configuration in the run of $M$ on $x$, then $\operatorname{reach}_i(C, D)$ is true exactly if $D$ is a configuration at most $2^i$ steps later in the run.

*The formula for $x$.* Let $C_0$ be the bits of the start configuration on $x$, and let $C_{\mathrm{acc}}$ be the bits of the accepting configuration. These are constants, and we put them into the formula $\operatorname{reach}_m(C_0, C_{\mathrm{acc}})$ and remove them by rules such as $(1 \leftrightarrow y) \equiv y$. The run of $M$ never repeats a configuration, and different configurations are different words of $m$ bits. So the run has fewer than $2^m$ steps, and the formula is true exactly if $M$ accepts $x$.

*The size.* By @eq:spcx-reach the formula $\operatorname{reach}_i$ has $O(m)$ symbols more than $\operatorname{reach}_{i-1}$. So $\operatorname{reach}_m$ has $O(m) + m \cdot O(m) = O(m^2)$ symbols. Each level needs its own names for the variables in $E$, $U$ and $W$. This gives $3m^2$ names with $O(\log m)$ letters each, and a word of length $O(m^2 \log m)$. A machine writes it in polynomial time, level by level.

*All quantifiers to the front.* In a quantified Boolean formula all quantifiers stand at the left. In $\operatorname{reach}_i$ the quantifiers of $\operatorname{reach}_{i-1}$ stand on the right side of an implication. If the variable $y$ does not occur in $\alpha$, then $\alpha \to \exists y \, \beta$ is equivalent to $\exists y \, (\alpha \to \beta)$, and the same holds for $\forall$. All names are different, so we can move all quantifiers to the front, in the order in which they stand. The length does not change.
:::

The formula with two copies, $\exists E \, (\operatorname{reach}_{i-1}(C, E) \wedge \operatorname{reach}_{i-1}(E, D))$, is right too, but its length doubles at each level. For $i = 10$ it has $1024$ copies of $\operatorname{step}$. The formula of the proof has one copy of $\operatorname{step}$ and ten conditions before it. The universal quantifier lets both halves use the same text, as two calls of a function use the same code.

The proof looks inside a step: it needs that a step changes only a few cells. If $M$ has an oracle, one step can depend on a whole long question. So this proof does not relativize as it stands, and neither does the proof of the Cook-Levin theorem.

## A normal form

For reductions it is good to have formulas of a simple shape.

::: corollary cor:spcx-tqbf-cnf (Clauses with three literals) {lean="none: Mathlib has no space classes"}
The set of the true formulas
$$ \exists x_1 \, \forall x_2 \, \exists x_3 \dots \forall x_{n-1} \, \exists x_n \; \varphi , \qquad n \text{ odd} , $$
in which $\varphi$ is a conjunction of clauses with one, two or three literals, is PSPACE-complete.
:::

::: proof
The set is in $\mathrm{PSPACE}$ by @thm:spcx-tqbf. For the hardness let $Q_1 x_1 \dots Q_k x_k \, \varphi$ be any quantified Boolean formula. The Tseitin transformation (@prop:bool-tseitin) gives a conjunction $T(\varphi)$ of clauses with at most three literals and with new variables $y_1, \dots, y_r$. Each assignment that satisfies $\varphi$ extends to one that satisfies $T(\varphi)$, and each assignment that satisfies $T(\varphi)$ satisfies $\varphi$. So $\varphi$ is equivalent to $\exists y_1 \dots \exists y_r \, T(\varphi)$, and we put these quantifiers after $Q_k x_k$.

If two neighbors in the row of quantifiers are equal, we put a quantifier of the other kind between them, with a new variable that occurs in no clause. In the same way we make sure that the first and the last quantifier are $\exists$. This does not change the value, and the formula grows by a constant factor and by the length of the names.
:::

::: check chk:spcx-tqbf
1. Find the values of $\forall x \, \exists y \, \forall z \, \bigl( (x \vee y) \wedge (\neg y \vee z) \bigr)$ and of $\forall x \, \exists y \, \forall z \, \bigl( (x \vee y \vee z) \wedge (\neg x \vee \neg y \vee z) \bigr)$.
2. In @eq:spcx-reach, replace $\forall U \, \forall W$ by $\exists U \, \exists W$. What does the formula say now?
3. A machine uses $m = 100$ bits for a configuration. How many quantifiers has the formula $\operatorname{reach}_m$ of the proof?
:::
