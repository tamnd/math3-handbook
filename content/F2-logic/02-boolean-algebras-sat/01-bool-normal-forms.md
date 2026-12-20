---
title: Normal forms
---

In F1 you read a formula off a truth table, one term for each row with value T (@exr:stmt-dnf). This section proves that the method always works, and gives a second method that rewrites a formula with the laws of logic. It also shows that one of the two normal forms can be exponentially longer than the formula.

## Literals and clauses

A long disjunction $\psi_1 \vee \psi_2 \vee \psi_3$ stands for $((\psi_1 \vee \psi_2) \vee \psi_3)$, and the same holds for $\wedge$. By the associative and commutative laws of @prop:stmt-laws, the value does not depend on the grouping or the order of the parts. The disjunction of no formulas is $\bot$, and the conjunction of no formulas is $\neg \bot$, so that the rules below also hold for $k = 0$.

::: definition def:bool-literal (Literal and clause)
A **literal** is a variable $p$ or the negation $\neg p$ of a variable. The literals $p$ and $\neg p$ are complementary, and we write $\overline{\ell}$ for the literal complementary to $\ell$. A **clause** is a disjunction $\ell_1 \vee \dots \vee \ell_k$ of literals. The clause with $k = 0$ is the empty clause $\bot$.
:::

::: lean def:bool-literal
:::

::: definition def:bool-cnf (Conjunctive normal form)
A formula is in **conjunctive normal form**, or CNF, when it is a conjunction $C_1 \wedge \dots \wedge C_m$ of clauses.
:::

::: lean def:bool-cnf
:::

::: definition def:bool-dnf (Disjunctive normal form)
A formula is in **disjunctive normal form**, or DNF, when it is a disjunction $D_1 \vee \dots \vee D_m$ in which each $D_i$ is a conjunction of literals.
:::

::: lean def:bool-dnf
:::

For example, $(p \vee \neg q) \wedge \neg r$ is in CNF with two clauses, and $(p \wedge \neg q) \vee (\neg p \wedge q)$ is in DNF. A single literal is in both forms.

A truth assignment satisfies a clause when it gives the value 1 to at least one of its literals, and it satisfies a CNF when it satisfies each clause. So the order of the literals in a clause and the repetitions do not matter, and the same holds for the clauses of a CNF. Programs store a clause as a set of literals and a CNF as a set of clauses. With this view the empty clause has no literal and no assignment satisfies it, and the CNF with no clauses is satisfied by each assignment.

## Every formula has both normal forms

::: theorem thm:bool-normal-form (Normal forms)
Each formula $\varphi$ is logically equivalent to a formula in DNF and to a formula in CNF, both with variables in $\operatorname{var}(\varphi)$.
:::

::: proof
Let $\operatorname{var}(\varphi) = \{p_1, \dots, p_n\}$. For an assignment $v$ on these variables, let $\mu_v = \ell_1 \wedge \dots \wedge \ell_n$, where $\ell_i = p_i$ if $v(p_i) = 1$ and $\ell_i = \neg p_i$ if $v(p_i) = 0$. An assignment $w$ satisfies $\mu_v$ exactly when $w$ agrees with $v$ on $p_1, \dots, p_n$. Let $\delta$ be the disjunction of the $\mu_v$ over the assignments $v$ with $\overline{v}(\varphi) = 1$. Then $w$ satisfies $\delta$ exactly when $w$ agrees on $\operatorname{var}(\varphi)$ with an assignment that satisfies $\varphi$, and by @prop:plf-coincidence this happens exactly when $w$ satisfies $\varphi$. So $\delta$ is a DNF equivalent to $\varphi$. If no $v$ satisfies $\varphi$, then $\delta = \bot$; to keep the variables of $\varphi$ we can use $p_1 \wedge \neg p_1$ instead.

For the CNF, apply the first part to $\neg \varphi$: it gives a DNF $\mu_1 \vee \dots \vee \mu_m$ equivalent to $\neg \varphi$. Then $\varphi$ is equivalent to $\neg(\mu_1 \vee \dots \vee \mu_m)$, and by De Morgan's laws (@prop:de-morgan-logic) and replacement (@prop:plf-replacement) to $\neg \mu_1 \wedge \dots \wedge \neg \mu_m$. By De Morgan's laws again, $\neg(\ell_1 \wedge \dots \wedge \ell_n)$ is equivalent to the clause $\overline{\ell_1} \vee \dots \vee \overline{\ell_n}$, since $\neg \neg p$ is equivalent to $p$.
:::

::: lean thm:bool-normal-form
:::

The proof reads the DNF off the table, as in F1: one conjunction for each row with value 1 (@fig:bool-dnf-from-table). The CNF has one clause for each row with value 0, and that clause excludes the row.

::: figure fig:bool-dnf-from-table {fig=f2-bool-dnf-from-table width=0.8}
The table of the majority function of three variables, with value 1 when at least two variables are 1. Each row with value 1 gives a conjunction of literals, and the disjunction of the four conjunctions is a DNF for the table. Each row with value 0 gives one clause of a CNF.
:::

## Normal forms by rewriting

A table has $2^n$ rows, so the first proof is slow for a formula with many variables. A second method changes the formula step by step, and each step replaces a subformula by an equivalent one, so by @prop:plf-replacement the result is equivalent to $\varphi$.

