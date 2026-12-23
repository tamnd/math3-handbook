---
title: Exercises
---

::: exercise exr:prec-pred {level=1}
1. Show that $\operatorname{pred}$ is not a composition of initial functions only. (Use what @sec:prec-initial says about such compositions.)
2. Evaluate the term $\operatorname{pred} = \operatorname{Rec}(0, \operatorname{proj}^2_1)$ at $3$ by unfolding the recursion, and count the calls in the sense of @alg:prec-eval.
:::

::: exercise exr:prec-ackermann-hand {level=1}
Compute $A(1, 3)$ and $A(2, 2)$ from @eq:prec-ackermann, writing each use of an equation. Check the results against $A(1, n) = n + 2$ and $A(2, n) = 2n + 3$.
:::

::: exercise exr:prec-loop-monus {level=1}
Write LOOP programs for $\operatorname{sg}(x)$, of depth $1$, and for $x \mathbin{\dot -} y$, of depth $2$. Run the second on $5, 2$ and on $2, 5$.
:::

::: exercise exr:prec-divides {level=2}
Show in two ways that the predicate $x \mid y$, "$x$ divides $y$", is primitive recursive: with a bounded existential quantifier, and with $\operatorname{rem}$. Take care of $x = 0$, where $0 \mid y$ exactly when $y = 0$, and check that the two ways agree there.
:::

::: exercise exr:prec-prime-bound {level=2}
1. Prove that $p_{n + 1} \le p_0 p_1 \cdots p_n + 1$, and conclude that $p_n \le 2^{2^n}$.
2. Use part 1 to define $p_n$ by a single bounded minimization, without the recursion of @prop:prec-nth-prime. (Hint: $p_n$ is the prime with exactly $n$ primes below it.)
:::

::: exercise exr:prec-row-three {level=2}
Prove that $A(3, n) = 2^{n + 3} - 3$ for all $n$.
:::

::: exercise exr:prec-ackermann-rows {level=2}
Let $2 \uparrow\uparrow k$ be the tower of $k$ twos, $2 \uparrow\uparrow 1 = 2$ and $2 \uparrow\uparrow (k + 1) = 2^{2 \uparrow\uparrow k}$.

1. Prove that $A(4, n) = 2 \uparrow\uparrow (n + 3) - 3$.
2. How many decimal digits has $A(4, 2)$?
:::

::: exercise exr:prec-fibonacci {level=2}
Define the Fibonacci numbers by course-of-values recursion: give the step $g$ of @eq:prec-course-of-values, and compute $\overline{F}(4)$ as a list. Compare with the pair $a, b$ of @sec:prec-course-of-values: which of the two definitions carries more information from one step to the next?
:::

::: exercise exr:prec-rows-pr {level=2}
1. Prove that for each fixed $m$ the row $n \mapsto A(m, n)$ is primitive recursive, by induction on $m$ with @eq:prec-ackermann-iterate.
2. The proof gives a term $t_m$ for each row. Why does this not show that $A$ is primitive recursive?
:::

::: exercise exr:prec-ackermann-steps {level=2}
Let $N(m, n)$ be the number of steps of @alg:prec-ackermann, with the recursion of @sec:prec-ackermann. Prove that $N(1, n) = 2n + 2$ and $N(2, n) = 2n^2 + 7n + 5$, and check the second against the table there.
:::

::: exercise exr:prec-diagonal-max {level=2}
Let $f_0, f_1, \dots$ be the list of @thm:prec-diagonal and $D(x) = \max_{e \le x} f_e(x) + 1$.

1. Show that $D$ is total and computable, and that for every unary primitive recursive $f$ there is an $e$ with $D(x) > f(x)$ for all $x \ge e$.
2. Conclude that $D$ is not primitive recursive. Which of the two proofs of this chapter, by growth or by the diagonal, does this argument resemble?
:::

::: exercise exr:prec-loop-depth-one {level=3}
Prove that for every LOOP program $P$ of depth at most $1$ there is a constant $c$ such that the function $f$ that $P$ computes satisfies $f(x) \le c\,(\max x + 1)$ for all $x$. (Show that every register stays below such a bound during the run.) Conclude that no program of depth $1$ computes $x \cdot y$.
:::

