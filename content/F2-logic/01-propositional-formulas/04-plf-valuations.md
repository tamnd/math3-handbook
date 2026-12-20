---
title: Truth assignments
---

Up to now a formula was a string with no meaning. Meaning comes in when we give each variable a truth value. Then each formula gets a truth value too, computed from the values of its parts as in the truth tables of F1. In this book the truth values are the numbers 1 for true and 0 for false, in place of the T and F of F1; the numbers make the rules short.

## Assignments and their extension

::: definition def:plf-truth-assignment (Truth assignment)
A **truth assignment** is a function $v$ from a set of propositional variables to $\{0, 1\}$. When the domain of $v$ contains $\operatorname{var}(\varphi)$, we say that $v$ is an assignment for $\varphi$.
:::

::: lean def:plf-truth-assignment
:::

The rules of the connectives are the truth tables of F1, Chapter 1, written as functions on $\{0, 1\}$:
$$ \neg a = 1 - a, \quad a \wedge b = \min(a, b), \quad a \vee b = \max(a, b), \quad (a \to b) = \max(1 - a, b), \quad (a \leftrightarrow b) = \begin{cases} 1 & a = b \\ 0 & a \neq b. \end{cases} $$ {#eq:plf-truth-functions}
For example $a \to b$ is 0 only when $a = 1$ and $b = 0$, as in F1.

::: theorem thm:plf-valuation-extension (Extension of an assignment)
Let $v$ be a truth assignment on the set of all variables. There is exactly one function $\overline{v}$ from the formulas to $\{0, 1\}$ such that $\overline{v}(p) = v(p)$ for each variable $p$, $\overline{v}(\bot) = 0$, $\overline{v}(\neg \psi) = 1 - \overline{v}(\psi)$, and $\overline{v}((\psi \circ \chi)) = \overline{v}(\psi) \circ \overline{v}(\chi)$ with the functions of @eq:plf-truth-functions.
:::

::: proof
This is @thm:plf-recursion-formulas with $X = \{0, 1\}$, $a(p) = v(p)$, $a(\bot) = 0$, $g_\neg(x) = 1 - x$, and $g_\circ$ the function of $\circ$ in @eq:plf-truth-functions.
:::

::: lean thm:plf-valuation-extension
:::

The number $\overline{v}(\varphi)$ is the *value* of $\varphi$ under $v$. When $\overline{v}(\varphi) = 1$, we say that $v$ satisfies $\varphi$. The value flows up the tree from the leaves, as @fig:plf-valuation-flow shows.

::: figure fig:plf-valuation-flow {fig=f2-plf-valuation-flow width=0.5}
The values of the nodes of the tree of $((p \wedge q) \to \neg r)$ under $p = q = r = 1$. The values move up from the leaves. The root gets $1 \to 0 = 0$.
:::

## The value depends on the variables of the formula

A truth assignment gives a value to every variable, but the value of $\varphi$ uses only the variables that occur in $\varphi$. This is why a truth table lists only those.

::: proposition prop:plf-coincidence (Coincidence)
Let $v$ and $w$ be truth assignments that agree on $\operatorname{var}(\varphi)$. Then $\overline{v}(\varphi) = \overline{w}(\varphi)$.
:::

::: proof
By induction on $\varphi$, we prove the claim for all $v$ and $w$ at once. If $\varphi$ is a variable $p$, then $p \in \operatorname{var}(\varphi)$, so $\overline{v}(p) = v(p) = w(p) = \overline{w}(p)$. If $\varphi = \bot$, both values are 0. If $\varphi = \neg \psi$, then $\operatorname{var}(\psi) = \operatorname{var}(\varphi)$, so $v$ and $w$ agree on $\operatorname{var}(\psi)$, and by the hypothesis $\overline{v}(\psi) = \overline{w}(\psi)$; so $\overline{v}(\varphi) = 1 - \overline{v}(\psi) = \overline{w}(\varphi)$. If $\varphi = (\psi \circ \chi)$, then $v$ and $w$ agree on $\operatorname{var}(\psi)$ and on $\operatorname{var}(\chi)$, since both are subsets of $\operatorname{var}(\varphi)$. The hypothesis gives equal values for $\psi$ and for $\chi$, and so for $\varphi$.
:::

::: lean prop:plf-coincidence
:::

So we may speak of the value of $\varphi$ under an assignment whose domain is any set that contains $\operatorname{var}(\varphi)$. Extend it in any way to all variables; by @prop:plf-coincidence the value does not depend on the choice.

## Computing values and tables

The definition of $\overline{v}$ is a recursion, and so is its computation.

::: algorithm alg:plf-eval (The value of a formula)
1. let $\varphi$ be a formula, given by its tree, and $v$ an assignment for $\varphi$
2. if $\varphi$ is a variable $p$: return $v(p)$
3. if $\varphi$ is $\bot$: return 0
4. if $\varphi$ is $\neg \psi$: compute $a$, the value of $\psi$, and return $1 - a$
5. if $\varphi$ is $(\psi \circ \chi)$: compute the values $a$ of $\psi$ and $b$ of $\chi$, and return $a \circ b$ by @eq:plf-truth-functions
:::

Each node of the tree is visited once, so the time is linear in the length of $\varphi$. Here is the method `Eval` of the package examples/F2/formula. The type `Assignment` maps the name of a variable to 0 or 1.

```go file=examples/F2/formula/eval.go region=eval
switch f.Kind {
case Var:
    return v[f.Name]
case Bot:
    return 0
case Not:
    return 1 - f.A.Eval(v)
}
a, b := f.A.Eval(v), f.B.Eval(v)
switch f.Kind {
case And:
    return min(a, b)
case Or:
    return max(a, b)
case Imp:
    return max(1-a, b)
}
if a == b { // Iff
    return 1
}
return 0
```

The truth table of F1 (@alg:truth-table) is now the list of the values $\overline{v}(\varphi)$ for all assignments to $\operatorname{var}(\varphi)$.

::: algorithm alg:plf-truth-table (Truth table of a formula)
1. let $p_1, \dots, p_n$ be the variables of $\varphi$ in the order of their first occurrence
2. for $r = 0, 1, \dots, 2^n - 1$
3. | for $i = 1, \dots, n$: let $v(p_i) = 0$ if bit $i$ of $r$, counted from the left among $n$ bits, is 1, and $v(p_i) = 1$ if it is 0
4. | compute $\overline{v}(\varphi)$ by @alg:plf-eval, and print the row $v(p_1), \dots, v(p_n), \overline{v}(\varphi)$
:::

The first row gives each variable the value 1, as in the tables of F1. In the Go package the loop is:

```go file=examples/F2/formula/eval.go region=table
for r := 0; r < 1<<n; r++ {
    v := Assignment{}
    row := make([]int, 0, n+1)
    for i, x := range vars {
        v[x] = 1 - (r>>(n-1-i))&1
        row = append(row, v[x])
    }
    t.Rows = append(t.Rows, append(row, f.Eval(v)))
}
```

The table has $2^n$ rows, and each row costs time linear in the length $\ell$ of $\varphi$, so the whole table costs time of order $2^n \ell$. @sec:plf-counting returns to this cost.

::: example ex:plf-table (A table read off the tree)
For $\varphi = ((p \wedge q) \to \neg r)$ the variables are $p$, $q$ and $r$, and the table is the one in @fig:plf-opening. The value is 0 exactly when $p \wedge q$ is 1 and $\neg r$ is 0, that is, when $p = q = r = 1$. So the table has a 0 in its first row and 1 in the other seven.
:::

::: check chk:plf-valuations
1. Let $v(p) = 1$, $v(q) = 0$ and $v(r) = 0$. Compute $\overline{v}(\varphi)$ for $\varphi = ((p \to q) \to (\neg p \vee r))$, node by node.
2. How many rows does the truth table of $(p_1 \wedge p_2) \vee (p_3 \to p_1)$ have?
3. Let $v(p) = 1$ and $w(p) = 0$, and let both give $q$ the value 1. Find a formula $\varphi$ with $\overline{v}(\varphi) \neq \overline{w}(\varphi)$, and one with $\overline{v}(\varphi) = \overline{w}(\varphi)$ that contains $p$.
:::
