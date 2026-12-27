---
title: Provably total
---

A theory of arithmetic does not speak about functions. It speaks about numbers, and a number can be the code of a program. So the sentence "the function $f$ is total" has to become a sentence about a program for $f$. This section makes the sentence, and then it shows how much depends on the choice of the program.

## A sentence about a program

Let $e$ be the code of a register program (@def:rgm-program) with one input. Kleene's T predicate of F5 says that a number $s$ codes the whole run of the program $e$ on the input $x$, from the start to the first halting configuration. In this volume $T$ is a letter for a theory, so we write
$$ \mathrm{Run}(e, x, s) \quad \text{for the predicate } T_1(e, x, s) \text{ of @def:murec-t-predicate.} $$
$U(s)$ is the output that stands at the end of the run. Both are primitive recursive (@thm:murec-normal-form). So $\mathrm{Run}$ is a formula of $\mathsf{PRA}$ without quantifiers, by @lem:hilp-indicator, and $U$ is a function sign. The sentence
$$ \mathrm{Tot}(e) \; = \; \forall x \, \exists s \; \mathrm{Run}(e, x, s) $$ {#eq:ptot-tot}
says that the program $e$ stops for each input.

::: definition def:ptot-provably-total (Provably total function) {lean="none: Mathlib has no theory PRA"}
Let $T$ be a theory that contains $\mathsf{PRA}$ (@def:hilp-contains-pra). A function $f \colon \mathbb{N} \to \mathbb{N}$ is a **provably total function** of $T$, or *provably total* in $T$, if there is a program $e$ such that

1. $e$ computes $f$: on each input $x$ it stops with the output $f(x)$;
2. $T \vdash \mathrm{Tot}(\bar{e})$, where a formula of $\mathsf{PRA}$ stands for its translation into $T$.
:::

The two parts have different characters. Part 1 is a fact about the machine. It holds or it does not hold, whatever $T$ says. Part 2 is a fact about proofs in $T$. A program with both properties is a *provably total program* for $f$. For a function with $k$ arguments use $T_k$ in the same way, or code the arguments into one number.

::: pitfall pit:ptot-program (The function or the program?)
"$\mathsf{PA}$ does not prove that $f$ is total" can mean two things. It can mean that $\mathsf{PA}$ has no proof of $\mathrm{Tot}(\bar{e})$ for the program $e$ that one has in mind. Then another program for the same $f$ can still have a proof. Or it can mean that no program for $f$ has a proof. Only the second one says that $f$ is not provably total. We will prove statements of both kinds, so look each time at what is claimed.
:::

## Programs that search

Most programs of this chapter do the same thing. They look at $y = 0, 1, 2, \dots$ until some condition $R(x, y)$ holds, and then they print a value. What does $\mathsf{PRA}$ know about such a program?

::: lemma lem:ptot-search (Search programs) {lean="none: Mathlib has no theory PRA"}
Let $R(x, y)$ be a formula of $\mathsf{PRA}$ without quantifiers and $u(x, y)$ a function sign. There are a program $e$ and a function sign $r$ such that $\mathsf{PRA}$ proves

1. $R(x, y) \rightarrow \mathrm{Run}(\bar{e}, x, r(x, y))$;
2. $\mathrm{Run}(\bar{e}, x, s) \rightarrow \exists y \le s \, \bigl( R(x, y) \wedge U(s) = u(x, y) \bigr)$.

So $\mathsf{PRA} \vdash \exists s \, \mathrm{Run}(\bar{e}, x, s) \leftrightarrow \exists y \, R(x, y)$.
:::

::: proof
*One function sign.* First we show that each function sign $f$ has a program $P_f$ and a function sign $r_f$ such that $\mathsf{PRA}$ proves
$$ \mathrm{Run}(\bar{P}_f, x, r_f(x)) \wedge U(r_f(x)) = f(x) . $$
We follow the definition of $f$. For an initial function the program has a fixed number of instructions without a loop, up to a loop that copies a register. For a composition, run the programs for the parts one after another. The code of the whole run is computed from the codes of the parts. For a recursion the program has a loop, and in round $y$ it computes $h(x, y + 1)$ from $h(x, y)$. The code of the run up to round $y$ is defined by primitive recursion on $y$. In each case $\mathsf{PRA}$ has to check that each configuration comes from the one before by the right instruction. This is an induction on the place in the run, for a formula without quantifiers.

*The search.* The program $e$ has a counter $y$. It begins with $y = 0$ and runs the program for the function $\chi_R$ of @lem:hilp-indicator. If the output is 0, it adds 1 to the counter and repeats this. If the output is 1, it runs the program for $u$ on $x, y$ and stops.

1. Suppose $R(x, y)$. The least $y_0 \le y$ with $R(x, y_0)$ is a primitive recursive function of $x$ and $y$. The run of $e$ is made of $y_0 + 1$ tests and one run for $u$, so its code $r(x, y)$ is primitive recursive too.
2. A program has only one run from a given input: if $s$ and $s'$ code two runs, their members at the place $i$ are equal, by induction on $i$. Suppose $\mathrm{Run}(\bar{e}, x, s)$. The run ends, so it has reached the program for $u$. Let $y$ be the content of the counter at this time. The test before it had the output 1. By the first part of the proof and the uniqueness this gives $R(x, y)$, and in the same way $U(s) = u(x, y)$. The number $y$ occurs in a configuration that $s$ codes, so $y \le s$.
:::

For $R(x, y)$ take the formula $y = y$ and for $u$ a function sign with $u(x, y) = f(x)$. Then the search stops at $y = 0$, and $\mathsf{PRA}$ proves that $e$ is total. So *each primitive recursive function is provably total in $\mathsf{PRA}$*, and in each theory that contains $\mathsf{PRA}$.

The lemma has a second use. Suppose that $T$ proves $\forall x \, \exists y \, R(x, y)$. Then the program that searches for the least $y$ with $R(x, y)$ is provably total in $T$. So to show that $f$ is provably total we may forget machines. We need a condition $R(x, y)$ without quantifiers such that $f(x)$ can be read from the first $y$ with $R(x, y)$, and a proof in $T$ that such a $y$ exists.

::: example ex:ptot-three-programs (Three programs that look for a contradiction)
Let $\mathrm{Contr}(p)$ be the formula $\mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner 0 = 1 \urcorner)$. It says that $p$ codes a proof of $0 = 1$ in $\mathsf{PA}$, and a program can test it.

