---
title: Summary
---

- Turing analysed a person who computes by rule into finitely many symbols, finitely many states of mind, a bounded view, one change at a time and bounded moves (@sec:turm-analysis, @fig:turm-machine). What remains is a machine with a finite table, a tape without end and one head.
- A Turing machine has a tape alphabet with the blank $\sqcup$, a finite set of states and a partial transition function $\delta(q, a) = (b, D, p)$ (@def:turm-machine). A configuration $u\,q\,v$ is the state, the tape and the cell under the head, and a run halts where $\delta$ is undefined (@def:turm-configuration, @alg:turm-run). A machine computes $f$ when its run on $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$ halts exactly when $f(x) \downarrow$, with $1^{f(x)}$ from the head on and the rest blank (@def:turm-computable, @fig:turm-trace).
- A space-time diagram draws a run row by row (@fig:turm-opening, @fig:turm-copy). Succ adds $1$ in binary in $2n + 2$ or $2n + 3$ steps (@eq:turm-succ, @prop:turm-binary-successor). Copy takes $2(n + 1)^2$ steps, and Pal decides the palindromes in at most $\frac{(n + 1)(n + 2)}{2} + 1$ steps (@prop:turm-palindromes, @fig:turm-state-diagram).
- A one-way tape, two symbols, and several tapes compute the same functions (@thm:turm-one-way, @prop:turm-two-symbols, @def:turm-multitape). One tape simulates $k$ tapes by tracks, at a cost of $O((n + t)^2)$ steps for $t$ steps (@alg:turm-multitape, @thm:turm-multitape, @fig:turm-multitape, @fig:turm-slowdown).
- A Turing machine runs a register program with the registers in unary on its tape. A register program runs a Turing machine with the tape as two numbers in base $d$ (@thm:turm-simulates-regm, @thm:turm-regm-simulates, @fig:turm-regm-on-tape, @fig:turm-tape-as-numbers). So Turing machines and register machines compute the same partial functions (@thm:turm-equivalence), and two registers suffice when the input and output are coded (@prop:turm-two-counters).
- $\Sigma(n)$ and $S(n)$ are the most $1$s and the most steps of a machine with $n$ states that halts on the blank tape (@def:turm-busy-beaver). A search over all $\bigl(4(n + 1)\bigr)^{2n}$ machines gives lower bounds, and $\Sigma(3) = 6$, $S(3) = 21$ (@alg:turm-busy-beaver, @fig:turm-busy-beaver). Chapter 6 proves that $\Sigma$ is not computable.

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sqcup$ | the blank symbol of a tape | @sec:turm-machine |
| $\Sigma(n)$ | the most ones that a machine with $n$ states leaves on halting | @sec:turm-busy-beaver |
| $S(n)$ | the most steps that a machine with $n$ states takes before halting | @sec:turm-busy-beaver |
