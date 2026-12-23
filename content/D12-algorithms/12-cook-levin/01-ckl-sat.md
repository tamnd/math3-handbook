---
title: Satisfiability
---

## Formulas in conjunctive normal form

A Boolean variable takes the value true or false. A literal is a variable $x_i$ or its negation $\neg x_i$. A clause is an "or" of literals, as $(x_1 \vee \neg x_2 \vee x_3)$, and a formula in conjunctive normal form, a CNF formula, is an "and" of clauses. An assignment gives each variable a value. It satisfies a clause if it makes at least one literal of the clause true. It satisfies the formula if it satisfies every clause.

::: definition def:ckl-cnf-sat (CNF-SAT)
**CNF-SAT** is the decision problem: given a formula $\varphi$ in conjunctive normal form, is there an assignment that satisfies $\varphi$? A formula with such an assignment is satisfiable.
:::

::: lean def:ckl-cnf-sat
:::

The size of $\varphi$ is the number of its literals, counted in all clauses. It is within a factor $O(\log n)$ of the number of bits of the code, where $n$ is the number of variables. The empty clause has no literal to make true, so no assignment satisfies it. The empty formula has no clause, and every assignment satisfies it.

::: example ex:ckl-running (A formula with three clauses)
The running example of the chapter is the formula $\varphi = C_1 \wedge C_2 \wedge C_3$ with
$$
C_1 = (x_1 \vee \neg x_2 \vee x_3), \quad C_2 = (\neg x_1 \vee x_2 \vee x_3), \quad C_3 = (\neg x_1 \vee \neg x_2 \vee \neg x_3).
$$
The assignment $x_1 = x_2 = 1$, $x_3 = 0$ satisfies it: $x_1$ is true in $C_1$, $x_2$ in $C_2$, and $\neg x_3$ in $C_3$. The assignment $x_1 = 1$, $x_2 = x_3 = 0$ does not, since every literal of $C_2$ is false.
:::

Every Boolean function of $n$ variables has a CNF formula: take one clause for each assignment where the function is false, with the literals that this assignment makes false. This formula can have $2^n$ clauses. Small formulas still state many conditions, and this is why satisfiability is a useful first problem.

::: proposition prop:ckl-sat-in-np (CNF-SAT is in NP) {lean="none: the proof needs a verifier for CNF formulas as a machine with several stacks, and it is long"}
CNF-SAT is in NP.
:::

::: proof
The certificate is an assignment, a string of $n$ bits, and $n$ is at most the size of $\varphi$. The verifier reads the clauses one by one and looks up the value of each literal. This is $O(|\varphi|)$ lookups, so the time is polynomial. If $\varphi$ is satisfiable, a satisfying assignment is a certificate. If it is not, no string of $n$ bits passes the test.
:::

In Go a literal is a number: $2i$ stands for $x_i$ and $2i + 1$ for $\neg x_i$, with the variables numbered from 0. This is the code of the function `TwoSAT` of Chapter 6. The method `Eval` is the verifier of the proof.

```go file=examples/D12/sat/sat.go region=cnf-type
// CNF is a formula in conjunctive normal form over the variables 0, ..., N-1.
// Each clause is a list of literals, and the formula is the conjunction of its clauses.
type CNF struct {
    N       int
    Clauses [][]int
}

// Pos and Neg return the two literals of the variable i.
func Pos(i int) int { return 2 * i }
func Neg(i int) int { return 2*i + 1 }

// Eval reports whether the assignment x makes every clause of f true.
func (f CNF) Eval(x []bool) bool {
    for _, c := range f.Clauses {
        ok := false
        for _, l := range c {
            if x[l>>1] != (l&1 == 1) { // the literal 2i is true when x[i] is true
                ok = true
                break
            }
        }
        if !ok {
            return false
        }
    }
    return true
}
```

## Two algorithms

The direct algorithm tries all $2^n$ assignments and tests each one in $O(|\varphi|)$ steps, so its time is $O(2^n |\varphi|)$.

```go file=examples/D12/sat/sat.go region=brute-sat
x := make([]bool, f.N)
for mask := 0; mask < 1<<f.N; mask++ {
    for i := range x {
        x[i] = mask>>i&1 == 1
    }
    if f.Eval(x) {
        return x, true
    }
}
return nil, false
```

Backtracking does better on most formulas. It gives values to the variables one at a time, and stops on a branch as soon as one clause has all its literals false. It also uses a forced choice: when every literal of a clause but one is false, the last one must be true. This rule is unit propagation. The method is due to M. Davis and H. Putnam [@davis1960] and, in the form with backtracking, to M. Davis, G. Logemann and D. Loveland [@davis1962], and it is called DPLL after the four authors.

::: algorithm alg:ckl-dpll (Backtracking with unit propagation)
Input: a CNF formula $\varphi$ and a partial assignment $a$.

1. repeat until no clause changes: if a clause has all its literals false under $a$, return false; if all literals but one are false and that one is free, set it true in $a$
2. if all variables have values: return true
3. choose a free variable $x$
4. for $v$ in 1, 0: if the call on $\varphi$ and $a$ with $x = v$ returns true, return true
5. undo the values set in this call and return false
:::

The function `DPLL` of the package follows these steps. It keeps a trail of the variables that it sets, so that step 5 undoes them in order.

On the running example, the call sets $x_1 = 1$. No clause is forced yet. Then it sets $x_2 = 1$, and $C_3$ has one free literal left, so unit propagation sets $x_3 = 0$. All variables have values and no clause is false, so the call returns true after two choices.

In the worst case the algorithm still explores a tree with $2^n$ leaves. The tests compare `DPLL` with `BruteSAT` on thousands of random formulas, and they always agree. No known algorithm decides every formula in time $O(c^n)$ for some $c < 2$ when the clauses can be long. The next section explains why no algorithm in polynomial time is expected.

::: check chk:ckl-sat
1. Is $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (x_1 \vee \neg x_2) \wedge (\neg x_1 \vee \neg x_2)$ satisfiable?
2. Write a CNF formula that is true exactly when at most one of $x_1, x_2, x_3$ is true.
3. Run @alg:ckl-dpll on $(x_1 \vee x_2) \wedge (\neg x_1) \wedge (\neg x_2 \vee x_3)$ by hand.
:::
