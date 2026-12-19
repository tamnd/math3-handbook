---
title: The satisfiability problem
---

We now turn from structure to computation. Many questions of logic become one question: is a given set of clauses satisfiable? By @prop:plf-consequence-unsat, $\Gamma \models \varphi$ exactly when $\Gamma \cup \{\neg \varphi\}$ is unsatisfiable, and a formula is a tautology exactly when its negation is unsatisfiable.

::: definition def:bool-sat (The satisfiability problem)
The **satisfiability problem**, or SAT, asks: given a finite set $S$ of clauses, is there a truth assignment that satisfies each clause of $S$?
:::

::: lean def:bool-sat
:::

The truth table answers it in time of order $2^n \ell$, for $n$ variables and total length $\ell$. No algorithm is known that answers it in time bounded by a polynomial in $\ell$. This section treats a class of inputs with a fast algorithm, and a way to reduce each formula to SAT without the blow-up of @prop:bool-cnf-blowup.

## Horn formulas

::: definition def:bool-horn (Horn formula)
A **Horn formula** is a CNF in which each clause has at most one positive literal.
:::

::: lean def:bool-horn
:::

A Horn clause reads as a rule. The clause $\neg p_1 \vee \dots \vee \neg p_k \vee q$ is equivalent to $p_1 \wedge \dots \wedge p_k \to q$: if all of $p_1, \dots, p_k$ hold, then $q$ holds. With $k = 0$ it is the fact $q$. A clause with no positive literal, $\neg p_1 \vee \dots \vee \neg p_k$, says that $p_1, \dots, p_k$ do not all hold; call it a goal. The algorithm marks the variables that each satisfying assignment must make true.

::: algorithm alg:bool-horn (Marking algorithm)
1. mark the variable of each fact
2. while some rule $p_1 \wedge \dots \wedge p_k \to q$ has $p_1, \dots, p_k$ marked and $q$ not marked: mark $q$
3. if some goal has all its variables marked: return "unsatisfiable"
4. otherwise: return the assignment that gives 1 to the marked variables and 0 to the others
:::

::: theorem thm:bool-horn-sat (Horn satisfiability)
@alg:bool-horn is correct. If $H$ is satisfiable, the assignment $v_M$ that it returns satisfies $H$, and each assignment that satisfies $H$ gives 1 to each variable that $v_M$ makes true. With a counter for each clause, the algorithm runs in time linear in the length of $H$.
:::

::: proof
Let $w$ satisfy $H$. We show by induction along the order of marking that $w$ gives 1 to each marked variable. A variable $q$ is marked by a rule whose other variables were marked before; $w$ gives them 1, and $w$ satisfies the rule, so $w(q) = 1$. Hence if a goal has all its variables marked, $w$ does not satisfy it, and $H$ has no satisfying assignment.

Suppose no goal has all its variables marked. A goal then has an unmarked variable $p$, and $\neg p$ has the value 1 under $v_M$. A rule with head $q$ is satisfied if $q$ is marked. If $q$ is not marked, some $p_i$ is not marked, since otherwise step 2 would mark $q$; then $\neg p_i$ has the value 1. So $v_M$ satisfies $H$.

For the time, keep for each clause the number of its negative literals whose variable is not marked, and for each variable the list of the clauses in which it occurs negatively. Marking a variable decreases these counters, and a rule fires when its counter reaches 0. Each literal is handled once.
:::

@fig:bool-horn-marking runs the algorithm on five clauses. The program examples/F2/sat/horn.go implements it with the counters of the proof.

::: figure fig:bool-horn-marking {fig=f2-bool-horn-marking width=0.9}
The marking algorithm on the Horn formula with the clauses $p$, $p \to q$, $p \wedge q \to r$, $r \wedge s \to t$ and the goal $\neg t$. Step 1 marks $p$, and step 2 marks $q$ and then $r$. The rule for $t$ never fires, since $s$ is not marked. The goal is satisfied, and the answer is $p = q = r = 1$, $s = t = 0$.
:::

## The Tseitin transformation

To decide if a formula $\varphi$ is satisfiable, we can put it in CNF, but by @prop:bool-cnf-blowup the CNF can be exponentially long. The way out is to ask for less than equivalence. Give a new variable $x_\psi$ to each subformula $\psi$ of $\varphi$ that is not a variable, and write $x_p = p$ for a variable $p$. For each such $\psi$, write clauses that say $x_\psi \leftrightarrow \psi$ in terms of the new variables of its parts. For example, for $\psi = \alpha \wedge \beta$, the formula $x_\psi \leftrightarrow (x_\alpha \wedge x_\beta)$ is equivalent to the three clauses
$$ \neg x_\psi \vee x_\alpha, \quad \neg x_\psi \vee x_\beta, \quad x_\psi \vee \neg x_\alpha \vee \neg x_\beta. $$
The **Tseitin transformation** $T(\varphi)$ of $\varphi$ is the set of all these clauses together with the clause $x_\varphi$, which says that $\varphi$ is true (@fig:bool-tseitin).

