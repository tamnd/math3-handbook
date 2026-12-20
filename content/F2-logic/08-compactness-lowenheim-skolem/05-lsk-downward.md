---
title: The downward Löwenheim-Skolem theorem
---

A structure may be large, while a countable language can say only countably many things about it. This section turns that count into a theorem: each structure for a countable language has a countable elementary substructure, and we may ask it to contain a given countable set. The proof builds the small structure by adding witnesses, as the Henkin construction of Chapter 7 added constants.

## Skolem functions

::: definition def:lsk-skolem-function (Skolem function)
Let $\mathfrak{B}$ be an $\mathcal{L}$-structure and $\varphi(x_1, \dots, x_n, y)$ a formula. A **Skolem function** for $\varphi$ in $\mathfrak{B}$ is a function $f_{\varphi} \colon B^n \to B$ such that for all $b_1, \dots, b_n \in B$: if $\mathfrak{B} \models \exists y \, \varphi[b_1, \dots, b_n]$, then $\mathfrak{B} \models \varphi[b_1, \dots, b_n, f_{\varphi}(b_1, \dots, b_n)]$.
:::

::: lean def:lsk-skolem-function
:::

For $n = 0$ a Skolem function is an element of $B$, a witness for the sentence $\exists y \, \varphi$ if there is one. Skolem functions exist: for each tuple $\vec{b}$ with $\mathfrak{B} \models \exists y \, \varphi[\vec{b}]$, the set of witnesses is not empty, and we choose one element of it. For the other tuples we choose any element of $B$. In general there is no rule that selects the witnesses, so this step uses the axiom of choice (@rem:card-axiom-of-choice). In some structures a rule exists. In $\mathfrak{N}$ we can take the least witness, and in @ex:lsk-q-in-r the proof gave a rational witness by a rule.

## The theorem

::: theorem thm:lsk-downward (Downward Löwenheim-Skolem theorem)
Let $\mathcal{L}$ be a countable language, $\mathfrak{B}$ an $\mathcal{L}$-structure and $X \subseteq B$ a countable set. Then $\mathfrak{B}$ has a countable elementary substructure $\mathfrak{A}$ with $X \subseteq A$.
:::

This is the **Löwenheim-Skolem theorem** in its downward form, or the downward Löwenheim-Skolem theorem.

::: proof
The formulas of $\mathcal{L}$ are finite strings over a countable set of symbols, so there are countably many of them, as in @lem:henk-formulas-countable. For each formula $\varphi(x_1, \dots, x_n, y)$ choose a Skolem function $f_{\varphi}$ in $\mathfrak{B}$. Choose an element $b_0 \in B$, so that the first stage is not empty. Define sets $A_0 \subseteq A_1 \subseteq A_2 \subseteq \dots$ by
$$ A_0 = X \cup \{ b_0 \}, \qquad A_{k + 1} = A_k \cup \{ f_{\varphi}(a_1, \dots, a_n) : \varphi \text{ a formula}, \ a_1, \dots, a_n \in A_k \} , $$
and let $A = \bigcup_{k} A_k$. @fig:lsk-skolem-hull shows the stages.

Each $A_k$ is countable, by induction on $k$. The set $A_0$ is countable. If $A_k$ is countable, then each set $A_k^n$ is countable (@prop:card-product-countable), and the pairs of a formula and a tuple in $A_k^n$ form a countable set. So $A_{k + 1}$ is a union of countably many images of countable sets. It is countable by @prop:card-countable-union and @cor:card-image-countable. Then $A$ is countable by @prop:card-countable-union. These steps choose lists of countable sets, which uses countable choice, as @rem:card-countable-choice explains.

Next, $A$ is the universe of a substructure of $\mathfrak{B}$. Let $f$ be an $n$-ary function symbol and $a_1, \dots, a_n \in A$. Since the stages increase, all $a_i$ lie in one stage $A_k$. The formula $f(x_1, \dots, x_n) = y$ has exactly one witness, namely $f^{\mathfrak{B}}(a_1, \dots, a_n)$, so the Skolem function gives it, and it lies in $A_{k + 1}$. In the same way the formula $c = y$ puts $c^{\mathfrak{B}}$ into $A_1$. So $A$ contains the constants and is closed under the functions of $\mathfrak{B}$, and $A$ is not empty. Let $\mathfrak{A}$ be the substructure of $\mathfrak{B}$ with universe $A$.

