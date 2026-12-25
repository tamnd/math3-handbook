---
title: Complete problems
---

Each level of the hierarchy has a complete problem: satisfiability with the quantifiers of the level in front of the formula. On level $1$ this is $\mathrm{SAT}$. A formula with *blocks* of variables $X_1, \dots, X_k$ has the form
$$ \exists X_1 \, \forall X_2 \, \exists X_3 \cdots \mathsf{Q} X_k \; \varphi , $$ {#eq:phie-blocks}
where the blocks are disjoint lists of variables, every variable of $\varphi$ is in one block, and $\exists X_i$ means "there is a value for each variable of $X_i$". A block may be empty. Such a formula is a formula of $\mathrm{TQBF}$ (@sec:spcx-tqbf) with the quantifiers of one block written together.

::: definition def:phie-sigma-sat (Satisfiability with k blocks) {lean="none: Mathlib has no classes defined by time"}
Let $k \geq 1$. The set $\Sigma_k\mathrm{SAT}$ consists of the codes of the true formulas @eq:phie-blocks with $k$ blocks. Here $\varphi$ is in conjunctive normal form if the last quantifier $\mathsf{Q}$ is $\exists$, and in disjunctive normal form if $\mathsf{Q}$ is $\forall$. The set $\Pi_k\mathrm{SAT}$ is defined in the same way with the quantifiers starting with $\forall$, and with the same rule for the last quantifier.
:::

These are the problems of [[quantified-sat-level|**satisfiability with $k$ blocks of quantifiers**]]. A formula in disjunctive normal form is a disjunction of *terms*, and a term is a conjunction of literals. The code of a formula lists the blocks and then the clauses or terms, and a word that is not a code is in neither set. So $\Sigma_1\mathrm{SAT}$ is $\mathrm{SAT}$ with a different code.

::: example ex:phie-exists-forall (A formula with two blocks)
Take $\exists x \, \forall y \, (x \vee y)$. The last quantifier is $\forall$, and $x \vee y$ is in disjunctive normal form with the two terms $x$ and $y$. For $x = 1$ the term $x$ is true for both values of $y$. So the formula is true and its code is in $\Sigma_2\mathrm{SAT}$.

The program `Sigma2` in `examples/D14/hierarchy/sigma2.go` decides such formulas with two loops.
:::

The normal form must fit the last quantifier. If this is $\exists$ and $\varphi$ is in disjunctive normal form, a machine finds term by term, in polynomial time, if $\exists X_k \, \varphi$ is true. Then the last block adds nothing, and the problem is one level lower. The same holds for $\forall$ and a conjunctive normal form.

::: theorem thm:phie-sigma-sat (Satisfiability with k blocks is complete) {lean="none: Mathlib has no classes defined by time"}
Let $k \geq 1$. The set $\Sigma_k\mathrm{SAT}$ is complete for $\Sigma_k^p$, and $\Pi_k\mathrm{SAT}$ is complete for $\Pi_k^p$, under $\leq_p$.
:::

The formula of the Cook-Levin theorem describes the run of the matrix on the word $\langle x, y_1 \cdots y_k \rangle$. We fix the letters of $x$, leave the letters of each $y_i$ as a block of variables, and put the variables of the run into the last block.

::: proof
*The set is in the class.* Let the word $y_i$ be the values of the variables in $X_i$. Then the code is in $\Sigma_k\mathrm{SAT}$ exactly if @eq:phie-sigma holds with the matrix "the word is a code, and $\varphi$ is true for these values". A machine evaluates a formula in polynomial time, so Part 1 of @prop:phie-rules gives $\Sigma_k\mathrm{SAT} \in \Sigma_k^p$.

*Hardness for odd $k$.* Let $A \in \Sigma_k^p$ with the polynomial $q$ and the matrix $D$. A deterministic machine decides $D$ in time $c \, T$ with $T(m) = m^c + c$, for a constant $c$. This $T$ is time-constructible (@prop:tihi-constructible), and a deterministic machine is a nondeterministic machine with $\delta_0 = \delta_1$. Take $\Phi_m$ of @thm:npcr-short-cook-levin for the length $m = 2n + 2 + k \, q(n)$ of $\langle x, y_1 \cdots y_k \rangle$, where $n = |x|$. The first $2n + 2$ letters of this word depend only on $x$. Let $\psi_x$ be $\Phi_m$ with the $2n + 2$ clauses of one literal that fix the first $2n + 2$ variables $z$ to these letters. Let $Y_i$ be the list of the $q(n)$ variables $z$ for the letters of $y_i$, and let $Z$ be the list of all other variables of $\Phi_m$. By Part 1 of @thm:npcr-short-cook-levin, for each value of $Y_1, \dots, Y_k$
$$ \langle x, y_1 \cdots y_k \rangle \in D \iff \exists Z \; \psi_x(Y_1, \dots, Y_k, Z) . $$
For odd $k$ the last quantifier of @eq:phie-sigma is $\exists$. So $x \in A$ exactly if $\exists Y_1 \, \forall Y_2 \cdots \exists (Y_k, Z) \; \psi_x$ is true. This formula has $k$ blocks, and $\psi_x$ is in conjunctive normal form. By Part 2 of @thm:npcr-short-cook-levin a machine computes it in time polynomial in $T(m)$, and so in $n$.

*Hardness for even $k$.* Now the last quantifier is $\forall$. The complement $\overline{D}$ is in $\mathrm{P}$, and the construction for $\overline{D}$ gives a formula $\overline{\psi}_x$ in conjunctive normal form with
$$ \langle x, y_1 \cdots y_k \rangle \in D \iff \neg \exists Z \; \overline{\psi}_x \iff \forall Z \; \neg \overline{\psi}_x . $$
By De Morgan's laws, $\neg \overline{\psi}_x$ is a formula in disjunctive normal form: each clause turns into a term. So $x \in A$ exactly if $\exists Y_1 \, \forall Y_2 \cdots \forall (Y_k, Z) \; \neg \overline{\psi}_x$ is true, which is a formula of $\Sigma_k\mathrm{SAT}$.

*The classes $\Pi_k^p$.* If $A \in \Pi_k^p$, then $\overline{A} \in \Sigma_k^p$ has a reduction to $\Sigma_k\mathrm{SAT}$. Negate each formula: all quantifiers change, and the normal form changes as the rule for the last quantifier asks. So $A \leq_p \Pi_k\mathrm{SAT}$. In the same way $\Pi_k\mathrm{SAT} \in \Pi_k^p$.
:::

The proof does not relativize in this form, since the formula describes a machine without an oracle.

## When the hierarchy has a complete problem

::: corollary cor:phie-complete-collapse (A complete problem stops the hierarchy) {lean="none: Mathlib has no classes defined by time"}
If some set is complete for $\mathrm{PH}$ under $\leq_p$, then $\mathrm{PH} = \Sigma_k^p$ for some $k$.
:::

::: proof
Let $C$ be complete. Since $C \in \mathrm{PH}$, there is a $k$ with $C \in \Sigma_k^p$. Every set of $\mathrm{PH}$ reduces to $C$, so it is in $\Sigma_k^p$ by Part 4 of @prop:phie-rules. So $\mathrm{PH} = \Sigma_k^p$.
:::

The set $\mathrm{TQBF}$ is complete for $\mathrm{PSPACE}$ (@thm:spcx-tqbf). Thus $\mathrm{PH} = \mathrm{PSPACE}$ would also stop the hierarchy (@exr:phie-ph-pspace-collapse).

## Problems on level 2

An *implicant* of a formula $\varphi$ is a conjunction of literals that implies $\varphi$.

::: theorem thm:phie-umans (Umans) {lean="none: Mathlib has no classes defined by time"}
The following problem is complete for $\Sigma_2^p$ under $\leq_p$: given a formula $\varphi$ and a number $k$, is there an implicant of $\varphi$ with at most $k$ literals?
:::

This is stated without proof (@umans2001). The problem is in $\Sigma_2^p$: there is a conjunction $t$ of at most $k$ literals such that for all assignments, if $t$ is true then $\varphi$ is true.

::: check chk:phie-complete
1. Is the formula $\forall x \, \exists y \, \big( (x \vee y) \wedge (\neg x \vee \neg y) \big)$ in $\Pi_2\mathrm{SAT}$? Check the normal form and the value.
2. In the proof of @thm:phie-sigma-sat for $k = 3$, which block gets the variables that describe the run of the matrix?
3. Why does the corollary need that the complete set lies in some $\Sigma_k^p$, and where does the proof use it?
:::
