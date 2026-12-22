---
title: Every space has a basis
---

In a finite-dimensional space A1 built a basis step by step (@thm:basis-exists). Start with an independent list, and add a vector outside its span while there is one. The exchange lemma stops the process after finitely many steps. In $F^{\mathbb{N}}$ or in $\mathbb{R}$ over $\mathbb{Q}$ the process need not stop, and no list of steps, even an infinite one, is sure to reach a basis. We need a principle that jumps to the end at once. That principle is Zorn's lemma.

## Chains and Zorn's lemma

Recall from F1, Chapter 6 a [[partial-order>|partial order]] $\le$ on a set $P$ (@def:partial-order) and an [[upper-bound>|upper bound]] of a subset (@def:upper-bound). A [[maximal-element>|maximal element]] of $P$ is an element $m$ with no $x$ in $P$ such that $m < x$ (@def:maximal-element). Our partial orders will be sets of subsets of $V$, ordered by inclusion.

::: definition def:fld-chain (Chain)
A **chain** in a partially ordered set $P$ is a subset $C$ of $P$ in which any two elements are comparable: for $x$, $y$ in $C$, $x \le y$ or $y \le x$.
:::

::: lean def:fld-chain
:::

For sets ordered by inclusion, a chain is a family of sets of which any two are nested, one inside the other. The sets $S_n = \{1, x, \dots, x^{n - 1}\}$ of $F[x]$ form a chain, drawn in @fig:fld-zorn-chain. The union of a chain of sets is an upper bound of the chain, since it contains each member.

::: figure fig:fld-zorn-chain {fig=a2-fld-zorn-chain width=0.95}
A chain of independent sets $S_1 \subseteq S_2 \subseteq S_3 \subseteq \cdots$ in $F[x]$, and its union. The finite set $\{1, x^2, x^3\}$ of the union, circled, already lies in the one member $S_4$. Since $S_4$ is independent, so is the finite set. This is why the union of a chain of independent sets is independent.
:::

::: theorem thm:fld-zorn (Zorn's lemma)
Let $P$ be a nonempty partially ordered set in which every chain has an upper bound in $P$. Then $P$ has a maximal element.
:::

::: lean thm:fld-zorn
:::

We do not prove **Zorn's lemma**. It is equivalent to the axiom of choice, which F1, Section 10.8 states (@rem:card-axiom-of-choice), and we take it as an axiom, as most of mathematics does. For a finite $P$ the lemma is easy: start anywhere and go up while you can. For an infinite $P$ the climb can go on forever, and the lemma says that some element is not below any other all the same. It gives no method to find it.

## Every space has a basis

A basis is a maximal independent set. If an independent set $S$ does not span $V$, then a vector $v$ outside its span can be added, and $S \cup \{v\}$ is still independent (A1, @prop:add-vector, whose proof uses one finite combination at a time). So an independent set that no larger independent set contains must span. Zorn's lemma gives such a maximal set.

::: theorem thm:fld-basis-exists (Bases exist)
Let $V$ be a vector space.

1. Each independent set $S$ in $V$ is part of a basis of $V$.
2. Each spanning set $T$ of $V$ contains a basis of $V$.
3. In particular, $V$ has a basis.
:::

::: proof
For part 1, let $P$ be the set of independent subsets of $V$ that contain $S$, ordered by inclusion. It is not empty, since $S$ is in it. Let $C$ be a chain in $P$, and let $U$ be the union of its members (if $C$ is empty, take $U = S$). We show that $U$ is independent. Take a finite set $u_1, \dots, u_k$ of distinct vectors of $U$ and a combination $\sum c_j u_j = 0$. Each $u_j$ lies in some member $A_j$ of $C$. The finitely many sets $A_1, \dots, A_k$ are nested, so the largest of them contains all the $u_j$. That set is independent, so all $c_j$ are zero. So $U$ is in $P$ and is an upper bound of $C$. By Zorn's lemma, $P$ has a maximal element $B$. If $B$ did not span $V$, a vector $v$ outside its span would give the larger independent set $B \cup \{v\}$ in $P$. So $B$ spans $V$, and it is a basis that contains $S$.

For part 2, run the same proof with $S$ empty and with $P$ the independent subsets of $T$. A maximal $B$ in this $P$ has each $t$ of $T$ in its span, since otherwise $B \cup \{t\}$ would be larger. The span of $B$ then contains $T$ and so equals $V$. Part 3 is part 1 with $S = \emptyset$.
:::

::: lean thm:fld-basis-exists
:::

::: example ex:fld-basis-r-over-q (A basis of the real numbers over the rationals)
By @thm:fld-basis-exists, $\mathbb{R}$ has a basis $(h_i)_{i \in I}$ as a space over $\mathbb{Q}$, and we can take $h_1 = 1$ and $h_2 = \sqrt{2}$, since $1$ and $\sqrt{2}$ are independent over $\mathbb{Q}$. Then each real number is in exactly one way a finite combination $q_1h_{i_1} + \dots + q_kh_{i_k}$ with rational $q_j$. Such a basis is a **Hamel basis**, after Georg Hamel, who built one in 1905 [@hamel1905]. No one can write one down. Its existence rests on the axiom of choice: set theorists have shown that without that axiom it is consistent that $\mathbb{R}$ has no basis over $\mathbb{Q}$ at all [@moore1982].
:::

::: remark rem:fld-hamel-additive (Strange solutions of f(x + y) = f(x) + f(y))
A Hamel basis has a famous use. Define a $\mathbb{Q}$-linear map $f \colon \mathbb{R} \to \mathbb{R}$ by its values on the basis, $f(h_1) = 1$ and $f(h_i) = 0$ for $i \neq 1$ (@thm:fld-free-on-basis makes this precise). Then $f(x + y) = f(x) + f(y)$ for all real $x$, $y$. But $f$ is not of the form $f(x) = cx$, since $f(1) = 1$ and $f(\sqrt{2}) = 0$, and @exr:fld-hamel-cauchy shows that it is not continuous at any point.
:::

## Complements

A complement of a subspace $U$ of $V$ is a subspace $W$ with $V = U \oplus W$, a direct sum as in A1, Section 4.6. In finite dimension a complement exists, and the same holds in every space. Take a basis $(u_j)$ of $U$, extend it by part 1 of @thm:fld-basis-exists to a basis of $V$, and let $W$ be the span of the new vectors. @exr:fld-complements checks the details. The complement is not unique: in $\mathbb{R}^2$ each line other than $U$ itself is a complement of the line $U$. Chapter 2 finds a replacement that is unique, the quotient $V/U$.

::: pitfall pit:fld-zorn-not-algorithm (Zorn's lemma is not an algorithm)
The proof of @thm:fld-basis-exists does not build a basis. For $F[x]$ we can name one, the monomials. For $F^{\mathbb{N}}$, for $\mathbb{R}$ over $\mathbb{Q}$, and for the continuous functions on $[0, 1]$, no one can name one. There the analysis of later volumes uses other tools: limits of combinations, orthonormal bases and Fourier series.
:::

::: check chk:fld-zorn
1. In the set of subsets of $\{1, 2, 3\}$ ordered by inclusion, is $\{\{1\}, \{1, 2\}, \{1, 2, 3\}\}$ a chain? Is $\{\{1\}, \{2\}, \{1, 2\}\}$?
2. Extend the independent set $\{(1, 1, 0)\}$ to a basis of $\mathbb{R}^3$.
3. Why does the proof of @thm:fld-basis-exists need the sets of a chain to be nested? Find two independent sets in $\mathbb{R}^2$ whose union is dependent.
:::
