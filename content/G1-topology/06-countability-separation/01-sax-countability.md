---
title: Countability axioms
---

In a metric space the balls $B(x, 1/n)$ about a point $x$ form a countable family of neighbourhoods, and each neighbourhood of $x$ contains one of them. Many proofs on metric spaces use this family, as N3 did for sequences and continuity. A topological space need not have such a family, and Chapter 2 showed that sequences then fail to test continuity (@ex:tmap-cocountable).

::: definition def:sax-first-countable (First countable space)
A family $\mathcal{B}_x$ of neighbourhoods of a point $x$ is a neighbourhood basis at $x$ when each neighbourhood of $x$ contains a set of $\mathcal{B}_x$. A space $X$ is a **first countable space** when each point of $X$ has a countable neighbourhood basis.
:::

::: lean def:sax-first-countable
:::

::: definition def:sax-second-countable (Second countable space)
A space is a **second countable space** when its topology has a countable basis (@def:tsp-basis).
:::

::: lean def:sax-second-countable
:::

A metric space is first countable, with the balls $B(x, 1/n)$. The space $\mathbb{R}^n$ is second countable: the balls with rational centres and rational radii form a countable basis. A subspace of a second countable space is second countable, since the traces $B \cap A$ of a countable basis form a basis of the subspace $A$ (@def:spq-subspace).

N3 called a metric space separable when it has a countable dense subset (@def:mtop-separable). The same words make sense in each topological space: a set $D \subseteq X$ is dense when $\overline{D} = X$, and $X$ is a [[separable-space]] when it has a countable dense subset. The last countability property weakens compactness.

::: definition def:sax-lindelof (Lindelöf space)
A space $X$ is a **Lindelöf space** when each open cover of $X$ has a countable subcover.
:::

::: lean def:sax-lindelof
:::

A compact space is a Lindelöf space, and so is a countable space. An uncountable set with the discrete topology is not: the cover by the sets $\{ x \}$ has no countable subcover.

The first axiom gives back the use of sequences. We write $\overline{A}$ for the closure of $A$ (@def:tsp-closure).

::: theorem thm:sax-sequence-lemma (Sequences in a first countable space)
Let $X$ be a first countable space.

1. Let $A \subseteq X$. A point $x$ lies in $\overline{A}$ exactly when some sequence of points of $A$ converges to $x$.
2. A map $f \colon X \to Y$ is continuous exactly when $x_n \to x$ gives $f(x_n) \to f(x)$ for each convergent sequence of $X$.
:::

::: proof
1. If $a_n \to x$ with $a_n \in A$, then each neighbourhood of $x$ holds some $a_n$, so $x \in \overline{A}$. This half holds in each space. Conversely, let $x \in \overline{A}$, and let $B_1, B_2, \dots$ be a neighbourhood basis at $x$. Put $V_n = B_1 \cap \dots \cap B_n$. The sets $V_n$ are neighbourhoods of $x$, they shrink as $n$ grows, and each neighbourhood of $x$ contains some $V_N$. Each $V_n$ meets $A$, so we can choose $a_n \in V_n \cap A$. A neighbourhood of $x$ contains some $V_N$, so it holds $a_n$ for all $n \ge N$. So $a_n \to x$.
2. A continuous map keeps limits by @prop:tmap-sequential. Conversely, suppose that $f$ keeps limits, and let $F \subseteq Y$ be closed. Let $x \in \overline{f^{-1}(F)}$. By part 1 there are $x_n \in f^{-1}(F)$ with $x_n \to x$. Then $f(x_n) \to f(x)$, and $f(x) \in \overline{F} = F$ by the first half of part 1. So $x \in f^{-1}(F)$, and $f^{-1}(F)$ is closed. By @thm:tmap-equivalent-forms, $f$ is continuous.
:::

::: lean thm:sax-sequence-lemma
:::

The cocountable line of @ex:tmap-cocountable is not first countable, since part 2 fails for it. Part 1 fails too: $0$ lies in the closure of $\mathbb{R} \setminus \{ 0 \}$, and by @prop:tsp-cocountable-sequences no sequence of nonzero points converges to $0$.

::: theorem thm:sax-second-countable (Second countable spaces)
1. A second countable space is first countable, separable and Lindelöf.
2. For a metric space $X$ these three properties are equivalent: $X$ is second countable, $X$ is separable, $X$ is a Lindelöf space.
:::

::: proof
Part 1 is @exr:sax-second-countable-proof. For part 2, a separable metric space is second countable by @exr:mtop-countable-base, and part 1 gives the other implications. It remains to show that a Lindelöf metric space is separable. For each $n \ge 1$ the balls $B(x, 1/n)$ with $x \in X$ cover $X$, so countably many of them cover $X$. Let $D_n$ be the set of their centres, and let $D$ be the union of all the sets $D_n$. Then $D$ is countable. Let $y \in X$ and $\varepsilon > 0$, and take $n$ with $1/n < \varepsilon$. Some ball $B(c, 1/n)$ with $c \in D_n$ holds $y$, so $d(c, y) < \varepsilon$. So $D$ is dense.
:::

::: lean thm:sax-second-countable
:::

The Sorgenfrey line $\mathbb{R}_{\ell}$ of @ex:tsp-sorgenfrey has the intervals $[a, b)$ as a basis. It shows that part 2 fails without a metric.

::: proposition prop:sax-sorgenfrey (The Sorgenfrey line)
The Sorgenfrey line is first countable, separable and Lindelöf. It is not second countable.
:::

::: proof
The intervals $[x, x + 1/n)$ form a countable neighbourhood basis at $x$. Each interval $[a, b)$ with $a < b$ holds a rational number, so $\mathbb{Q}$ is dense.

Let $\mathcal{B}$ be a basis. For each $x$ the set $[x, x + 1)$ is open and holds $x$, so some $B_x \in \mathcal{B}$ has $x \in B_x \subseteq [x, x + 1)$. Then $x$ is the least element of $B_x$, so different points $x$ give different sets $B_x$. So $\mathcal{B}$ is not countable.

Let $\mathcal{U}$ be an open cover. For each $x$ choose $U_x \in \mathcal{U}$ and $b_x > x$ with $[x, b_x) \subseteq U_x$. Let $W$ be the union of the open intervals $(x, b_x)$. It is a subspace of $\mathbb{R}$ with the usual topology, so it is second countable, and countably many intervals $(x_k, b_{x_k})$ cover $W$ by part 1 of @thm:sax-second-countable. Let $C = \mathbb{R} \setminus W$. For $x < x'$ in $C$ we have $b_x \le x'$, since $x' \notin (x, b_x)$. So the intervals $(x, b_x)$ with $x \in C$ do not meet. Each holds a rational number, so $C$ is countable. The sets $U_{x_k}$ cover $W$, and the sets $U_x$ with $x \in C$ cover $C$. Together they form a countable subcover.
:::

So the Sorgenfrey line is not metrizable: by part 2 of @thm:sax-second-countable, a separable metric space is second countable.

::: check chk:sax-countability
1. Show that a subspace of a first countable space is first countable.
2. Which of these spaces are Lindelöf spaces: $\mathbb{R}$, the Sorgenfrey line, an uncountable set with the discrete topology?
3. In the Sorgenfrey line, does the sequence $1/n$ converge to $0$? Does the sequence $-1/n$?
:::