- *Program A* tests all $p \le x$ and then prints 0. It is provably total in $\mathsf{PRA}$. The tests cost time, and they do not change the output.
- *Program B* waits. It tests $p = 0, 1, 2, \dots$, and when it finds a $p$ with $\mathrm{Contr}(p)$, it prints 0. If $\mathsf{PA}$ is consistent, it stops for no input. So it computes no total function.
- *Program C* tests all $p \le x$. If it finds no $p$ with $\mathrm{Contr}(p)$, it prints 0. If it finds one, it runs for ever.

If $\mathsf{PA}$ is consistent, then program C computes the function that is 0 everywhere, as program A does. Does $\mathsf{PA}$ prove that C stops for each input? To be sure that C stops for $x$ one has to know that no $p \le x$ is a proof of $0 = 1$. For all $x$ together this is $\mathrm{Con}_{\mathsf{PA}}$.
:::

## The same function, another program

Program C works for each function and for each theory.

::: proposition prop:ptot-other-program (A program that the theory does not trust) {lean="none: Mathlib has no arithmetization of proofs"}
Let $T$ be a consistent theory that contains $\mathsf{PRA}$, with a c.e. set of axioms. For each total computable function $f$ there is a program $e'$ that computes $f$ such that $T$ does not prove $\mathrm{Tot}(\bar{e}')$.
:::

::: proof
Let $e$ be a program for $f$, and let $\mathrm{Contr}_T(p)$ be the formula of $\mathsf{PRA}$ that says "$p$ codes a proof of a contradiction in $T$". It is made from a primitive recursive list of the axioms, as in @thm:hilp-second. Let
$$ R(x, s) \; = \; \mathrm{Run}(\bar{e}, x, s) \wedge \neg \exists p \le x \; \mathrm{Contr}_T(p) . $$
A bounded quantifier over a primitive recursive condition gives a primitive recursive condition, so this is a formula without quantifiers for $\mathsf{PRA}$. Let $e'$ be the program of @lem:ptot-search for $R$ and $u(x, s) = U(s)$.

$T$ is consistent, so $\mathrm{Contr}_T(p)$ is false for each $p$. Hence $R(x, s)$ is true if and only if $\mathrm{Run}(e, x, s)$ is, and $e'$ computes $f$.

