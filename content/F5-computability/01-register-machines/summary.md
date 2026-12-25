---
title: Summary
---

- An algorithm is a finite list of instructions that acts on finite data in discrete steps, each fixed by the instructions and the data (@sec:rgm-algorithms). Hilbert's decision problem asked for an algorithm that decides validity in first-order logic. To prove that none exists, one needs an exact definition of all algorithms.
- A register machine has registers $R_0, R_1, \dots$ holding natural numbers, and a program is a numbered list of the instructions $\mathrm{inc}(r)$, $\mathrm{dec}(r, k)$ and $\mathrm{halt}$ (@def:rgm-machine, @def:rgm-program, @fig:rgm-instructions). A configuration $(\ell; r_0, r_1, \dots)$ fixes the next one, and the trace of a run lists its configurations (@def:rgm-configuration, @alg:rgm-run). Add halts after $3x + 3y + 2$ steps with $x + y$ (@prop:rgm-add, @fig:rgm-opening). A run that repeats a configuration never halts (@fig:rgm-never-halts).
- A partial function $f \colon A \rightharpoonup B$ is defined on a subset of $A$; $f(a) \downarrow$ and $f(a) \uparrow$ say that it is defined or not, and $\simeq$ is Kleene's equality (@def:rgm-partial-function). A program computes $f$ when it halts on $x$ exactly when $f(x) \downarrow$, with $f(x)$ in $R_0$, and $f$ is computable when some program computes it (@def:rgm-computable). Mult takes $x(7y + 3) + 1$ steps (@prop:rgm-mult, @fig:rgm-flowchart), and Div computes the quotient and remainder, and never halts when $y = 0$ (@prop:rgm-div, @fig:rgm-division).
- The macros goto, clear, copy and call expand into plain instructions with fresh registers, and the expansion keeps the runs (@alg:rgm-expand, @prop:rgm-macro, @fig:rgm-macro). So the computable functions are closed under composition.
- The pairing $\pi(m, n) = T(m + n) + n$ and its components are computable (@alg:rgm-pair, @thm:rgm-pairing-computable, @fig:rgm-pairing). Iterated pairing codes the finite sequences bijectively, with computable length and entries (@thm:rgm-sequence-coding, @fig:rgm-prime-powers), and bijective base $b$ codes strings (@prop:rgm-strings). So numbers are all the data a program needs.
- A set is decidable when its indicator function is computable (@def:rgm-decidable). The even numbers, the primes and the tautologies of propositional logic are decidable, and the decidable sets are closed under complement, union and intersection (@thm:rgm-decidable-closure).
- Every number is the number of exactly one program $P_e$ (@prop:rgm-numbering). There are countably many computable functions and uncountably many functions $\mathbb{N} \to \{ 0, 1 \}$, and the diagonal function $d$ is total and not computable (@thm:rgm-uncomputable-exists, @fig:rgm-counting).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \rightharpoonup B$ | a partial function from one set to another | @sec:rgm-computable |
| $f(a) \downarrow$ | is defined, said of the value of a partial function | @sec:rgm-computable |
| $f(a) \uparrow$ | is undefined, said of the value of a partial function | @sec:rgm-computable |
| $x \simeq y$ | Kleene equality, both sides undefined or both defined and equal | @sec:rgm-computable |
| $\varphi_e$ | the partial function computed by the program with the number $e$ | @sec:rgm-counting |
