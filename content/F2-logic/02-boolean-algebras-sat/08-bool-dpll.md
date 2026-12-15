---
title: The DPLL algorithm
---

The truth table tries all $2^n$ assignments. A search that sets one variable at a time can stop as soon as a clause is false, and it can often deduce the value of a variable in place of a guess. This is the idea of the procedure of M. Davis and H. Putnam of 1960 [@davis1960] in the form of M. Davis, G. Logemann and D. Loveland of 1962 [@davis1962], called the **DPLL algorithm** after the four names. The solvers in use today grew from it.

## Three rules

For a set $S$ of clauses and a literal $\ell$, let $S|_\ell$ be what remains of $S$ when $\ell$ is made true: delete each clause that contains $\ell$, and delete $\overline{\ell}$ from each other clause. The variable of $\ell$ does not occur in $S|_\ell$. An assignment $w$ with $w(\ell) = 1$ satisfies $S$ exactly when it satisfies $S|_\ell$.

1. If $S$ contains the unit clause $\{\ell\}$, each assignment that satisfies $S$ makes $\ell$ true, so $S$ is satisfiable exactly when $S|_\ell$ is. Replacing $S$ by $S|_\ell$ for a unit clause $\{\ell\}$, as long as one exists, is **unit propagation**.
2. A literal $\ell$ is pure in $S$ if $\overline{\ell}$ occurs in no clause. Then $S|_\ell$ is a subset of $S$, and an assignment that satisfies $S|_\ell$ still does so when $\ell$ is made true, and then it satisfies $S$. So $S$ is satisfiable exactly when $S|_\ell$ is.
3. For each literal $\ell$, $S$ is satisfiable exactly when $S|_\ell$ or $S|_{\overline{\ell}}$ is. This is splitting.

The first two rules lose nothing and cost no search. Only the third rule guesses.

::: algorithm alg:bool-dpll (DPLL)
1. while $S$ has a unit clause $\{\ell\}$ or a pure literal $\ell$: replace $S$ by $S|_\ell$ and set $\ell$ true
2. if $S$ is empty: return "satisfiable"
3. if $S$ contains the empty clause: return "unsatisfiable"
4. choose a literal $\ell$ of $S$; if DPLL on $S|_\ell$ returns "satisfiable": return "satisfiable"
5. return the answer of DPLL on $S|_{\overline{\ell}}$
:::

::: proposition prop:bool-dpll-correct (Correctness of DPLL)
On each finite set $S$ of clauses, @alg:bool-dpll stops, and it returns "satisfiable" exactly when $S$ is satisfiable. The literals that it sets true on the way to the answer "satisfiable", with any values for the other variables, give an assignment that satisfies $S$.
:::

::: proof
By strong induction on the number $n$ of variables of $S$. Each replacement of $S$ by $S|_\ell$ removes a variable, so step 1 ends after at most $n$ rounds, and by rules 1 and 2 it does not change the answer. If the result is empty, it is satisfied by each assignment; if it contains the empty clause, no assignment satisfies it. Otherwise steps 4 and 5 call DPLL on sets with fewer variables, which give correct answers by the hypothesis, and rule 3 shows that the answer for $S$ is correct. The set of literals made true at each step satisfies the clauses deleted at that step, which gives the second claim.
:::

## A run

Take the six clauses of @fig:bool-opening:
$$ p \vee q, \quad \neg p \vee r, \quad \neg p \vee \neg r, \quad \neg q \vee s, \quad \neg q \vee \neg s \vee r, \quad q \vee \neg r \vee s. $$
There is no unit clause, and each variable occurs both positively and negatively, so no literal is pure. Split on $p$. With $p$ true, the first clause goes away and the next two become $r$ and $\neg r$. Unit propagation sets $r$ true, and $\neg r$ becomes the empty clause: this branch fails. With $p$ false, the first clause becomes the unit clause $q$, and the next two go away. Unit propagation sets $q$ true, and leaves the clauses $s$ and $\neg s \vee r$. It sets $s$ true, which leaves $r$, and then $r$ true, which leaves no clause. The answer is "satisfiable", with $p = 0$ and $q = r = s = 1$. The run makes one guess and calls DPLL 3 times.

The program examples/F2/sat follows @alg:bool-dpll. It keeps the clauses as slices of integer literals, and `v` records the values set so far; `assign(c, l, v)` computes $S|_\ell$ and sets $\ell$ true in `v`.

```go file=examples/F2/sat/dpll.go region=dpll
st.Calls++
for {
    if len(c) == 0 {
        return true // no clause is left: each clause is satisfied
    }
    l, ok := Lit(0), false
    for _, cl := range c {
        if len(cl) == 0 {
            return false // an empty clause: this branch fails
        }
        if len(cl) == 1 {
            l, ok = cl[0], true // a unit clause
        }
    }
    if !ok {
        l, ok = pure(c)
    }
    if !ok {
        break
    }
    c = assign(c, l, v) // unit propagation, or a pure literal
}
l := c[0][0] // split on a literal of the first clause
w := append([]int{}, v...)
if dpll(assign(c, l, w), w, st) {
    copy(v, w)
    return true
}
return dpll(assign(c, -l, v), v, st)
```

The tests of the package check DPLL against the truth table of examples/F2/formula on random formulas with at most 12 variables. They run it on the CNF of @alg:bool-cnf and on the Tseitin transformation, and they check the marking algorithm against DPLL on Horn formulas.

## Hard inputs

The pigeonhole principle says that $n + 1$ pigeons do not fit into $n$ holes with at most one pigeon in each hole (@cor:card-pigeonhole). As a CNF, with a variable $x_{ij}$ for "pigeon $i$ sits in hole $j$", it is the set $P_n$ of the clauses
$$ x_{i1} \vee \dots \vee x_{in} \quad (1 \leq i \leq n + 1), \qquad \neg x_{ij} \vee \neg x_{kj} \quad (1 \leq j \leq n, \ 1 \leq i < k \leq n + 1). $$
The first clauses put each pigeon in a hole, and the second keep two pigeons out of one hole. $P_n$ is unsatisfiable, and it has $n(n + 1)$ variables. On $P_n$ the program above makes $2 \cdot n! - 1$ calls for $n \leq 8$, and its time grows in the same way (@fig:bool-pigeonhole). For $n = 8$ it makes 80639 calls.

::: figure fig:bool-pigeonhole {fig=f2-bool-pigeonhole width=0.5}
The number of calls of DPLL on the pigeonhole formulas $P_n$ for $n$ from 1 to 8, on a logarithmic scale, measured with examples/F2/sat. The counts are $2 \cdot n! - 1$: 1, 3, 11, 47, 239, 1439, 10079 and 80639. The time grows from microseconds for $n \leq 2$ to 7 seconds for $n = 8$.
:::

This is not a weakness of our choice of literals. A. Haken proved in 1985 that each refutation of $P_n$ by resolution, a rule that combines two clauses, has exponentially many steps in $n$ [@haken1985]. An unsatisfiable run of DPLL can be turned into a resolution refutation of about the same size, so each DPLL run on $P_n$ takes exponential time, whatever the order of the splits.

Modern solvers add to DPLL the learning of new clauses from each failed branch, rules for the choice of the next variable, and restarts. They solve many large inputs from hardware and software checking, but the pigeonhole formulas remain hard for them.

::: check chk:bool-dpll
1. Compute $S|_p$ for $S = \{p \vee q, \ \neg p \vee r, \ \neg q \vee \neg r\}$.
2. Which literals are pure in $\{p \vee \neg q, \ \neg q \vee r, \ q \vee \neg r\}$?
3. How many clauses does $P_2$ have?
:::
