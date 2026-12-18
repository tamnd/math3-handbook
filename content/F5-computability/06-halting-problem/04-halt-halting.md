---
title: The halting problem
---

The universal program runs $P_e$ on $x$ and waits. If the run halts, it learns so after finitely many steps. If the run goes on for ever, waiting never tells. The **halting problem** asks for more: an algorithm that, given $e$ and $x$, always answers, "yes" if $P_e$ halts on $x$ and "no" if not. This section proves that there is none.

::: definition def:halt-halting-set (Halting sets)
The **halting set** is $K = \{ e \in \mathbb{N} : \varphi_e(e) \downarrow \}$, the set of programs that halt on their own number. The halting set for pairs is
$$ K_0 = \{ \pi(e, x) : \varphi_e(x) \downarrow \}. $$
:::

$K_0$ is the halting problem as stated above, coded as a set of numbers. $K$ is its diagonal, where the input is the number of the program itself. From the examples of @sec:halt-indices, $2 \in K$ and $56 \in K$, while $22 \notin K$ and $3566 \notin K$.

::: theorem thm:halt-halting (Unsolvability of the halting problem)
$K$ is not decidable.
:::

::: proof
Suppose that $K$ is decidable, so that its characteristic function $\chi_K$ is computable (@def:rgm-decidable). Let $D$ be the program that on input $e$ computes $\chi_K(e)$ and then
- if $\chi_K(e) = 1$, runs Loop, which never halts;
- if $\chi_K(e) = 0$, halts with output $0$.

$D$ is a program, so $D = P_d$ for some $d$, and $P_d$ halts on $e$ exactly when $e \notin K$. Take $e = d$: $P_d$ halts on $d$ exactly when $d \notin K$, that is, when $P_d$ does not halt on $d$. This is a contradiction, so $K$ is not decidable.
:::

@fig:halt-diagonal draws $D$ and its run on its own number. The proof is the diagonal argument of @thm:rgm-uncomputable-exists, run on the table of @fig:halt-opening: $D$ turns the diagonal of the table into its own row, with every cell changed, so its row is not in the table. What is new is that $D$ would be a program, if $K$ were decidable. So the contradiction falls on the decider and not on $D$.

::: figure fig:halt-diagonal {fig=f5-halt-diagonal width=1.0}
The program $D$ of the proof. It asks the supposed decider whether $P_e$ halts on $e$, and does the opposite: it loops on "yes" and halts on "no". Given its own number $d$, both answers of the decider are wrong.
:::

::: proposition prop:halt-pairs (The halting problem for pairs)
$K_0$ is not decidable. So no program decides, for all $e$ and $x$, whether $P_e$ halts on $x$.
:::

::: proof
$e \in K$ exactly when $\pi(e, e) \in K_0$. If $\chi_{K_0}$ were computable, so would be $\chi_K(e) = \chi_{K_0}(\pi(e, e))$, by @thm:rgm-pairing-computable and composition. This contradicts @thm:halt-halting.
:::

The proof of @prop:halt-pairs is the first reduction of the volume: a question about $K$ becomes a question about $K_0$ through a computable map, and an answer for $K_0$ would give an answer for $K$. Chapter 7 makes this into the theory of reductions.

By @thm:turm-equivalence the same holds for Turing machines. Whether a Turing machine halts on a given tape is not decidable by a Turing machine, nor by any register program, nor, by the Church-Turing thesis of Chapter 4, by any algorithm. Each fixed program has a decidable halting set in a trivial sense: $\{ x : \varphi_e(x) \downarrow \}$ is either decidable or not, and for many $e$ it is, for instance for every $e$ whose program has no backward jump. What the theorem rules out is one algorithm for all $e$. It does not say that some particular $e$ and $x$ have no answer: the run of $P_e$ on $x$ either halts or not. It says that no single method finds the answer in every case.

Mathlib proves the form for codes and the fixed input $n$: `ComputablePred.halting_problem n` states that the predicate "the code $c$ halts on $n$" is not computable.

::: check chk:halt-halting
1. Is $0 \in K$? Is $22 \in K$? Is $\pi(56, 0) \in K_0$?
2. In the proof of @thm:halt-halting, what goes wrong if $D$ halts in both cases, with outputs $1 - \chi_K(e)$?
3. Show that $\{ e : P_e \text{ halts on } 0 \}$ is decidable if $K_0$ is.
:::
