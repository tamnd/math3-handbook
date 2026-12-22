---
title: Summary
---

- Minimization $\mu y \, [\, f(x, y) = 0 \,]$ is the least $y$ with $f(x, y) = 0$, provided every earlier value is defined. It is undefined when no such $y$ exists and when the search meets an undefined value first (@def:murec-minimization, @fig:murec-search). A search that skipped undefined values would decide the halting problem.
- The partial recursive functions are built from the initial functions by composition, primitive recursion and minimization, with the domains of @prop:murec-composition-partial (@def:murec-partial-recursive). The total ones are the total recursive functions, a class larger than the primitive recursive functions, since it contains the Ackermann-Péter function (@def:murec-total-recursive). Inverses of increasing functions and searches for counterexamples are examples (@prop:murec-inverse, @eq:murec-goldbach). An evaluator with a budget of calls returns the value or "undefined so far", and no budget tells the two apart (@alg:murec-eval).
- A compiler turns each term into a register program: composition into calls, recursion into a counted loop, minimization into a loop that tests for $0$ (@alg:murec-compile, @thm:murec-recursive-computable, @fig:murec-compile). The programs are correct and long.
- Configurations and runs of register programs are coded by numbers (@eq:murec-config-code, @fig:murec-coding). A step is primitive recursive (@lem:murec-set, @thm:murec-step-primitive), and so is Kleene's predicate $T_k(e, x, s)$, "$s$ is the halting run of $P_e$ on $x$", with the output function $U$ (@def:murec-t-predicate, @alg:murec-t-predicate, @fig:murec-t-predicate).
- Kleene's normal form: $\varphi^{(k)}_e(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$, so every computable function is partial recursive, and one search suffices (@thm:murec-normal-form, @fig:murec-normal-form, @prop:murec-one-mu).
- Register machines, Turing machines and partial recursive functions compute the same partial functions (@thm:murec-equivalence, @fig:murec-opening). Codes carry the result to strings, integers and lists (@prop:murec-strings).
- The Church-Turing thesis says that these are the functions that an algorithm computes (@def:murec-church-turing). It rests on the agreement of the models, on Turing's analysis and on Gandy's principles (@fig:murec-thesis, @fig:murec-gandy). It says nothing about physics or speed, and the volume uses it as a promise that someone can write a program.
- Mathlib has the same theory: `Nat.rfind`, `Nat.Partrec`, the codes `Nat.Partrec.Code` with `eval`, and the evaluator with a budget `evaln`, which is primitive recursive (@fig:murec-code-tree).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu y \, [\, f(x, y) = 0 \,]$ | the least $y$ with $f(x, y) = 0$ and $f(x, z)$ defined for every $z < y$, undefined if there is none | @sec:murec-minimization |
| $\operatorname{Mu}(f)$ | the term for the minimization of $f$ | @sec:murec-partial |
| $\ulcorner c \urcorner$ | the code of a configuration $c$ of a register program | @sec:murec-from-machines |
| $\operatorname{set}(z, i, a)$ | the code $z$ with its $i$-th entry replaced by $a$ | @sec:murec-from-machines |
| $\operatorname{rep}(v, n)$ | the code of $n$ copies of $v$ | @sec:murec-from-machines |
| $\operatorname{init}_k(e, x)$ | the code of the first configuration of the run of the program $e$ on $x$ | @sec:murec-from-machines |
| $\operatorname{step}(e, c)$ | the code of the configuration after the one with the code $c$ | @sec:murec-from-machines |
| $\operatorname{Halt}(e, c)$ | the configuration with the code $c$ is halting | @sec:murec-from-machines |
| $T_k(e, x, s)$ | Kleene's T predicate: $s$ codes the halting run of the program $e$ on the $k$ arguments $x$ | @sec:murec-from-machines |
| $U(s)$ | the output function, the content of $R_0$ in the last configuration coded in $s$ | @sec:murec-from-machines |
| $\zeta(n)$ | the code of the integer $n$, $2n$ for $n \ge 0$ and $-2n - 1$ for $n < 0$ | @sec:murec-equivalence |
