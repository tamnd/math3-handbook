---
title: Exercises
---

::: exercise exr:pnp-successor {level=1}
Find the average number of steps of Succ over the $2^n$ words of length $n \ge 1$, and compare it with $t_{\mathrm{Succ}}(n)$.
:::

::: exercise exr:pnp-polynomial {level=1}
Show that $\mathrm{TIME}(t_1) \subseteq \mathrm{TIME}(t_2)$ when $t_1 = O(t_2)$, and that P is closed under union, intersection and complement.
:::

::: exercise exr:pnp-bh {level=1}
Is $\langle \mathrm{Pal} \rangle \# 0110 \# 1^{10}$ in $\mathrm{BH}$? Is it in $\mathrm{BH}$ with $1^{16}$ in place of $1^{10}$?
:::

::: exercise exr:pnp-pal-two-tapes {level=2}
Write the table of a machine with two tapes that works as Pal2 of @sec:turm-variants, and show that it takes $3n + 4$ steps on every word of length $n$.
:::

::: exercise exr:pnp-simulation {level=2}
Evaluate the bound @eq:turm-square-bound for Pal2 on $0^{64}$, with $t = 3n + 4$ and $k = 2$, and compare it with the $26\,467$ steps of the simulation.
:::

::: exercise exr:pnp-np-sigma {level=2}
Show that NP is closed under union and intersection, and that $A \in \mathrm{NP}$ when $A \le_{\mathrm{p}} B$ and $B \in \mathrm{NP}$.
:::

::: exercise exr:pnp-two-step {level=2}
Count the clauses of the tableau of Parity with $u = 1$, $m = 0$ and $T = 2$ by @eq:pnp-tableau-count. Is the formula satisfiable?
:::

::: exercise exr:pnp-unit-add {level=2}
Let $P$ be a register program without $\mathrm{mul}$ that runs with unit cost $U$ on inputs of binary length $n$. Show that its logarithmic cost is at most $U(1 + 3(n + U))$.
:::

::: exercise exr:pnp-bh-exp {level=2}
Show that $\mathrm{BH}_2$ is decided in time $2^{O(m)}$, where $m$ is the length of the input.
:::

::: exercise exr:pnp-multitape-general {level=3}
Show that the one-tape machine of @thm:turm-multitape takes at most $(4k + 23) t^2$ steps before the clean-up when $1 \le n \le t$. What happens when $t < n$?
:::

::: exercise exr:pnp-register-div {level=3}
Add the instruction $\mathrm{div}(i, j, k)$, which sets $R_i = \lfloor R_j / R_k \rfloor$ for $R_k > 0$. Extend part 1 of @thm:pnp-register-cost with schoolbook division.
:::

::: exercise exr:pnp-two-way-tableau {level=3}
Write the bounded tableau for a machine with a two-way tape directly, with the cells $-T, \dots, T$. How many clauses does it have?
:::

::: exercise exr:pnp-conp {level=3}
Show that $\mathrm{NP} = \mathrm{coNP}$ if some NP-complete set is in coNP.
:::

::: exercise exr:pnp-bh-np-complete {level=3}
Let $\mathrm{BH}_N$ be the set of the words $\langle M \rangle \# x \# 1^t$ such that $M$ halts on $x \# y$ within $t$ steps for some $y$ with $|y| = t$. Show that $\mathrm{BH}_N$ is NP-complete.
:::

::: exercise exr:pnp-cook1971 {level=4 source=cook1971}
Cook showed that the formulas in disjunctive normal form that are tautologies are complete for coNP. Prove this from @thm:ckl-cook-levin.
:::

::: exercise exr:pnp-baker1975 {level=4 source=baker1975}
Carry out the construction of $B$ in @sec:pnp-relativize. Make precise which words the machines query, and show that $L_B \notin \mathrm{P}^B$.
:::

::: exercise exr:pnp-compute {level=2 compute=true}
Use the Go package `examples/F5/time`.

1. Build the tableau of Parity for each word of length $4$ with $T = 5$, and solve it. How many are satisfiable?
2. Print the number of clauses of Parity with $m = 4$ free cells for $T = 5, \dots, 10$, and compare with @eq:pnp-tableau-count. What does $N / (T + 1)^2$ tend to?
:::

::: exercise exr:pnp-lean {level=2 lean=true}
Mathlib has machines with several stacks and the predicate `Turing.TM2ComputableInPolyTime`. Show that the identity on `Bool` is computable in polynomial time with `Turing.idComputableInPolyTime`, and that its time bound is the constant polynomial $1$.
:::
