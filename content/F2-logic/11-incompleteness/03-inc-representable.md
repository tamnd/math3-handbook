---
title: Representable functions
---

@sec:inc-beta showed that functions defined by recursion have graphs that formulas define in $\mathfrak{N}$. For the incompleteness theorems we need more: the axioms of a theory, not only the structure $\mathfrak{N}$, must prove the values of the function. We use the weak theory $\mathsf{Q}$, so that the results hold for each theory that contains it.

::: definition def:inc-representable (Representable function and set)
1. A formula $\varphi(x_1, \dots, x_k, y)$ **represents** a function $f : \mathbb{N}^k \to \mathbb{N}$ in $\mathsf{Q}$ when for all $n_1, \dots, n_k \in \mathbb{N}$,
$$ \mathsf{Q} \vdash \forall y \, \bigl( \varphi(\bar{n}_1, \dots, \bar{n}_k, y) \leftrightarrow y = \overline{f(n_1, \dots, n_k)} \bigr) . $$
A **representable function** is a function that some formula represents in $\mathsf{Q}$.
2. A formula $\varphi(x_1, \dots, x_k)$ represents a set $R \subseteq \mathbb{N}^k$ in $\mathsf{Q}$ when for all $n_1, \dots, n_k$: if $(n_1, \dots, n_k) \in R$, then $\mathsf{Q} \vdash \varphi(\bar{n}_1, \dots, \bar{n}_k)$, and otherwise $\mathsf{Q} \vdash \neg \varphi(\bar{n}_1, \dots, \bar{n}_k)$.
:::

A formula that represents $f$ also defines the graph of $f$ in $\mathfrak{N}$, because $\mathfrak{N} \models \mathsf{Q}$. The converse fails in general: a formula can define the graph in $\mathfrak{N}$ while $\mathsf{Q}$ proves nothing about it. Representation asks for proofs, one for each input.

::: example ex:inc-representable (Representable functions and sets)
1. The formula $x_1 + x_2 = y$ represents addition. By part 1 of @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} + \bar{m} = \overline{n + m}$, and then the rules for equality give $\mathsf{Q} \vdash \forall y \, (\bar{n} + \bar{m} = y \leftrightarrow y = \overline{n + m})$. Multiplication is represented in the same way.
2. Each set that a bounded formula defines in $\mathfrak{N}$ is represented by that formula, by @prop:pa-delta-zero-absolute. So the even numbers, the primes and the graph of $\beta$ are representable sets.
3. The formula $y = x_1$ represents the identity function, and $y = \bar{7}$ represents the constant function with the value $7$.
:::

In the second example the formula is bounded, so a finite search decides each instance, and the proof in $\mathsf{Q}$ follows this search. A program that computes a function also carries out a search, but its loops need not have bounds known in advance. Still, its computation on a given input is a finite object, a sequence of steps. The $\beta$ function codes this sequence, and its existence is a true $\Sigma_1$ sentence, which $\mathsf{Q}$ proves. This is the idea of the next theorem. Its proof needs an exact definition of a program, and F5 Computability gives both.

::: proposition prop:inc-representability (Representability theorem, stated)
1. Each function $f : \mathbb{N}^k \to \mathbb{N}$ that a program computes is representable in $\mathsf{Q}$.
2. Each set $R \subseteq \mathbb{N}^k$ such that a program decides membership in $R$ is representable in $\mathsf{Q}$.
:::

Here "a program computes $f$" means that a program stops on each input $(n_1, \dots, n_k)$ with the output $f(n_1, \dots, n_k)$. Any programming language with numbers of any size will do, for example Go. F5 shows that the usual exact definitions give the same class of functions, the *computable functions*. A set is *decidable* when a program decides membership in it, and *listable* when a program prints exactly its elements.

## The functions of coding are computable

Two functions of @sec:inc-numbering are needed below. They are computable, so @prop:inc-representability applies to them.

1. The *numeral function* $\mathrm{num}(n) = \ulcorner \bar{n} \urcorner$. The numeral $\bar{n}$ is the official string $S S \cdots S \, 0$ with $n$ copies of $S$, so $\mathrm{num}(n) = \langle 13, \dots, 13, 12 \rangle$, with $n$ entries $13$.
2. The *diagonal function* $\mathrm{diag}$. For the Gödel number $m$ of a formula $\chi(x)$, with $x = v_0$, let $\mathrm{diag}(m) = \ulcorner \chi(\bar{m}) \urcorner$, the number of the formula that results when the numeral of $m$ is put in place of the free occurrences of $x$. For other $m$, let $\mathrm{diag}(m) = 0$.

A program computes $\mathrm{diag}$: decode $m$ with @alg:inc-decode, replace the free occurrences of $v_0$ by the numeral $\bar{m}$, and encode the result with @alg:inc-encode. No variable of $\bar{m}$ can be captured, since $\bar{m}$ is closed. By part 1 of @prop:inc-representability, a formula $\mathrm{Diag}(x, y)$ represents $\mathrm{diag}$ in $\mathsf{Q}$.

The relation of @prop:inc-derivation-check is decidable too, for each theory $T$ whose set of axioms is decidable. By part 2 of @prop:inc-representability, a formula represents it. @sec:inc-statements uses this formula.

::: check chk:inc-representable
1. Show that the formula $x_1 \cdot x_1 = y$ represents the function $n \mapsto n^2$ in $\mathsf{Q}$.
2. Compute $\mathrm{num}(2)$, and the Gödel number of the formula $\neg (x = 0)$. Which formula has the number $\mathrm{diag}(\ulcorner \neg (x = 0) \urcorner)$?
3. A formula $\varphi(x)$ defines a set $R$ in $\mathfrak{N}$, and $\mathsf{Q} \vdash \varphi(\bar{n})$ for each $n \in R$. Does $\varphi$ represent $R$ in $\mathsf{Q}$?
:::
