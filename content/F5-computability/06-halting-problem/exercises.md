---
title: Exercises
---

::: exercise exr:halt-index-short {level=1}
Find the number of the program $\mathrm{dec}(1, 3), \mathrm{inc}(0)$ and the function of one argument that it computes. Then find the program $P_{100}$ and its function.
:::

::: exercise exr:halt-first-partial {level=1}
Using @fig:halt-numbering, show that $\varphi_e$ is total for every $e < 20$. Which is the least $e$ with $W_e \ne \mathbb{N}$?
:::

::: exercise exr:halt-successor {level=1}
Write two different programs that compute $x \mapsto x + 1$. Why does the padding lemma give infinitely many more?
:::

::: exercise exr:halt-universal-loop {level=2}
Follow the interpreter of @alg:halt-universal on $P_{22} = \mathrm{dec}(0, 1)$ and the input $0$. Give the first three rows $(L, C, G)$ of its trace, and say why it never halts.
:::

::: exercise exr:halt-zero-input {level=2}
Prove that $\{ e : \varphi_e(0) \downarrow \}$ is not decidable. Use the s-m-n theorem to build from $e$ a program that ignores its input and runs $P_e$ on $e$.
:::

::: exercise exr:halt-total-set {level=2}
Use the function $g(a) = s^1_1(e, a)$ of @sec:halt-smn to prove again that $\{ e : \varphi_e \text{ total} \}$ is not decidable.
:::

::: exercise exr:halt-k-range {level=2}
Show that $K$ is the range of a total computable function. Use @alg:halt-dovetail and the fact that $K$ is infinite.
:::

::: exercise exr:halt-s-blank {level=3}
1. Show that if $S$ were computable, it would be decidable whether a Turing machine in the form of @def:turm-busy-beaver halts on the blank tape.
2. Show that this problem is not decidable: from $e$, build a Turing machine that halts on the blank tape exactly when $P_e$ halts on $e$, using @thm:turm-equivalence and @thm:halt-smn.
:::

::: exercise exr:halt-two-values {level=3}
Let $\psi(e) = 1$ if $\varphi_e(e) = 0$, let $\psi(e) = 0$ if $\varphi_e(e)$ is defined and not $0$, and let $\psi(e)$ be undefined otherwise. Prove that $\psi$ is partial computable and has no total computable extension. So even a function with values in $\{ 0, 1 \}$ can have none.
:::

::: exercise exr:halt-smn-length {level=3}
Show that $s^m_n(e, a)$ is injective in $a$ for fixed $e$, $m$ and $n$, and that $s^m_n(e, a) > e$. Conclude again that every computable function has infinitely many indices.
:::

::: exercise exr:halt-turing1937 {level=4 source=turing1937}
Section 8 of Turing's paper proves that no machine decides whether a machine is *circle-free*, that is, whether it prints infinitely many digits. Read the argument. Explain why it uses circle-free machines and not machines that halt, and how the diagonal machine there corresponds to $D$ in @thm:halt-halting.
:::

::: exercise exr:halt-rado1962 {level=4 source=rado1962}
Radó's paper proves that $\Sigma$ is not computable. Give a short proof of this fact alone. Suppose that $\Sigma$ is computable, take a machine with $C$ states that computes $x \mapsto \Sigma(2x) + 1$, put $\mathrm{Wr}_x$ of @thm:halt-busy-beaver in front of it, and use $\Sigma(n + 1) > \Sigma(n)$ (@chk:turm-busy-beaver) for a suitable $x$.
:::

::: exercise exr:halt-compute {level=2 compute=true}
Use the Go package `examples/F5/univ`, with `go test ./F5/univ` from `examples`, or your own program.

1. Run `Universal` on the number of Mult of Chapter 1 for $x, y \le 3$, and compare the outputs and the numbers of rounds with the steps of a direct run.
2. Run `Dovetail` on $P_{56}$ for $20$ stages. Which inputs are listed, and at which stages?
3. Build $s^1_1(e_{\mathrm{Mult}}, 3)$ with `Smn` and check that it computes $3y$ for $y \le 10$.
:::

::: exercise exr:halt-lean {level=2 lean=true}
In Lean with Mathlib, prove `¬ComputablePred fun c => (Nat.Partrec.Code.eval c 0).Dom` from `ComputablePred.halting_problem`. Then read the statements of `ComputablePred.halting_problem_re` and `Nat.Partrec.Code.eval_part`, and say which results of this chapter they match.
:::
