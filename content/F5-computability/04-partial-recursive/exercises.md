---
title: Exercises
---

::: exercise exr:murec-total {level=1}
Is $x \mapsto \mu y \, [\, x + y = 3 \,]$ total? Give its domain and its values, and say which of the two cases of @fig:murec-search makes it undefined where it is undefined.
:::

::: exercise exr:murec-sqrt-ten {level=1}
Compute $\mu y \, [\, y^2 \ge x \,]$ at $x = 10$, writing the value of the test for each $y$ that the search tries. Compare the result with the integer square root of $10$, and say for which $x$ the two functions agree.
:::

::: exercise exr:murec-half {level=1}
Write the inverse of $x \mapsto 2x$ as a minimization, by @prop:murec-inverse. Give its domain, and use part 2 of @prop:murec-inverse to decide whether $13$ and $14$ are in the range.
:::

::: exercise exr:murec-isqrt {level=2}
Let $r(x) = \lfloor \sqrt{x} \rfloor$.

1. Show that $r(x) = \mu y \, [\, (y + 1)^2 > x \,]$, and that the search stops at some $y \le x$.
2. Conclude that $r$ is primitive recursive, with @def:prec-bounded-minimization.
3. Write $r$ as a term with one $\operatorname{Mu}$, as in @fig:murec-search, and evaluate it at $x = 10$ with the budget evaluator, or by hand.
:::

::: exercise exr:murec-finite-domain {level=2}
1. Show that $f(x) = \mu y \, [\, \operatorname{sg}(x \mathbin{\dot -} 2) + y = 0 \,]$ is partial recursive with the domain $\{0, 1, 2\}$.
2. Show that every partial function with a finite domain is partial recursive.
:::

::: exercise exr:murec-composition-domain {level=2}
Let $h(x) = \mu y \, [\, 2y = x \,]$ and $q(x) = \mu y \, [\, y^2 = x \,]$. Find the domains of $h \circ q$, $q \circ h$ and $\operatorname{zero} \circ h$, with @prop:murec-composition-partial. Is $\operatorname{zero} \circ h$ the function $\operatorname{zero}$?
:::

::: exercise exr:murec-config-code {level=2}
Write the run of the program Add of Chapter 1 on the input $0, 1$, as configurations $(\ell; r_0, r_1, r_2, r_3)$. Compute the code @eq:murec-config-code of the first configuration and of the halting one, and $U$ of the code of the run. Which configuration codes does this run share with the run of @fig:murec-t-predicate?
:::

::: exercise exr:murec-goldbach {level=2}
1. Write the predicate in the brackets of @eq:murec-goldbach with quantifiers bounded by $2n$, and conclude that it is primitive recursive.
2. Let $G(n)$ be the predicate in the brackets of @eq:murec-goldbach, and $\gamma'(x) = \mu n \, [\, n \ge x \wedge G(n) \,]$. Show that $\gamma'$ is partial recursive, that Goldbach's conjecture holds exactly when $\gamma'$ has the empty domain, and that the domain of $\gamma'$ is finite exactly when the conjecture has finitely many counterexamples.
3. Explain why this does not let a program decide whether the conjecture holds.
:::

::: exercise exr:murec-integers {level=2}
With the code $\zeta$ of @sec:murec-equivalence:

1. compute the codes of $-2$, $3$ and $-6$, and check that the product of the integers with the codes $3$ and $6$ has the code $11$;
2. write the multiplication of integers on codes as a definition by cases, and show that it is primitive recursive.
:::

::: exercise exr:murec-rule110 {level=2}
Code a row of $n$ cells $w_1 \cdots w_n \in \{0, 1\}^n$ by $\operatorname{code}(w_1, \dots, w_n)$.

1. Show that the map from the code of a row to the code of the row after one step of rule 110, with $0$ beyond the ends, is primitive recursive.
2. Show that $(z, t) \mapsto$ the code of the row after $t$ steps is primitive recursive.
3. Which part of @thm:murec-step-primitive does this exercise copy?
:::