::: exercise exr:prec-loop-while {level=3}
1. Add to LOOP programs the instructions $R_i \leftarrow R_i \mathbin{\dot -} 1$ and $\mathrm{IF}\ R_i = 0\ \mathrm{THEN}\ Q\ \mathrm{END}$. Show that the new programs compute no more functions, by turning each new instruction into a LOOP program.
2. Add instead the instruction $\mathrm{WHILE}\ R_i \ne 0\ \mathrm{DO}\ Q\ \mathrm{END}$, which runs $Q$ as long as $R_i \ne 0$, reading $R_i$ again before each pass. Show that some program with one WHILE computes $A$, and that some program with a WHILE does not halt.
:::

::: exercise exr:prec-ackermann-graph {level=3}
The *graph* of $A$ is the predicate $A(m, n) = v$ of $m, n, v$. Prove that it is primitive recursive, although $A$ is not.

1. For a stack $a_1, \dots, a_j, b$ of @alg:prec-ackermann, with $b$ on top, let its *value* be $A(a_1, A(a_2, \dots A(a_j, b) \dots))$. Show that a step does not change the value, and that the value is at least $b + j$.
2. Conclude that in the run on $m, n$ with $A(m, n) = v$, every stack has at most $v + 1$ numbers, each at most $\max(m, v)$, and that the run takes at most $K(m, v) = (v + 1)^2 (m + 1)^{v}$ steps.
3. Show that the function that runs $t$ steps of @alg:prec-ackermann on a coded stack is primitive recursive, and finish the proof.
4. Why does this not let you compute $A(m, n)$ by a bounded search for $v$?
:::

::: exercise exr:prec-ackermann1928 {level=4 source=ackermann1928}
Read Ackermann's paper [@ackermann1928]. His function $\varphi(a, b, n)$ has three arguments: $\varphi(a, b, 0) = a + b$, and each level $n + 1$ iterates the level $n$.

1. Write his equations, and check that the levels $n = 1$ and $n = 2$ are $a \cdot b$ and $a^b$. What is the level $n = 3$?
2. Find the place where he proves that $\varphi$ cannot be defined by the recursions of this chapter, and compare the plan of his proof with that of @thm:prec-ackermann-dominates.
:::

::: exercise exr:prec-peter1935 {level=4 source=peter1935}
Read Péter's paper [@peter1935] and Robinson's [@robinson1948].

1. Péter's function of two arguments is not exactly the $A$ of @def:prec-ackermann. Which simplifications did Robinson make?
2. Péter also leaves the class by a diagonal argument, besides the argument by growth. Compare her diagonal argument with @thm:prec-diagonal.
:::

::: exercise exr:prec-compute {level=2 compute=true}
Use the Go package `examples/F5/prec`, with `go test ./F5/prec` from `examples`, or your own program.

1. For $m \le 3$ and $n \le 6$, check that `AckStack` returns $A(m, n)$ in $N(m, n)$ steps, and that for $m \ge 1$ the highest stack holds $A(m, n)$ numbers. What is the height for $m = 0$?
2. Run `AckStack(4, 1, nil)` and time it. Show that a step raises the largest number on the stack by at most $1$, and conclude that the run on $4, 2$ takes at least $2^{65\,536} - 7$ steps.
3. Evaluate $\operatorname{mult}(3, 4)$ and $4!$ with `Eval`, and check the counts $2 + y(3x + 5)$ and $178$ of @sec:prec-recursion.
:::

::: exercise exr:prec-lean {level=2 lean=true}
Mathlib defines the Ackermann-Péter function as `ack`, with the lemmas `ack_one`, `ack_two` and `ack_three` for the first rows, and proves `exists_lt_ack_of_nat_primrec`, the form of @thm:prec-ackermann-dominates for unary functions. Prove `ack 3 2 = 29` in Lean from `ack_three`. Read the statement of `exists_lt_ack_of_nat_primrec` and compare it with @thm:prec-ackermann-dominates.
:::

::: lean exr:prec-lean
:::
