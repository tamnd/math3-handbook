---
title: Exercises
---

::: exercise exr:turm-succ-trace {level=1}
Run the machine Succ of @eq:turm-succ on $111$ and on $1000$. Write each run as a list of configurations $u\,q\,v$, and check the number of steps against @prop:turm-binary-successor.
:::

::: exercise exr:turm-erase {level=1}
The machine Erase has the rows $q_0, 0 \mapsto \sqcup, \mathrm{R}, q_0$, $q_0, 1 \mapsto \sqcup, \mathrm{R}, q_0$ and $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, h$. Which function $\{ 0, 1 \}^* \to \{ 0, 1 \}^*$ does it compute in the sense of @def:turm-computable? How many steps does it take on a word of length $n$?
:::

::: exercise exr:turm-add-proof {level=2}
Prove that the machine Add of @fig:turm-trace, on the input $1^x \sqcup 1^y$, halts after $2x + 2y + 4$ steps with $1^{x + y}$ from the head on and every other cell blank. Treat the case $x = y = 0$, where the input is a single blank, too.
:::

::: exercise exr:turm-shift {level=2}
Write a machine over $\{ 0, 1 \}$ that shifts the word $w = a_0 \cdots a_{n - 1}$ one cell to the right. It must write a blank on cell $0$ and $a_j$ on cell $j + 1$, and halt with the head on cell $1$. Count its steps. This is the shift that @alg:turm-from-regm uses for $\mathrm{inc}$.
:::

::: exercise exr:turm-copy-count {level=2}
Prove that the machine Copy of @fig:turm-copy, on a word $w$ of length $n$, halts after $2(n + 1)^2$ steps with $w \sqcup w$ on the tape and the head on cell $0$. Count a round of the loop, which carries one symbol, and then the final walk.
:::

::: exercise exr:turm-unary-binary {level=2}
1. Write a machine that turns $1^x$ into the binary word of $x$, with $0$ for $x = 0$. One way: keep a binary counter left of the input, and for each $1$ that you erase, run Succ on the counter.
2. Write a machine that turns the binary word of $x$ back into $1^x$.
3. Conclude that a partial function on $\mathbb{N}$ is Turing computable in unary exactly when it is Turing computable in binary.
:::

::: exercise exr:turm-anbn {level=2}
Write a machine that decides the set $\{ a^n b^n : n \ge 0 \}$ over $\{ a, b \}$, with the answer $1$ or $0$ as for Pal. Prove that it is correct, and show that on $a^n b^n$ its number of steps is of the order of $n^2$. The machine AnBn of the package takes $2n^2 + 3n + 2$ steps; check this on your own machine or on the package.
:::

::: exercise exr:turm-bounded-space {level=2}
Let $M$ be a machine and $w$ a word of length $n$. Suppose that the run of $M$ on $w$ never takes the head outside the cells $-c, \dots, n + c$.

1. Show that the run either halts within $|Q| \cdot (n + 2c + 1) \cdot |\Gamma|^{n + 2c + 1}$ steps or never halts.
2. Deduce that one can decide whether a run that stays within given cells halts. Why does this not decide the halting of every run?
:::

::: exercise exr:turm-regm-input {level=2}
Take $d = 2$, with the digit $0$ for $\sqcup$ and $1$ for $1$, as in @thm:turm-regm-simulates.

1. Compute $L$ and $R$ for the start of Add on the input $2, 1$, the word $11 \sqcup 1$.
2. Carry out the first three steps of Add on $L$ and $R$ by @eq:turm-move-numbers, and check each pair on the tape of @fig:turm-trace.
:::

::: exercise exr:turm-two-tapes-copy {level=2}
Write a machine with two tapes that turns $w$ into $w \sqcup w$ on tape $1$ in $O(n)$ steps, where $n = |w|$. Bound the steps of its simulation on one tape by @eq:turm-square-bound, and compare with the $2(n + 1)^2$ steps of Copy.
:::

::: exercise exr:turm-beaver-bounds {level=2}
1. For every $n \ge 1$, write a machine with $n$ states that halts on the blank tape after $n$ steps and leaves $n$ ones. Conclude that $\Sigma(n) \ge n$ and $S(n) \ge n$.
2. Show that $S(n + 1) \ge S(n) + 1$.
:::

