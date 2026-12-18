---
title: Summary
---

- The initial functions are $\operatorname{zero}$, $\operatorname{succ}$ and the projections $\operatorname{proj}^k_i$. Composition by itself gives only constants and the functions $x_i + c$ (@def:prec-initial, @sec:prec-initial).
- Primitive recursion defines $h(x, 0) = f(x)$ and $h(x, y + 1) = g(x, y, h(x, y))$, a loop that runs $y$ times (@def:prec-primitive-recursion, @eq:prec-schema, @fig:prec-schema). The primitive recursive functions are those that a term built by composition and recursion denotes (@def:prec-primitive-recursive, @fig:prec-tree). They include addition, multiplication, powers, the factorial and truncated subtraction (@prop:prec-arithmetic), and they are total and computable (@alg:prec-eval, @thm:prec-computable).
- The primitive recursive predicates are closed under the connectives, bounded quantifiers, definition by cases and bounded minimization (@def:prec-bounded-minimization, @thm:prec-closure, @fig:prec-bounded). The primes, $p_n$, the exponents and the codes of sequences of Chapter 1 are primitive recursive (@prop:prec-nth-prime, @prop:prec-coding).
- LOOP programs, in which the count of passes of each loop is fixed on entry, compute exactly the primitive recursive functions (@def:prec-loop-program, @alg:prec-loop, @thm:prec-loop, @fig:prec-loop). The depth of the loops bounds the growth.
- Simultaneous recursion and course-of-values recursion, which uses all earlier values, stay in the class (@prop:prec-course-of-values).
- The Ackermann-Péter function $A$ is defined by a nested recursion (@def:prec-ackermann). Its rows are $n + 1$, $n + 2$, $2n + 3$, $2^{n + 3} - 3$ and towers (@fig:prec-growth). A program with a stack computes it (@alg:prec-ackermann, @prop:prec-ackermann-computable, @fig:prec-ackermann-stack). Every primitive recursive function is below some row (@prop:prec-ackermann-monotone, @thm:prec-ackermann-dominates, @fig:prec-domination), so $n \mapsto A(n, n)$ is total and computable but not primitive recursive (@thm:prec-ackermann-not-pr).
- Numbering the terms and changing the diagonal gives a second such function (@thm:prec-diagonal, @fig:prec-diagonal). No computable list of total functions contains every total computable function, which leads to the partial functions of Chapter 4.

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{zero}$, $\operatorname{succ}$ | the zero function and the successor | @sec:prec-initial |
| $\operatorname{proj}^k_i$ | the projection of $k$ arguments onto the $i$-th | @sec:prec-initial |
| $g \circ (f_1, \dots, f_l)$ | the composition of $g$ with $f_1, \dots, f_l$ | @sec:prec-initial |
| $\operatorname{Rec}(f, g)$, $\operatorname{Rec}(a, g)$ | the function given by primitive recursion from $f$ or from the number $a$, with the step $g$ | @sec:prec-recursion |
| $x \mathbin{\dot -} y$ | truncated subtraction, $x - y$ if $x \ge y$ and $0$ otherwise | @sec:prec-recursion |
| $\operatorname{sg}$, $\overline{\operatorname{sg}}$ | the sign, $0$ at $0$ and $1$ elsewhere, and $1 \mathbin{\dot -} \operatorname{sg}$ | @sec:prec-recursion |
| $\chi_P$ | the indicator function of a predicate $P$ | @sec:prec-predicates |
| $\mu y \le z \, [P(x, y)]$ | the least $y \le z$ with $P(x, y)$, or $z + 1$ if there is none | @sec:prec-predicates |
| $p_n$ | the $n$-th prime, with $p_0 = 2$ | @sec:prec-predicates |
| $\operatorname{ex}(p, x)$ | the exponent of $p$ in $x$ | @sec:prec-predicates |
| $\operatorname{cons}$, $\operatorname{hd}$, $\operatorname{tl}$ | putting a number in front of a code, and the first entry and the rest | @sec:prec-predicates |
| $\overline{h}(x, y)$ | the history, the code of $h(x, y - 1), \dots, h(x, 0)$ | @sec:prec-course-of-values |
| $A(m, n)$ | the Ackermann-Péter function | @sec:prec-ackermann |
| $[t]$ | the code of the term $t$ | @sec:prec-diagonal |
| $f_e$ | the $e$-th term of arity $1$ in the order of codes | @sec:prec-diagonal |
| $d(e)$ | the diagonal function $f_e(e) + 1$ | @sec:prec-diagonal |
