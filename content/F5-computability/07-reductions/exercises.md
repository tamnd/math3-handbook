---
title: Exercises
---

::: exercise exr:rice-index-sets {level=1}
Which of these sets are index sets: $\{ e : \varphi_e(3) = 5 \}$, $\{ e : P_e \text{ has } 10 \text{ instructions} \}$, $\{ e : W_e \text{ is finite} \}$? Which of them are decidable?
:::

::: exercise exr:rice-pcp-small {level=1}
Find a match of $\frac{1}{111}, \frac{10111}{10}, \frac{10}{0}$. Show that $\frac{ab}{aba}, \frac{ba}{b}$ has no match.
:::

::: exercise exr:rice-decidable-reduces {level=1}
Let $A$ be decidable and $\emptyset \ne B \ne \mathbb{N}$. Show that $A \le_m B$. Conclude that $A \le_m K$.
:::

::: exercise exr:rice-one-matrix {level=2}
Show that the mortality of a single $3 \times 3$ matrix $A$ is decidable: $A^k = 0$ for some $k$ exactly when $A^3 = 0$.
:::

::: exercise exr:rice-constant {level=2}
Prove that $\{ e : \varphi_e \text{ is total and constant} \}$ is not decidable twice: once with the function $g$ of @sec:rice-programs, and once with @thm:rice-rice.
:::

::: exercise exr:rice-pcp-bound {level=2}
Show that no total computable $b$ has this property: every instance of the Post correspondence problem with a match, written with $n$ letters, has a match of at most $b(n)$ dominoes.
:::

::: exercise exr:rice-semi-thue {level=2}
Show without the argument of Post that the question "is $x \Rightarrow^* y$?" for a semi-Thue system is not decidable.
:::

::: exercise exr:rice-satisfiable {level=2}
Show that no program decides whether a first-order sentence has a model, and that no program lists the sentences that have one. Use @thm:rice-church and @prop:henk-listable.
:::

::: exercise exr:rice-k-complete {level=3}
Let $A = W_a$ for some $a$. Show that $A \le_1 K$. Use the s-m-n theorem as in @prop:rice-k-k0.
:::

::: exercise exr:rice-rice1953 {level=4 source=rice1953}
Rice stated his theorem for classes $\mathcal{C}$ of sets: the set $\{ e : W_e \in \mathcal{C} \}$ is decidable only if it is $\emptyset$ or $\mathbb{N}$. Deduce this from @thm:rice-rice. Then give a class $\mathcal{C}$ for which the proof gives $K \le_1 \mathbb{N} \setminus \{ e : W_e \in \mathcal{C} \}$.
:::

::: exercise exr:rice-post1946 {level=4 source=post1946}
Post proved his theorem for dominoes over two letters. Deduce this from @thm:rice-pcp: code the letters $c_1, \dots, c_m$ as the words $0 1^i$ and show that the coded instance has a match exactly when the old one has.
:::

::: exercise exr:rice-compute {level=2 compute=true}
Use the package `examples/F5/reduce`.

1. Run `Search` on the instance of @fig:rice-pcp, and on its first three dominoes with a bound of $30$.
2. Build `FromTM` for the busy beaver with two states on the blank tape. Check that it has $18$ dominoes and that `Search` with the first domino fixed finds a match of $35$ dominoes. Cut its word at the letters $\#$ and compare the blocks with the trace of the run.
3. Apply `ToPCP` and search again. How many dominoes and letters does the match have?
4. Run `Derive` on `ThueFromTM` from $[A]$ and count the steps.
:::

::: exercise exr:rice-lean {level=2 lean=true}
Prove in Lean that the property "the code returns $0$ on the input $0$" is not computable: `¬ComputablePred fun c : Nat.Partrec.Code => (0 : ℕ) ∈ c.eval 0`. Use `ComputablePred.rice₂` with the codes `Code.zero` and `Code.succ`.
:::

::: lean exr:rice-lean
:::