::: exercise exr:turm-two-symbols-proof {level=3}
Prove that every Turing computable partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is computed by a machine with the tape alphabet $\{ \sqcup, 1 \}$. Use @thm:turm-equivalence, and compile a register program as in @alg:turm-from-regm, but keep $R_i$ as the block $1^{r_i + 1}$, with a single blank between two blocks and no $\$$ or $\#$.

1. How does the machine find the end of the registers, and how does it carry out $\mathrm{inc}$ and $\mathrm{dec}$?
2. How does it set up the blocks from the input $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$, where some $x_i$ may be $0$, so that two blanks stand side by side?
:::

::: exercise exr:turm-simulates-regm-steps {level=3}
Let $P$ be a program with the registers $R_0, \dots, R_m$ whose run on $x_1, \dots, x_k$ halts after $t$ steps. Show that the tape of $M_P$ in @alg:turm-from-regm never holds more than $x_1 + \cdots + x_k + t + m + 2$ symbols other than blank, and that the steps of $M_P$ until it halts are of the order of $(t + 1)(x_1 + \cdots + x_k + t + m + 1)$.
:::

::: exercise exr:turm-minsky {level=3}
Fill in the proof of @prop:turm-two-counters.

1. Write the macro "multiply the register $A$ by $p$" with one scratch register $B$. Write the macro "if $p$ divides $A$, divide $A$ by $p$ and go on; otherwise leave $A$ unchanged and go to line $k$". Keep the remainder in the line number, not in a register.
2. Turn a program with the registers $R_0, \dots, R_m$ into a program with two registers, as in the sketch, and prove by induction on the steps that it keeps $N = 2^{r_0} 3^{r_1} \cdots p_m^{r_m}$.
3. Write the start, which turns $2^x$ into $3^x$, and the end, which turns $N$ into $2^{r_0}$.
:::

::: exercise exr:turm-turing1937 {level=4 source=turing1937}
Read Sections 1 to 3 of Turing's paper [@turing1937].

1. Turing's first machine prints $0 \sqcup 1 \sqcup 0 \sqcup 1 \cdots$ on a blank tape and never halts. Write its table in the form of @def:turm-machine, and draw the first rows of its space-time diagram.
2. Turing writes symbols only on every other cell, the "F-squares", and uses the cells between them for marks. Why? Which machine of this chapter uses marks in the same way?
3. Turing calls a machine circle-free if it prints infinitely many $0$s and $1$s, and a real number computable if a circle-free machine prints its binary digits. In this chapter a machine computes a value by halting. Show how to turn a machine of this chapter that computes the $n$th digit from $1^n$ into a circle-free machine in Turing's sense, and conversely, using that Turing never erases a digit once printed.
:::

::: exercise exr:turm-minsky1961 {level=4 source=minsky1961}
Read Minsky's paper on Post's problem of tag [@minsky1961].

1. Find the statement that two counters simulate any Turing machine, and compare its coding with that of @prop:turm-two-counters.
2. Minsky uses the result to show that the tag problem is unsolvable. State the tag problem, and say what a reduction from the halting problem must do. Chapter 7 defines such reductions.
:::

::: exercise exr:turm-compute {level=2 compute=true}
Use the Go package `examples/F5/tm`, with `go test ./F5/tm` from `examples`, or your own simulator.

1. Check the step counts of Add, stated in @sec:turm-machine, and of Succ, Copy and Pal, stated in @sec:turm-examples, on all words of length at most $10$.
2. Run `Search(n, 50)` for $n = 1, 2, 3$, and check the lower bounds of @sec:turm-busy-beaver. Run the champions and draw their space-time diagrams with `Diagram`.
3. Compile Mult with `FromRegm`, count the states and the steps on a few inputs, and compare with the steps of Mult in Chapter 1.
:::

::: exercise exr:turm-lean {level=2 lean=true}
Mathlib defines tapes as `Turing.Tape Γ`, the directions as `Turing.Dir`, and moves as `Turing.Tape.move`. Prove in Lean that moving left and then right gives back the same tape, with the lemma `Turing.Tape.move_left_right`, and that moving right and then left does too. Compare `Turing.Tape` with the tapes of @def:turm-configuration: where is the head, and where is the blank?
:::

::: lean exr:turm-lean
:::
