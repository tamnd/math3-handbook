---
title: Satisfiability and consequence
---

F1 asked two questions about formulas. Is a formula true in every row of its table? Does a conclusion hold in each row where the premises hold? This section asks them for sets of formulas, which may be infinite. The two questions turn out to be one question, about satisfiability.

## Satisfiable sets

::: definition def:plf-satisfiable (Satisfiable)
Let $\Gamma$ be a set of formulas. A truth assignment $v$ *satisfies* $\Gamma$ when $\overline{v}(\varphi) = 1$ for each $\varphi \in \Gamma$. The set $\Gamma$ is **satisfiable** when some truth assignment satisfies it, and unsatisfiable otherwise. A formula $\varphi$ is satisfiable when the set $\{\varphi\}$ is.
:::

::: lean def:plf-satisfiable
:::

The set $\{p \to q, \ q \to r, \ p\}$ is satisfiable, by $p = q = r = 1$. The set $\{p, \neg p\}$ is not. A formula is unsatisfiable exactly when it is a contradiction in the sense of F1, false in every row of its table. Can an infinite set be unsatisfiable while each of its finite subsets is satisfiable? Chapter 4 proves that it cannot: a set of formulas is satisfiable when each of its finite subsets is. That is the compactness theorem of propositional logic.

## Consequence

::: definition def:plf-consequence (Semantic consequence)
Let $\Gamma$ be a set of formulas and $\varphi$ a formula. Then $\varphi$ is a **semantic consequence** of $\Gamma$, written $\Gamma \models \varphi$, when each truth assignment that satisfies $\Gamma$ also satisfies $\varphi$. We write $\psi_1, \dots, \psi_n \models \varphi$ for $\{\psi_1, \dots, \psi_n\} \models \varphi$, and $\models \varphi$ for $\varnothing \models \varphi$.
:::

::: lean def:plf-consequence
:::

Since each assignment satisfies $\varnothing$, the statement $\models \varphi$ says that each assignment satisfies $\varphi$: so $\models \varphi$ says that $\varphi$ is a tautology (@def:tautology). In the same way $\varphi \equiv \psi$ holds exactly when $\varphi \models \psi$ and $\psi \models \varphi$, exactly when $\models (\varphi \leftrightarrow \psi)$. The symbol $\models$ is a symbol of the metalanguage: $\Gamma \models \varphi$ is a statement about $\Gamma$ and $\varphi$, true or false, and it is not a formula.

::: example ex:plf-consequence (A chain of implications)
Let $\Gamma = \{p \to q, \ q \to r\}$ and $\varphi = p \to r$. There are 8 assignments to $p$, $q$, $r$. Write each as the string of the values of $p$, $q$ and $r$, so that 101 gives $p$ and $r$ the value 1. The assignments that satisfy $\Gamma$ are 000, 001, 011 and 111. The assignments that satisfy $\varphi$ are those with $p = 0$ or $r = 1$: 000, 001, 010, 011, 101 and 111. The first set is inside the second, so $\Gamma \models \varphi$. @fig:plf-consequence-sets draws the two sets.
:::

::: figure fig:plf-consequence-sets {fig=f2-plf-consequence-sets width=0.95}
The 8 assignments to $p$, $q$, $r$, each written as the values of $p$, $q$ and $r$. The inner region holds the assignments that satisfy $\Gamma = \{p \to q, q \to r\}$, and the middle region those that satisfy $\varphi = p \to r$. The inner region lies inside the middle one, which is what $\Gamma \models \varphi$ means.
:::

A larger $\Gamma$ has a smaller set of assignments, so it has more consequences. If $\Gamma$ is unsatisfiable, its set is empty, and every $\varphi$ is a consequence of $\Gamma$.

## Consequence and unsatisfiability

::: proposition prop:plf-consequence-unsat (Consequence by contradiction)
$\Gamma \models \varphi$ if and only if $\Gamma \cup \{\neg \varphi\}$ is unsatisfiable.
:::

::: proof
Assume $\Gamma \models \varphi$, and let $v$ satisfy $\Gamma$. Then $\overline{v}(\varphi) = 1$, so $\overline{v}(\neg \varphi) = 0$, and $v$ does not satisfy $\Gamma \cup \{\neg \varphi\}$. So no assignment satisfies this set.

Conversely, assume that $\Gamma \cup \{\neg \varphi\}$ is unsatisfiable, and let $v$ satisfy $\Gamma$. Then $v$ does not satisfy $\neg \varphi$, so $\overline{v}(\neg \varphi) = 0$ and $\overline{v}(\varphi) = 1$. So $\Gamma \models \varphi$.
:::

::: lean prop:plf-consequence-unsat
:::

This is the proof by contradiction of F1, Section 3.4, as a fact about formulas: to show that $\varphi$ follows from $\Gamma$, add $\neg \varphi$ and show that no assignment satisfies all of them. In particular $\varphi$ is a tautology exactly when $\neg \varphi$ is unsatisfiable. So a program that decides satisfiability also decides consequence and tautologies. Chapter 2 builds such a program.

::: proposition prop:plf-semantic-deduction (Semantic deduction)
$\Gamma \cup \{\varphi\} \models \psi$ if and only if $\Gamma \models (\varphi \to \psi)$.
:::

::: proof
Assume $\Gamma \cup \{\varphi\} \models \psi$, and let $v$ satisfy $\Gamma$. If $\overline{v}(\varphi) = 0$, then $\overline{v}(\varphi \to \psi) = 1$. If $\overline{v}(\varphi) = 1$, then $v$ satisfies $\Gamma \cup \{\varphi\}$, so $\overline{v}(\psi) = 1$ and again $\overline{v}(\varphi \to \psi) = 1$.

Conversely, assume $\Gamma \models (\varphi \to \psi)$, and let $v$ satisfy $\Gamma \cup \{\varphi\}$. Then $\overline{v}(\varphi \to \psi) = 1$ and $\overline{v}(\varphi) = 1$, so $\overline{v}(\psi) = 1$ by @eq:plf-truth-functions.
:::

::: lean prop:plf-semantic-deduction
:::

The proposition moves a hypothesis into the conclusion and back. A proof in F1 of "if $\varphi$, then $\psi$" assumed $\varphi$ and proved $\psi$; the proposition says that this method is correct for formulas. Chapter 3 proves the same fact for derivations, where it is the deduction theorem.

## Valid arguments

F1 called an argument with premises $A_1, \dots, A_n$ and conclusion $B$ valid when $B$ is true in each row where all premises are true (@def:stmt-valid-argument). In the language of this chapter, the argument is valid exactly when
$$ A_1, \dots, A_n \models B . $$
By @prop:plf-semantic-deduction, applied $n$ times, this holds exactly when $\models A_1 \to (A_2 \to \dots (A_n \to B) \dots)$. So modus ponens is the fact $p, \ p \to q \models q$, and the chain of @ex:plf-consequence is the fact that "if $p$ then $q$; if $q$ then $r$; so if $p$ then $r$" is a valid argument. Consequence is more general than a valid argument in one way: $\Gamma$ may be infinite. We return to infinite sets in Chapter 4.

::: check chk:plf-consequence
1. Is $\{p \vee q, \ \neg p, \ \neg q\}$ satisfiable? Is $\{p \vee q, \ p \to r, \ q \to r, \ \neg r\}$?
2. Decide if $p \vee q, \ \neg p \models q$, and if $p \to q \models q \to p$. For the one that fails, give an assignment that shows it.
3. Use @prop:plf-consequence-unsat to show that $\models p \vee \neg p$.
:::