Suppose that $T$ proves $\mathrm{Tot}(\bar{e}')$. By part 2 of the lemma, $T$ proves $\forall x \, \exists s \, R(x, s)$. So $T$ proves $\forall x \, \neg \exists p \le x \, \mathrm{Contr}_T(p)$, and with $x = p$ this gives $\forall p \, \neg \mathrm{Contr}_T(p)$. This is $\mathrm{Con}_T$, and by @thm:hilp-second $T$ does not prove it.
:::

So "provably total" is a property that a function gets from its best program. It is not enough to look at one program and to see that $T$ fails with it.

## A function that no program saves

Is there a total computable function such that $T$ fails with all its programs? If the theory tells the truth about programs, there is one, and we find it on a diagonal.

::: theorem thm:ptot-diagonal (A total function that is not provably total) {lean="none: Mathlib has no theory PRA"}
Let $T$ be a theory that contains $\mathsf{PRA}$, with a c.e. set of axioms. Suppose that for each program $e$ with $T \vdash \mathrm{Tot}(\bar{e})$ the sentence $\mathrm{Tot}(\bar{e})$ is true. Then there is a total computable function that is not provably total in $T$.
:::

::: proof
The theorems of $T$ are c.e., since the axioms are. So the set of all $e$ with $T \vdash \mathrm{Tot}(\bar{e})$ is c.e., and it is not empty, because it contains a program for the function 0. Hence there is a computable list $e_0, e_1, e_2, \dots$ of exactly these programs. Put
$$ d(n) \; = \; \text{the output of } e_n \text{ on the input } n , \text{ plus } 1 . $$ {#eq:ptot-diagonal}
The function $d$ is computable: compute $e_n$, run it on $n$, and add 1. It is total, since each $e_n$ stops for each input by the hypothesis.

Suppose that $d$ is provably total in $T$. Then it has a program $e$ with $T \vdash \mathrm{Tot}(\bar{e})$. This program is in the list, say $e = e_n$. On the input $n$ it has the output $d(n)$, and by @eq:ptot-diagonal it has the output $d(n) - 1$. This is a contradiction.
:::

@fig:ptot-diagonal shows the argument.

::: figure fig:ptot-diagonal {fig=f13-ptot-diagonal width=0.9}
A table with one row for each program that $T$ proves to be total, here with programs for $0$, $n + 1$, $2n$, $n^2$ and $2^n$ in the first rows. The function $d$ takes the numbers on the diagonal and adds 1. So it differs from the row number $n$ at the argument $n$.
:::

For $T = \mathsf{PA}$ the hypothesis holds, because all axioms of $\mathsf{PA}$ are true in $\mathbb{N}$, and so are all theorems. We used less than this: only the theorems of the form $\mathrm{Tot}(\bar{e})$ have to be true. But this much is needed.

::: example ex:ptot-unsound (A theory that proves too much)
Let $T$ be $\mathsf{PA}$ with the axiom $\neg \mathrm{Con}_{\mathsf{PA}}$. By @thm:hilp-second it is consistent, if $\mathsf{PA}$ is. Its new axiom is false. $T$ proves that program B of @ex:ptot-three-programs stops for each input, and this is false too.

Now let $f$ be *any* total computable function, with a program $e$. The following program does two things at the same time: it runs $e$ on $x$, and it looks for a $p$ with $\mathrm{Contr}(p)$. As soon as the run ends, it prints the output of $e$. As soon as it finds a $p$, it prints 0. No $p$ exists, so it computes $f$. But $T$ believes that there is a $p$, and so $T$ proves that the program stops for each input. Hence all total computable functions are provably total in $T$. The conclusion of @thm:ptot-diagonal is false for this theory, although it is consistent and has a c.e. set of axioms.
:::

The diagonal function $d$ of the theorem depends on the order in which we list the proofs of $T$. It tells us nothing about the boundary between what $\mathsf{PA}$ can prove and what it cannot. The rest of the chapter draws this boundary with functions that have a short definition.

::: check chk:ptot-definition

1. Which part of @def:ptot-provably-total fails for program B, and which one for program C of @ex:ptot-three-programs, if $T = \mathsf{PA}$?
2. Let $e$ be a program that stops for each input. Why does $\mathsf{PRA}$ prove $\exists s \, \mathrm{Run}(\bar{e}, \bar{n}, s)$ for each number $n$? Why does this not give $\mathrm{Tot}(\bar{e})$?
3. Where does the proof of @thm:ptot-diagonal use that the set of axioms of $T$ is c.e.?
4. The function $d$ of @eq:ptot-diagonal is total and computable, and "compute $e_n$, run it on $n$, add 1" is a program for it. Why is it not in the list?
:::