::: figure fig:bool-tseitin {fig=f2-bool-tseitin width=0.9}
The Tseitin transformation of $(p \wedge q) \vee \neg r$. Each inner node of the tree gets a new variable: $x_1$ for the root, $x_2$ for $p \wedge q$ and $x_3$ for $\neg r$. The clauses beside each node say that its variable has the value of the node. The unit clause $x_1$ asks for the root to be true. There are 9 clauses in all.
:::

::: algorithm alg:bool-tseitin (Tseitin transformation)
1. walk the formation tree of $\varphi$ from the leaves up
2. | at a variable $p$: its literal is $p$
3. | at a node $\psi$ with parts of literals $a$ (and $b$): take a new variable $x$, and add the clauses of $x \leftrightarrow \psi$ in $a$ and $b$; the literal of $\psi$ is $x$
4. add the unit clause made of the literal of the root
:::

Here is the body of the function `tseitin` of examples/F2/sat, which returns the literal of a node. The literals are integers, and `-x` is $\neg x$.

```go file=examples/F2/sat/tseitin.go region=tseitin
if f.Kind == formula.Var {
    return vs.Lit(f.Name, false)
}
x := vs.Fresh()
add := func(cs ...Clause) { *out = append(*out, cs...) }
switch f.Kind {
case formula.Bot: // x ↔ ⊥
    add(Clause{-x})
    return x
case formula.Not: // x ↔ ¬a
    a := tseitin(f.A, vs, out)
    add(Clause{-x, -a}, Clause{x, a})
    return x
}
a, b := tseitin(f.A, vs, out), tseitin(f.B, vs, out)
switch f.Kind {
case formula.And: // x ↔ (a ∧ b)
    add(Clause{-x, a}, Clause{-x, b}, Clause{x, -a, -b})
case formula.Or: // x ↔ (a ∨ b)
    add(Clause{-x, a, b}, Clause{x, -a}, Clause{x, -b})
case formula.Imp: // x ↔ (a → b)
    add(Clause{-x, -a, b}, Clause{x, a}, Clause{x, -b})
case formula.Iff: // x ↔ (a ↔ b)
    add(Clause{-x, -a, b}, Clause{-x, a, -b}, Clause{x, a, b}, Clause{x, -a, -b})
}
return x
```

::: proposition prop:bool-tseitin (Tseitin transformation)
Let $\varphi$ have $m$ nodes in its formation tree. Then $T(\varphi)$ has at most $4m + 1$ clauses of at most 3 literals each, and it is satisfiable exactly when $\varphi$ is. More precisely, each assignment that satisfies $\varphi$ extends in exactly one way to an assignment that satisfies $T(\varphi)$, and each assignment that satisfies $T(\varphi)$ satisfies $\varphi$.
:::

The proof is @exr:bool-tseitin. $T(\varphi)$ is not equivalent to $\varphi$, since it has more variables, but it is satisfiable exactly when $\varphi$ is, and that is all SAT needs. So SAT for CNFs is as hard as satisfiability for all formulas, up to a linear cost. With the same idea, each clause can be cut into clauses of 3 literals, so SAT for clauses of at most 3 literals, 3-SAT, is as hard as SAT. For clauses of at most 2 literals there is a linear algorithm (@exr:bool-2sat).

## Cook's theorem

In 1971 S. Cook proved that SAT is as hard as each problem in a wide class [@cook1971]. A problem lies in the class NP if a proposed answer, such as a satisfying assignment, can be checked in polynomial time. Cook showed that each problem in NP reduces to SAT: a program that runs in polynomial time turns each input of the problem into a CNF that is satisfiable exactly when the answer is yes. So a polynomial algorithm for SAT would give one for each problem in NP. No such algorithm is known, and the question whether one exists is the P versus NP problem. F5 defines machines and time and proves Cook's theorem.

::: check chk:bool-sat
1. Which clauses are Horn: $\neg p \vee q$, $p \vee q$, $\neg p \vee \neg q$, $r$?
2. Run the marking algorithm on $p$, $p \to q$, $q \wedge r \to s$, $\neg p \vee \neg q$.
3. Write the clauses of $x \leftrightarrow (a \vee b)$.
:::
