---
title: Programs as numbers
---

Chapter 1 gave every register program a number, and every number a program: $\#\mathrm{halt} = 0$, $\#\mathrm{inc}(r) = 2r + 1$, $\#\mathrm{dec}(r, k) = 2\pi(r, k) + 2$, and the program $I_1, \dots, I_n$ gets $\operatorname{code}(\# I_1, \dots, \# I_n)$ (@prop:rgm-numbering). This section names the parts of that numbering that the rest of the volume uses.

::: definition def:halt-index (Index, domain)
Let $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ be computable. A number $e$ with $\varphi^{(k)}_e = f$ is an **index** of $f$. The domain of $\varphi_e$ is
$$ W_e = \{ x \in \mathbb{N} : \varphi_e(x) \downarrow \}, $$
the set of inputs on which $P_e$ halts.
:::

@fig:halt-numbering lists the first twenty programs. Most of them halt at once. $P_2$ is $\mathrm{inc}(0)$ and computes the constant $1$, so $W_2 = \mathbb{N}$. Further on, $P_{22} = \mathrm{dec}(0, 1)$ loops on every input, so $W_{22} = \emptyset$. $P_{56} = \mathrm{dec}(1, 1)$ loops exactly when $x = 0$, so $W_{56} = \{ x : x \ge 1 \}$, and $P_{3566} = \mathrm{dec}(1, 0), \mathrm{dec}(0, 2)$ halts only on $0$, so $W_{3566} = \{ 0 \}$. Numbers grow fast with the length of a program: the program Add of Chapter 1 has seven instructions and a number with $99$ digits.

::: figure fig:halt-numbering {fig=f5-halt-numbering width=1.0}
The programs $P_0, \dots, P_{19}$ in the order of their numbers, with the function of one argument that each computes. A program halts when it reaches $\mathrm{halt}$ or an instruction number that is not in the program, so $\mathrm{dec}(0, 0)$ halts at once with $R_0 = 0$.
:::

Two facts about the numbering carry the chapter. The maps $e \mapsto P_e$ and $P \mapsto$ its number are computed by algorithms, the functions `ProgramOf` and `ProgramCode` of Chapter 1. And every computable function appears infinitely often in the list.

::: proposition prop:halt-padding (Padding lemma)
There is a primitive recursive function $\operatorname{pad}$ with $\varphi^{(k)}_{\operatorname{pad}(e)} = \varphi^{(k)}_e$ and $\operatorname{pad}(e) > e$ for every $e$ and $k$. So every computable function has infinitely many indices: $e < \operatorname{pad}(e) < \operatorname{pad}(\operatorname{pad}(e)) < \cdots$.
:::

::: proof
Let $\operatorname{pad}(e)$ be the number of $P_e$ followed by one $\mathrm{halt}$. If $P_e$ has $n$ instructions, the new program has $\mathrm{halt}$ as instruction $n + 1$. A run of $P_e$ stops at a $\mathrm{halt}$ or at an instruction number outside $1, \dots, n$, and in the new program each of these stops too: the number $n + 1$ now holds $\mathrm{halt}$, and the others are still outside. The steps before are the same, so the runs agree step for step. The halt does not count as a step, so even the step counts agree.

On codes, $\operatorname{pad}$ replaces the innermost $0$ of $e = 1 + \pi(a_1, 1 + \pi(a_2, \dots 1 + \pi(a_n, 0)))$ by $\operatorname{code}(0) = 1$. Since $\pi(m, n)$ increases with $n$, each level of the nesting increases, and $\operatorname{pad}(e) > e$. The function is primitive recursive by @prop:prec-coding: it decodes $e$, appends $0$ and codes again, with loops bounded by the length of $e$.
:::

Chapter 1 asked for infinitely many indices in @exr:rgm-padding; the **padding lemma** adds that a primitive recursive function produces them, and that it increases. Chapter 8 uses this form in the recursion theorem.

::: check chk:halt-indices
1. Which programs of @fig:halt-numbering compute the constant $0$, and which the constant $1$?
2. What is $W_{11}$? Compute $\operatorname{pad}(2)$.
3. Why does adding $\mathrm{halt}$ at the start of a program not give a padding?
:::
