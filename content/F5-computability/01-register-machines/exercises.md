---
title: Exercises
---

::: exercise exr:rgm-add-trace {level=1}
Run the program Add of @eq:rgm-add on the input $2, 4$. Write the whole trace as a table in the form of @fig:rgm-opening, and check the number of steps against @prop:rgm-add.
:::

::: exercise exr:rgm-double {level=1}
Write a program that computes $x \mapsto 2x$. Count the steps of its run on $x$, and prove the count by induction.
:::

::: exercise exr:rgm-empty-program {level=1}
Is the empty program, with no instructions, a program in the sense of @def:rgm-program? What is its run on the input $x$, and which partial function of one argument does it compute? Name two other programs that compute the same function.
:::

::: exercise exr:rgm-monus-max-even {level=2}
Write programs that compute the following functions, and explain why each one works.

1. Truncated subtraction $x \mathbin{\dot -} y$.
2. The maximum $\max(x, y)$.
3. The indicator function of the even numbers.
:::

::: exercise exr:rgm-codes {level=2}
1. Compute the code of the sequence $(1, 0, 2)$ by powers of primes, as in @def:inc-godel-number, and by iterated pairing, as in @thm:rgm-sequence-coding.
2. Which sequences have the codes $3$, $5$ and $20$ by iterated pairing?
3. Show that the number $10$ is the code of no sequence by powers of primes.
:::

::: exercise exr:rgm-squares {level=2}
Prove that the set of perfect squares $\{ 0, 1, 4, 9, \dots \}$ is decidable. Describe a macro program that decides it, and explain why its runs halt.
:::

::: exercise exr:rgm-halts-even {level=2}
Write a program that halts on the input $x$ exactly when $x$ is even. Then write one that halts exactly when $x$ is a multiple of $3$.
:::

::: exercise exr:rgm-bounded {level=2}
Let $P$ be a program and $x$ an input.

1. Suppose that every register stays at most $B$ during the run of $P$ on $x$. Show that the run either halts or repeats a configuration, within at most $n(B + 1)^{m + 1}$ steps, where $n$ is the number of instructions and $R_0, \dots, R_m$ are the registers that the run uses.
2. Deduce that a program with no instruction $\mathrm{inc}$ halts or repeats a configuration on every input.
3. Give a program and an input on which the run neither halts nor repeats a configuration.
:::

::: exercise exr:rgm-padding {level=2}
Show that every computable function of one argument has infinitely many indices: for every $e$ there are infinitely many $e'$ with $\varphi_{e'} = \varphi_e$.
:::

::: exercise exr:rgm-pairing-proof {level=3}
Prove @thm:rgm-pairing-computable in full. Check that the macro program for $\pi$ in its proof gives $\pi(m, n)$ for every $m, n$, by an invariant for the loop of its lines 3 to 5. Then prove by induction on $z$ that UnpairFst halts on $z$ with $R_0 = \pi_1(z)$ and $R_2 = \pi_2(z)$.
:::

::: exercise exr:rgm-sequence-proof {level=3}
Prove @thm:rgm-sequence-coding in full. In part 3, write the macro program for $\operatorname{entry}(z, i)$, and prove that it halts on every input with the right value, including the inputs where $i = 0$ or $i > \operatorname{lh}(z)$.
:::

::: exercise exr:rgm-closure-proof {level=3}
Prove @thm:rgm-decidable-closure with explicit macro programs that call $P_A$ and $P_B$ and use tests with $\mathrm{dec}$ in place of arithmetic. Then show that if $A \subseteq \mathbb{N}^2$ is decidable, so is the set $\{ x : (x, y) \in A \text{ for some } y \le x \}$.
:::

::: exercise exr:rgm-nth-prime {level=3}
Let $p_1 = 2$, $p_2 = 3$, $p_3 = 5$, ... be the primes, and let $p(0) = 0$ and $p(n) = p_n$ for $n \ge 1$. Prove that $p$ is computable, with a macro program that calls a program for the indicator of the primes. Explain why your program halts on every input.
:::

::: exercise exr:rgm-search {level=3}
Let $f \colon \mathbb{N}^2 \to \mathbb{N}$ be a total computable function, and let $g(x)$ be the least $y$ with $f(x, y) = 0$, undefined when there is no such $y$. Prove that $g$ is a computable partial function. Give an $f$ for which $g$ is the empty function, and an $f$ for which $g(x) = \lfloor \sqrt{x} \rfloor$.
:::

::: exercise exr:rgm-lambek {level=4 source=lambek1961}
Lambek's paper "How to program an infinite abacus" [@lambek1961] gives a machine with counters on an abacus.

1. Read the paper and list its instructions. How do they compare with $\mathrm{inc}$, $\mathrm{dec}$ and $\mathrm{halt}$?
2. Lambek draws programs as diagrams. Draw the program Mult of @eq:rgm-mult in his notation.
3. Lambek proves that his machines compute every function in a class defined by composition, recursion and search. Which steps of his proof does @prop:rgm-macro of this chapter carry out?
:::

::: exercise exr:rgm-shepherdson {level=4 source=shepherdson1963}
Shepherdson and Sturgis define the unlimited register machine in "Computability of recursive functions" [@shepherdson1963].

1. Read their first sections. Their machine has several sets of instructions. Write each instruction of the set closest to ours as a macro over $\mathrm{inc}$, $\mathrm{dec}$ and $\mathrm{halt}$, and each of ours as a macro over theirs.
2. They show that a machine with a few kinds of instructions suffices. Compare their reduction of the instruction set with the expansion of @alg:rgm-expand.
3. Which of their results show that the register machine computes the partial recursive functions? Where does Chapter 4 of this volume prove the same?
:::

::: exercise exr:rgm-compute {level=2 compute=true}
Use the Go package `examples/F5/regm`, with `go test ./F5/regm` from `examples`, or your own simulator.

1. Run Add, Mult, Monus, Div and Rem on the inputs of the text, and check every number of steps and every value that the text states.
2. Count the steps of Mult on $x, y \le 20$ and check the formula of @prop:rgm-mult.
3. Decode the programs $P_e$ for $e = 0, \dots, 30$ with `ProgramOf`, and find the ones that compute the constant function $1$ of one argument.
:::

::: exercise exr:rgm-lean {level=2 lean=true}
Mathlib codes pairs by `Nat.pair` and `Nat.unpair`. Prove in Lean that `Nat.unpair (Nat.pair 3 5) = (3, 5)`, with the lemma `Nat.unpair_pair`, and that `Nat.pair 3 5 = 28`, with `decide`. Then prove that `Nat.pair` is a bijection, from `Nat.unpair_pair` and `Nat.pair_unpair`.
:::

::: lean exr:rgm-lean
:::