Last, we apply the Tarski-Vaught test (@thm:lsk-tarski-vaught). Let $a_1, \dots, a_n \in A$ and $\mathfrak{B} \models \exists y \, \varphi[a_1, \dots, a_n]$. All $a_i$ lie in one stage $A_k$, so $b = f_{\varphi}(a_1, \dots, a_n)$ lies in $A_{k + 1} \subseteq A$, and $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$. So $\mathfrak{A} \preccurlyeq \mathfrak{B}$, and $X \subseteq A_0 \subseteq A$.
:::

::: lean thm:lsk-downward
:::

::: figure fig:lsk-skolem-hull {fig=f2-lsk-skolem-hull width=0.9}
The stages of the proof of @thm:lsk-downward inside the large universe $B$. The stage $A_0$ holds the given countable set. Each arrow is a value of a Skolem function at elements of one stage, and it lands in the next stage. The union $A$ of the stages is countable and passes the Tarski-Vaught test.
:::

The same proof works for a language of any size. Then $A_0$ has the size of $X$ or less, and each stage adds at most one element for each pair of a formula and a finite tuple. The arithmetic of infinite cardinals, which F3 Set Theory proves, gives this bound.

::: remark rem:lsk-downward-general (The general bound)
Let $\mathfrak{B}$ be an $\mathcal{L}$-structure and $X \subseteq B$. Then $\mathfrak{B}$ has an elementary substructure $\mathfrak{A}$ with $X \subseteq A$ such that $A$ is not larger than the largest of the sets $X$, $\mathbb{N}$ and the set of formulas of $\mathcal{L}$. For an infinite $X$ and a language that is not larger than $X$, we get $|A| = |X|$.
:::

## A countable part of the real field

::: example ex:lsk-countable-reals (A countable elementary substructure of the reals)
Let $\mathfrak{R} = (\mathbb{R}, 0, 1, +, -, \cdot, <)$. By @thm:lsk-downward with $X = \emptyset$, there is a countable $\mathfrak{A} \preccurlyeq \mathfrak{R}$. So $\mathfrak{A}$ is an ordered field in which each positive element has a square root and each polynomial of odd degree has a root. The field $\mathfrak{A}$ contains $\mathbb{Q}$, since it contains $1$ and is closed under $+$, $-$ and inverses, by the sentence $\forall x \, (\neg x = 0 \to \exists y \, x \cdot y = 1)$.

The least upper bound property fails in $\mathfrak{A}$. Since $A$ is countable and $\mathbb{R}$ is not (@ex:card-reals-uncountable), there is a real $r \notin A$. Let $S = \{ a \in A : a < r \}$. It contains the rationals below $r$, and each rational above $r$ is an upper bound for $S$ in $A$. Suppose that $s \in A$ is the least upper bound of $S$ in $A$. Then $s \neq r$. If $s < r$, a rational $q$ with $s < q < r$ lies in $S$ and is larger than $s$. If $s > r$, a rational $q$ with $r < q < s$ is a smaller upper bound. Both are false, so $S$ has no least upper bound in $A$.
:::

The example shows that the least upper bound property is not expressed by a set of first-order sentences in this language. It speaks about all subsets of the universe, and a first-order formula quantifies only over elements. @sec:lsk-limits returns to this point.

## Skolem's paradox

Let $T$ be the axioms of set theory in the language $\{ \in \}$, as F3 Set Theory states them, and let us assume that $T$ is consistent. By @thm:henk-model-existence, $T$ has a model, and by @thm:lsk-downward it has a countable model $\mathfrak{M}$. In set theory one proves that the set of all subsets of $\mathbb{N}$ is uncountable. So $\mathfrak{M}$ has an element $m$ that satisfies the formula "$x$ is uncountable", and $m$ has only countably many elements $e$ of $M$ with $e \in^{\mathfrak{M}} m$. This is *Skolem's paradox*.

It is not a contradiction. The formula "$x$ is uncountable" says that no element of $M$ is a bijection from the natural numbers of $\mathfrak{M}$ onto the members of $x$. A bijection exists outside $\mathfrak{M}$, but it is not an element of $M$. So the words "countable" and "uncountable" in $\mathfrak{M}$ refer to the functions that $\mathfrak{M}$ contains, and these can be fewer than all functions.

::: check chk:lsk-downward
1. In the proof of @thm:lsk-downward, why do all of $a_1, \dots, a_n \in A$ lie in one stage $A_k$?
2. Let $\mathfrak{B} = (\mathbb{R}, <)$ and $X = \{ \sqrt{2} \}$. Describe a countable elementary substructure of $\mathfrak{B}$ that contains $X$. Use @ex:lsk-q-in-r.
3. Find all elementary substructures of $(\mathbb{N}, <)$. Use the Tarski-Vaught test for the formulas $\forall z \, \neg (z < y)$ and $x < y \wedge \forall z \, \neg (x < z \wedge z < y)$.
:::
