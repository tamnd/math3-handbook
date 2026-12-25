---
title: More functions than programs
---

A program is a finite list of instructions, and an instruction is given by at most two numbers. So programs can be listed, one for each natural number, while functions from $\mathbb{N}$ to $\mathbb{N}$ cannot. This section numbers the programs and draws the consequence: most functions are not computable, and a diagonal argument names one.

## Numbering the programs

Give each instruction a number:
$$ \#\mathrm{halt} = 0, \qquad \#\mathrm{inc}(r) = 2r + 1, \qquad \#\mathrm{dec}(r, k) = 2\pi(r, k) + 2. $$
Every number is the number of exactly one instruction: $0$ is halt, an odd number $2r + 1$ is $\mathrm{inc}(r)$, and an even number $c \ge 2$ is $\mathrm{dec}(\pi_1(\tfrac{c - 2}{2}), \pi_2(\tfrac{c - 2}{2}))$, since $\pi$ is a bijection. The number of the program $I_1, \dots, I_n$ is the code $\operatorname{code}(\# I_1, \dots, \# I_n)$ of @thm:rgm-sequence-coding.

::: proposition prop:rgm-numbering (Numbering of programs) {lean="none: the proof needs the sequence coding, which this library has not stated yet"}
Every natural number $e$ is the number of exactly one program, written $P_e$. The maps $e \mapsto P_e$ and $P \mapsto$ (its number) are given by algorithms.
:::

::: proof
The map from programs to numbers is the composite of two bijections: from lists of instructions to lists of numbers, by $\#$, and from lists of numbers to numbers, by $\operatorname{code}$. Both are computed by the algorithms of @sec:rgm-coding, and so are their inverses.
:::

We write $\varphi^{(k)}_e$ for the partial function $\varphi^{(k)}_{P_e}$ of $k$ arguments computed by $P_e$, and $\varphi_e$ for $\varphi^{(1)}_e$. The number $e$ is an *index* of $\varphi_e$. The first programs are short. $P_0$ is the empty program, $P_1$ is $\mathrm{halt}$, and $P_2$ is $\mathrm{inc}(0)$, which computes the constant $1$. $P_{22}$ is $\mathrm{dec}(0, 1)$, the program Loop, and $P_{24}$ is $\mathrm{dec}(1, 0), \mathrm{inc}(0)$, which computes the sign of $x$: $0$ for $x = 0$ and $1$ for $x > 0$. The functions `ProgramOf` and `ProgramCode` of the package compute the two maps.

## Most functions are not computable

::: theorem thm:rgm-uncomputable-exists (Uncomputable functions exist)
1. There are countably many computable functions $\mathbb{N} \rightharpoonup \mathbb{N}$, and uncountably many functions $\mathbb{N} \to \{ 0, 1 \}$. So some function $\mathbb{N} \to \{ 0, 1 \}$ is not computable, and some subset of $\mathbb{N}$ is not decidable.
2. The function $d \colon \mathbb{N} \to \{ 0, 1 \}$ given by
$$ d(e) = \begin{cases} 1 & \text{if } \varphi_e(e) \downarrow \text{ and } \varphi_e(e) = 0, \\ 0 & \text{otherwise} \end{cases} $$
is total and not computable. So the set $D = \{ e : \varphi_e(e) \downarrow \text{ and } \varphi_e(e) = 0 \}$, with $\chi_D = d$, is not decidable.
:::

::: proof
1. Every computable function of one argument is $\varphi_e$ for some $e$, so $e \mapsto \varphi_e$ maps $\mathbb{N}$ onto the computable functions, which are therefore countable. The functions $\mathbb{N} \to \{ 0, 1 \}$ are the indicator functions of the subsets of $\mathbb{N}$, and by @thm:cantor-diagonal there are uncountably many. A countable set cannot contain an uncountable one, so some of these functions are not computable.
2. The function $d$ is total, since each case gives a value. Let $e$ be any number. If $\varphi_e(e)$ is defined and equal to $0$, then $d(e) = 1 \neq \varphi_e(e)$. Otherwise $d(e) = 0$, while $\varphi_e(e)$ is undefined or different from $0$. In both cases $d$ and $\varphi_e$ differ at $e$, so $d \neq \varphi_e$. Since $e$ was any number, $d$ is not computable.
:::

::: lean thm:rgm-uncomputable-exists
:::

The proof of part 2 is Cantor's diagonal argument of F1, run on the list $\varphi_0, \varphi_1, \varphi_2, \dots$ of the computable functions. @fig:rgm-counting shows its first rows. The value $d(e)$ is read off the diagonal cell of row $e$ and changed, so that $d$ differs from row $e$ in column $e$.

::: figure fig:rgm-counting {fig=f5-rgm-counting width=1.0}
The programs $P_e$ for $e = 0, \dots, 9$, $22$ and $24$, with their outputs on the inputs $0$ to $3$ and on $e$ itself; an arrow up means that the run never halts. The diagonal function $d$ gives $1$ where $\varphi_e(e) = 0$ and $0$ elsewhere, so $d$ differs from the function of row $e$ at the input $e$, the shaded cell.
:::

Why can a program not compute $d$ by running $P_e$ on $e$? It can start the run, and if the run halts it can read off the answer. If the run does not halt, the program waits for ever and never answers $0$. To compute $d$ one would need to know in advance whether the run halts. Chapter 6 proves that no program knows this: the set of the $e$ for which $P_e$ halts on $e$ is not decidable either. The figure could decide its twelve rows because each run that does not halt there repeats a configuration, which the program of the figure detects. @sec:rgm-computable showed that this test does not work for every run.

Part 1 says more than part 2: the computable functions are a countable part of an uncountable set, so in the sense of cardinality almost no function is computable. But part 1 names no function, and part 2 does. The functions that mathematicians meet, such as the sums, products and primes of this chapter, are computable because they were defined by rules. Chapters 6 and 7 find uncomputable functions among natural questions, such as whether a program halts, or whether two programs compute the same function.

::: check chk:rgm-counting
1. Which instructions have the numbers $3$, $4$ and $8$?
2. What are $P_3$ and $P_4$? Which functions of one argument do they compute?
3. Why does the proof of part 2 not show that the function $e \mapsto \varphi_e(e) + 1$ is uncomputable? Where is that function undefined?
:::
