---
title: A proof with one error
---

A $3$-CNF formula has a million clauses, and nobody can satisfy it. A stranger claims the contrary and writes down an assignment. It may violate one clause only. You choose ten clauses by independent uniform draws and read the bits of their variables. The chance that you see the bad clause is
$$ 1 - \bigl( 1 - 10^{-6} \bigr)^{10} = 0.00000999995\ldots , $$ {#eq:pcpg-one-error}
about one in a hundred thousand. For a chance of $\frac12$ you need $693\,147$ draws. So this proof must be read almost completely.

Suppose now that the formula has another property: it is satisfiable, or else *each* assignment violates at least one clause in a thousand. Then $693$ draws find an error with probability more than $\frac12$. This number does not depend on the length of the formula. The left and the right part of @fig:pcpg-spread show the two situations.

So we ask for a change of the formula. A machine shall compute from $\varphi$ in polynomial time a formula $\varphi'$ such that:

1. if $\varphi$ is satisfiable, then $\varphi'$ is satisfiable;
2. if $\varphi$ is not satisfiable, then each assignment violates a fixed part of the clauses of $\varphi'$.

The usual reductions between $\mathrm{NP}$-complete problems do not do this. The formula in the proof of @thm:ckl-cook-levin describes the run of a machine, and a run with one wrong step is a proof with one error. Repeating clauses does not help either, since the part of the bad clauses stays the same. Each error must reach many places.

The plan is to double the part of the errors again and again. From one in a million to one in a thousand it takes ten doublings, since $2^9 < 1000 < 2^{10} = 1024$.

::: check chk:pcpg-opening
1. How many independent draws are needed to see an error with probability at least $\frac12$, if each assignment violates at least one clause in a hundred?
2. Every clause of $\varphi$ is written a hundred times. How do the number and the part of the violated clauses change?
3. A formula with $m$ clauses is not satisfiable. Which part of its clauses does each assignment violate at least?
:::
