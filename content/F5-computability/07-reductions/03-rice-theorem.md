---
title: Rice's theorem
---

The sets of @sec:rice-programs ask about the function a program computes, not about its text. Such sets have a name, and **Rice's theorem** says that none of them is decidable, apart from two trivial ones.

::: definition def:rice-index-set (Index set)
A set $A \subseteq \mathbb{N}$ is an **index set** if for all $a$ and $b$, $a \in A$ and $\varphi_a = \varphi_b$ imply $b \in A$. Equivalently, $A = \{ e : \varphi_e \in \mathcal{C} \}$ for a set $\mathcal{C}$ of partial computable functions of one argument. The index set is *trivial* if it is $\emptyset$ or $\mathbb{N}$.
:::

$\mathrm{Tot}$, $E$ and $\{ e : \varphi_e(0) \downarrow \}$ are index sets. The set of programs with at most $10$ instructions is not one: by the padding lemma (@prop:halt-padding), a program with $10$ instructions has the same function as one with $11$.

::: theorem thm:rice-rice (Rice's theorem)
An index set is decidable only if it is trivial. More precisely, if $A$ is an index set with $\emptyset \ne A \ne \mathbb{N}$, then $K \le_1 A$ or $K \le_1 \mathbb{N} \setminus A$.
:::

::: proof
Let $u$ be an index of the function defined nowhere, for example the program $\mathrm{dec}(0, 1)$, so $u = 22$. Suppose first that $u \notin A$. Since $A \neq \emptyset$, there is an $a \in A$. Let $P_c$ be the program of two inputs that, on $(x, y)$, runs $\Phi(x, x)$ and then returns $\Phi(a, y)$, and let $h(x) = s^1_1(c, x)$. For every $y$,
$$ \varphi_{h(x)}(y) \simeq \begin{cases} \varphi_a(y) & \text{if } x \in K, \\ \text{undefined} & \text{if } x \notin K. \end{cases} $$
So $\varphi_{h(x)} = \varphi_a$ if $x \in K$, and $\varphi_{h(x)} = \varphi_u$ if $x \notin K$. Since $A$ is an index set with $a \in A$ and $u \notin A$, this gives $x \in K \iff h(x) \in A$. The function $h$ is total, computable and injective, as $g$ was, so $K \le_1 A$.

If $u \in A$, then $u \notin \mathbb{N} \setminus A$. The complement is also an index set, and it is not empty since $A \neq \mathbb{N}$. The first case applied to it gives $K \le_1 \mathbb{N} \setminus A$.

In either case @prop:rice-transitive and @prop:rice-down show that $A$ is not decidable, since $K$ is not.
:::

@fig:rice-rice draws the two programs. The proof uses nothing about $A$ but one index inside and one outside, so it settles every question about the function at once. Whether $\varphi_e$ is total, is constant, has a finite domain, takes the value $7$, is a polynomial, or equals one given function: none of these can be decided from $e$.

::: figure fig:rice-rice {fig=f5-rice-rice width=0.9}
The program $P_{h(x)}$ in the proof of Rice's theorem, with $u \notin A$ and $a \in A$. It first runs $P_x$ on $x$. If that run halts, $P_{h(x)}$ goes on to compute $\varphi_a$, an element of $A$; if not, it computes nothing, as $P_u$ does. A decider for $A$ would tell the two cases apart.
:::

## What the theorem does not say

Rice's theorem speaks of index sets only. Questions about the text of a program or about its running time are often decidable. Whether $P_e$ has at most $10$ instructions, whether it uses the register $R_5$, and whether it halts on $0$ within $100$ steps are all decidable: the first two read the program, and the third runs it for $100$ steps. A tool that analyses programs can also give answers that are right when given and say "unknown" otherwise. Chapter 6 showed such tools at work (@sec:halt-practice).

The theorem also does not say that every nontrivial index set is as hard as $K$ and no harder. $\mathrm{Tot}$ is harder, as Chapter 8 shows, and Chapter 10 places such sets in a hierarchy. It also does not apply to one program at a time: for each fixed $e$, the question whether $e \in A$ has an answer, and the set $\{ e \}$ is decidable. Undecidability is a fact about a family of questions.

Mathlib proves the theorem for its codes as `ComputablePred.rice`. Its form `ComputablePred.rice₂` reads: a decidable set $C$ of codes that respects equality of the computed functions either contains every code or none. The Lean exercise @exr:rice-lean uses it.

::: check chk:rice-theorem
1. Is $\{ e : \varphi_e(3) = 3 \}$ decidable? Is $\{ e : P_e \text{ halts on } 3 \text{ within } 3 \text{ steps} \}$?
2. In the proof, what does $P_{h(x)}$ compute when $x \in K$ and $a = 0$?
3. Let $A = \{ e : W_e \text{ is finite} \}$. Which of the two cases of the proof applies?
:::
