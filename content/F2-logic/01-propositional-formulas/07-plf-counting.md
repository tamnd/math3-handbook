---
title: Counting and cost
---

A truth table of $n$ variables has $2^n$ rows. This section counts the truth functions, the formulas of a fixed shape, and the cost of the method of F1. The last count leads to the next two chapters.

## Truth functions

A *truth function* of $n$ variables is a function from $\{0, 1\}^n$ to $\{0, 1\}$. Each formula $\varphi$ with $\operatorname{var}(\varphi) \subseteq \{p_1, \dots, p_n\}$ defines one: it sends $(a_1, \dots, a_n)$ to $\overline{v}(\varphi)$, where $v(p_i) = a_i$. By @prop:plf-coincidence the values of $v$ on other variables do not matter. The truth function of $\varphi$ is its truth table read as a function, and two formulas are equivalent exactly when they define the same truth function.

::: proposition prop:plf-truth-function-count (The number of truth functions)
There are $2^{2^n}$ truth functions of $n$ variables. So the formulas in $p_1, \dots, p_n$ fall into at most $2^{2^n}$ classes of equivalent formulas.
:::

::: proof
The set $\{0, 1\}^n$ has $2^n$ elements. A function from it to $\{0, 1\}$ chooses one of 2 values at each of these $2^n$ elements, independently, so there are $2^{2^n}$ such functions. Equivalent formulas define the same function, and formulas that define the same function are equivalent; so the classes match some of the functions.
:::

::: lean prop:plf-truth-function-count
:::

For $n = 1$ there are 4 truth functions: the constants 0 and 1, the identity, and negation. They belong to $\bot$, $\neg \bot$, $p$ and $\neg p$. For $n = 2$ there are 16, among them the functions of $\wedge$, $\vee$, $\to$ and $\leftrightarrow$, and the function of "not both", which F1 met as NAND. Chapter 2 proves that every truth function is the function of some formula, so the number of classes is exactly $2^{2^n}$.

@fig:plf-truth-function-growth compares the two counts on a logarithmic scale. The number of rows grows like $2^n$, which is a straight line there. The number of truth functions grows like $2^{2^n}$, which is itself exponential on that scale: for $n = 5$ there are more than four billion truth functions, each with a table of only 32 rows.

::: figure fig:plf-truth-function-growth {fig=f2-plf-truth-function-growth width=0.5}
The number of rows $2^n$ of a truth table, and the number of truth functions $2^{2^n}$, for $n = 1, \dots, 5$, on a logarithmic scale.
:::

## Counting formulas

There are infinitely many formulas, even in one variable: $p$, $\neg p$, $\neg \neg p$, and so on. Let $T_n$ be the number of formulas built only from the variable $p$ and the connective $\wedge$, with exactly $n$ occurrences of $\wedge$. Then $T_0 = 1$, for the formula $p$, and $T_1 = 1$, for $(p \wedge p)$. For $n = 2$ there are $((p \wedge p) \wedge p)$ and $(p \wedge (p \wedge p))$, so $T_2 = 2$.

::: proposition prop:plf-catalan (A recursion for the count)
$T_0 = 1$, and for $n \geq 1$,
$$ T_n = \sum_{k=0}^{n-1} T_k \, T_{n-1-k} . $$ {#eq:plf-catalan}
:::

::: proof
A formula of this shape with $n \geq 1$ connectives is $(\psi \wedge \chi)$, where $\psi$ and $\chi$ have the same shape. If $\psi$ has $k$ connectives, then $\chi$ has $n - 1 - k$, and $k$ runs from 0 to $n - 1$. For each $k$, there are $T_k$ choices of $\psi$ and $T_{n-1-k}$ choices of $\chi$. Different choices give different formulas, by @thm:plf-unique-readability: the formula determines $\psi$ and $\chi$. So the count is the sum.
:::

::: lean prop:plf-catalan
:::

The recursion gives $1, 1, 2, 5, 14, 42, 132$ for $n = 0, \dots, 6$. These are the Catalan numbers, and the closed form is $T_n = \frac{1}{n+1} \binom{2n}{n}$ (@exr:plf-catalan). The proof used unique readability in the step "different choices give different formulas". Without it, the sum would count readings, not strings. The Catalan numbers count the ways to put parentheses into $p \wedge p \wedge \dots \wedge p$, and this is the same count, read the other way.

Take all four binary connectives and $m$ variables. Each of the $n$ connective nodes has 4 labels and each of the $n + 1$ leaves has $m$ labels. So there are $T_n \, 4^n \, m^{n+1}$ formulas with $n$ binary connectives and no $\neg$ or $\bot$. The Go test of the package examples/F2/formula counts the formulas in $p$ and $q$ built with $\neg$ and $\wedge$. It checks the count for each number of connectives against a recursion of this kind (@exr:plf-count-neg-and).

## The cost of truth tables

The truth table decides each question of this chapter. Is $\varphi$ a tautology? Is $\Gamma$ satisfiable, for a finite $\Gamma$? Does $\Gamma \models \varphi$? Each question becomes a check of all $2^n$ assignments to the $n$ variables involved, by @prop:plf-coincidence and @prop:plf-consequence-unsat. At a cost of order $2^n \ell$ for a formula of length $\ell$, this is fine for $n = 10$ and useless for $n = 100$: $2^{100}$ is more than $10^{30}$, and no computer can list so many rows.

Formulas with hundreds of variables are common. A circuit that adds two numbers of 64 bits has 128 inputs, and the claim that it adds correctly is a tautology in those variables. There are two ways forward, and the next two chapters take them.

- Search with more care. Most rows of a table are alike, and a good method rules out many rows at once. Chapter 2 develops normal forms and the DPLL algorithm, which decides satisfiability fast on many formulas that arise in practice, though in the worst case it is still exponential.
- Prove instead of checking. A proof that $\varphi$ is a tautology can be much shorter than its table. Chapter 3 defines proofs as formal objects, and Chapter 4 shows that every tautology has one.

Neither way removes the exponential cost in all cases, as far as anyone knows. Whether a program can decide satisfiability in time polynomial in the length of the formula is the P versus NP question, which is open. Chapter 2 states the problem with more care.

::: check chk:plf-counting
1. How many truth functions of 3 variables are there? How many of them take the value 1 in exactly one row?
2. Use @eq:plf-catalan to compute $T_4$, and list the five formulas counted by $T_3$.
3. A formula has 20 variables, and each evaluation of it takes one microsecond. How long does its truth table take?
:::