::: algorithm alg:bool-cnf (CNF by rewriting)
1. replace each $\psi \leftrightarrow \chi$ by $(\neg \psi \vee \chi) \wedge (\psi \vee \neg \chi)$, and each $\psi \to \chi$ by $\neg \psi \vee \chi$
2. move each $\neg$ inward with $\neg(\psi \wedge \chi) \equiv \neg \psi \vee \neg \chi$, $\neg(\psi \vee \chi) \equiv \neg \psi \wedge \neg \chi$ and $\neg \neg \psi \equiv \psi$, until $\neg$ stands only in front of variables and $\bot$
3. replace $\neg \bot$ and $\bot$ by the empty CNF and the empty clause
4. distribute: replace $\psi \vee (\chi_1 \wedge \chi_2)$ by $(\psi \vee \chi_1) \wedge (\psi \vee \chi_2)$, and the mirror case, until no $\wedge$ is inside a $\vee$
:::

The program examples/F2/sat does the four steps in one recursion. The function `cnf(f, pos, vs)` returns a CNF of $f$ when `pos` is true and a CNF of $\neg f$ when it is false, so step 2 happens on the way down. Step 4 is the function `product`. It turns the disjunction of two CNFs into one CNF, whose clauses are the unions $C \cup D$ of a clause $C$ of the first and a clause $D$ of the second.

```go file=examples/F2/sat/cnf.go region=cnf
switch f.Kind {
case formula.Var:
    return CNF{{vs.Lit(f.Name, !pos)}}
case formula.Bot:
    if pos {
        return CNF{{}} // the empty clause: value 0
    }
    return CNF{} // no clause: value 1
case formula.Not:
    return cnf(f.A, !pos, vs)
}
A := func(p bool) CNF { return cnf(f.A, p, vs) } // A(true) is a CNF of A, A(false) of ¬A
B := func(p bool) CNF { return cnf(f.B, p, vs) }
switch {
case f.Kind == formula.And && pos: // A ∧ B
    return append(A(true), B(true)...)
case f.Kind == formula.And: // ¬A ∨ ¬B
    return product(A(false), B(false))
case f.Kind == formula.Or && pos: // A ∨ B
    return product(A(true), B(true))
case f.Kind == formula.Or: // ¬A ∧ ¬B
    return append(A(false), B(false)...)
case f.Kind == formula.Imp && pos: // ¬A ∨ B
    return product(A(false), B(true))
case f.Kind == formula.Imp: // A ∧ ¬B
    return append(A(true), B(false)...)
case pos: // (¬A ∨ B) ∧ (A ∨ ¬B)
    return append(product(A(false), B(true)), product(A(true), B(false))...)
}
// ¬(A ↔ B) is (A ∨ B) ∧ (¬A ∨ ¬B)
return append(product(A(true), B(true)), product(A(false), B(false))...)
```

## The cost of distribution

Step 4 can multiply the size. The product of a CNF with $a$ clauses and a CNF with $b$ clauses has $ab$ clauses. The next proposition shows that no other method does better on some formulas.

::: proposition prop:bool-cnf-blowup (CNF can be exponentially long)
Let $\varphi_n = (p_1 \wedge q_1) \vee \dots \vee (p_n \wedge q_n)$, a DNF with $2n$ literals. Each CNF equivalent to $\varphi_n$ has at least $2^n$ clauses.
:::

::: proof
Let $\psi$ be a CNF equivalent to $\varphi_n$. For each choice $x = (x_1, \dots, x_n)$ with $x_i \in \{p_i, q_i\}$, let $v_x$ give 0 to $x_1, \dots, x_n$ and 1 to the other $n$ variables. Then $v_x$ makes each $p_i \wedge q_i$ false, so $\overline{v_x}(\psi) = 0$, and some clause $C_x$ of $\psi$ has value 0 under $v_x$.

We claim that $C_x$ contains the literal $x_i$ for each $i$. If not, let $w$ be $v_x$ with $x_i$ changed to 1. Then $w$ makes $p_i \wedge q_i$ true, so $w$ satisfies $\psi$ and $C_x$. But $w$ and $v_x$ differ only at $x_i$, and $C_x$ contains neither $x_i$ (by the assumption) nor $\neg x_i$ (it has the value 1 under $v_x$). So $C_x$ has the same value 0 under $w$, a contradiction. Also $C_x$ contains no literal $y$ with $v_x(y) = 1$, since $C_x$ is false under $v_x$. So the variables that occur in $C_x$ as positive literals are exactly $x_1, \dots, x_n$. Different choices $x$ give different clauses $C_x$, and there are $2^n$ choices.
:::

The method of `product` gives exactly $2^n$ clauses for $\varphi_n$, so the bound is sharp. @fig:bool-cnf-blowup compares the two sizes. The CNF is the form that the satisfiability algorithms of @sec:bool-sat and @sec:bool-dpll need, and @sec:bool-sat shows how to avoid the blow-up if we ask for less than equivalence.

::: figure fig:bool-cnf-blowup {fig=f2-bool-cnf-blowup width=0.5}
The size of $\varphi_n = (p_1 \wedge q_1) \vee \dots \vee (p_n \wedge q_n)$ against the number of clauses of its shortest CNF, for $n$ from 1 to 10, on a logarithmic scale. The formula has $2n$ literals, and the CNF has $2^n$ clauses.
:::

::: check chk:bool-normal-forms
1. Which of these are in CNF, and which in DNF: $p \wedge \neg q$, $(p \vee q) \wedge \neg r$, $\neg(p \vee q)$, $(p \wedge q) \vee r$?
2. Read a DNF and a CNF of $p \leftrightarrow q$ off its table.
3. How many clauses does the function `product` give for the disjunction of a CNF with 3 clauses and a CNF with 4 clauses?
:::