::: exercise exr:murec-compile-registers {level=3}
1. Show that the macro program of @alg:murec-compile for $\operatorname{Mu}(f)$ does not change $R_1, \dots, R_k$, and that the one for $\operatorname{Rec}(f, g)$ changes only $R_0$ and $R_k, R_{k + 1}, R_{k + 2}$.
2. The program $\mathrm{copy}(2, 0)$, $\mathrm{halt}$ for $\operatorname{proj}^3_2$ names $R_0$ and $R_2$. Expand it by @alg:rgm-expand with the fresh registers after $R_2$ only, run it on $5, 7, 9$, and say what goes wrong. Then expand it with the fresh registers after $R_3$.
:::

::: exercise exr:murec-step-clear {level=3}
Add to the register machine the instruction $\mathrm{zero}(r)$, which sets $R_r$ to $0$ and goes to the next instruction, with the number $3r + 2$ while $\mathrm{inc}(r)$ and $\mathrm{dec}(r, j)$ get $3r + 1$ and $3\pi(r, j) + 3$. Prove the form of @thm:murec-step-primitive for this machine, and conclude that the normal form theorem holds for it.
:::

::: exercise exr:murec-graph {level=3}
With $T = T_1$ and $U$ of @def:murec-t-predicate, show:

1. $\varphi_e(x)$ is defined exactly when $\exists s \, T(e, x, s)$;
2. $\varphi_e(x) = y$ exactly when $\exists s \, [\, T(e, x, s) \wedge U(s) = y \,]$.

So the domain and the graph of a computable function are projections of primitive recursive relations. Chapter 8 names this class of sets.
:::

::: exercise exr:murec-pair-search {level=3}
Show that in @prop:murec-one-mu the function $u$ can be taken to be $\pi_1$, the first half of a pair: every partial recursive $f$ of $k$ arguments is $f(x) \simeq \pi_1(\mu z \, [\, g(x, z) = 0 \,])$ for a primitive recursive $g$. (Search for the pair of the value and the run.)
:::

::: exercise exr:murec-kleene1936 {level=4 source=kleene1936}
Read Kleene's paper on general recursive functions [@kleene1936].

1. In what form does it state the normal form theorem, and how does its predicate differ from the $T_k$ of @def:murec-t-predicate, which codes runs of register programs?
2. Kleene works with general recursive functions, defined by systems of equations, not with programs. What plays the part of a run of a program in his proof?
:::

::: exercise exr:murec-gandy1980 {level=4 source=gandy1980}
Read Gandy's paper on principles for mechanisms [@gandy1980].

1. State his four principles in your own words, and check that a cellular automaton on finite rows, as in @fig:murec-gandy, satisfies them.
2. Consider a machine whose parts may all act on each other within one step, at any distance and with no bound on their number. Which principle does it break, and why does Gandy's theorem then say nothing about what it computes?
:::

::: exercise exr:murec-compute {level=2 compute=true}
Use the Go package `examples/F5/mu`, with `go test ./F5/mu` from `examples`, or your own program.

1. Compile the terms $\operatorname{mult}$, $\dot -$ and $\lfloor \sqrt{\cdot} \rfloor$ of the package into register programs, run them on the arguments of the table in @sec:murec-to-machines, and check the values, the instructions and the steps of the table.
2. Evaluate the same terms with `Eval` and check the numbers of calls. Is the number of steps of a compiled program roughly a fixed multiple of the number of calls?
3. Find the least budget for which `Eval` returns $\lfloor \sqrt{20} \rfloor$.
:::

::: exercise exr:murec-lean {level=2 lean=true}
In Lean with Mathlib, prove `Computable (fun n : ℕ => n * n + 1)` from `Primrec.nat_mul`, `Primrec.succ`, `Primrec.id`, `Primrec.comp`, `Primrec₂.comp` and `Primrec.to_comp`. Then read the statements of `Nat.rfind_spec`, `Nat.rfind_min` and `Nat.Partrec.Code.exists_code`, and say which results of this chapter they match.
:::

::: lean exr:murec-lean
:::
