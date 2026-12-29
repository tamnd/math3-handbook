---
title: Polarities and the Dedekind-MacNeille completion
---

Many closure operators in mathematics come from a relation between two sets. A set of objects determines the set of the properties that all of them have. A set of properties determines the set of the objects that have all of them. This section shows that the two steps together give a closure operator. It uses this to put each partially ordered set inside a complete lattice.

## Polarities

::: definition def:ltc-polarity (Polarity) {lean="none: Mathlib has upperPolar and lowerPolar at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $X$ and $Y$ be sets, and let $R \subseteq X \times Y$ be a relation. For $A \subseteq X$ and $B \subseteq Y$ let
$$ \begin{aligned} A^{\to} &= \{y \in Y : x \mathrel{R} y \text{ for each } x \in A\}, \\ B^{\gets} &= \{x \in X : x \mathrel{R} y \text{ for each } y \in B\}. \end{aligned} $$ {#eq:ltc-polarity}
The pair of maps $A \mapsto A^{\to}$ and $B \mapsto B^{\gets}$ is the **polarity** of $R$.
:::

Note the two extreme cases. The empty set goes to everything: $\varnothing^{\to} = Y$ and $\varnothing^{\gets} = X$. A larger set must satisfy more conditions, so it has a smaller image.

::: definition def:ltc-galois-connection (Galois connection) {lean="none: Mathlib has GaloisConnection at commit fc4f59e577f, in the form with two order-preserving maps; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $P$ and $Q$ be partially ordered sets. A pair of maps $f : P \to Q$ and $g : Q \to P$ is a *Galois connection* between $P$ and $Q$ when for all $p \in P$ and $q \in Q$
$$ p \le g(q) \iff q \le f(p) . $$ {#eq:ltc-galois}
:::

In this form both maps reverse order. Mathlib uses the form $l(p) \le q \iff p \le u(q)$, in which both maps preserve order. The two forms are the same thing: turn the order of $Q$ upside down.

::: theorem thm:ltc-polarity (Polarities give closure operators) {lean="none: Mathlib has gc_upperPolar_lowerPolar and extentClosure at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $R \subseteq X \times Y$ be a relation, with its polarity. Then for all $A, A' \subseteq X$ and $B, B' \subseteq Y$:

1. $A \subseteq B^{\gets}$ if and only if $B \subseteq A^{\to}$, so the polarity is a Galois connection between $\mathcal{P}(X)$ and $\mathcal{P}(Y)$;
2. if $A \subseteq A'$, then $A'^{\to} \subseteq A^{\to}$, and if $B \subseteq B'$, then $B'^{\gets} \subseteq B^{\gets}$;
3. $A \subseteq A^{\to\gets}$ and $B \subseteq B^{\gets\to}$;
4. $A^{\to\gets\to} = A^{\to}$ and $B^{\gets\to\gets} = B^{\gets}$;
5. the maps $A \mapsto A^{\to\gets}$ and $B \mapsto B^{\gets\to}$ are closure operators on $X$ and on $Y$. The map $A \mapsto A^{\to}$ is a bijection from the closed sets of $X$ onto those of $Y$ that reverses inclusion, with inverse $B \mapsto B^{\gets}$;
6. the closed sets of $X$, ordered by inclusion, form a complete lattice, and so do the closed sets of $Y$. The map $A \mapsto A^{\to}$ is an isomorphism from the first lattice onto the dual of the second;
7. let $L$ be a complete lattice, and let $R$ be the relation $\le$ on $X = Y = L$. Then the closed sets of $X$ are the sets $\mathord{\downarrow} a$ with $a \in L$. The map $a \mapsto \mathord{\downarrow} a$ is an isomorphism from $L$ onto the lattice of these sets.
:::

::: proof
*Part 1.* Both conditions say that $x \mathrel{R} y$ for each $x \in A$ and each $y \in B$.

*Part 2.* Let $A \subseteq A'$. If $y$ is related to each element of $A'$, then it is related to each element of $A$. So $A'^{\to} \subseteq A^{\to}$. The second claim has the same proof.

*Part 3.* Put $B = A^{\to}$ in part 1. Then $B \subseteq A^{\to}$ holds, so $A \subseteq A^{\to\gets}$. The second claim follows in the same way from part 1 with $A = B^{\gets}$.

*Part 4.* Part 3 for the set $A^{\to}$ of $Y$ gives $A^{\to} \subseteq A^{\to\gets\to}$. Part 3 gives $A \subseteq A^{\to\gets}$, and part 2 then gives $A^{\to\gets\to} \subseteq A^{\to}$. The second claim has the same proof.

*Part 5.* The map $A \mapsto A^{\to\gets}$ is extensive by part 3. It preserves inclusion, since it applies two maps that reverse inclusion. By part 4, $(A^{\to\gets})^{\to\gets} = (A^{\to\gets\to})^{\gets} = A^{\to\gets}$. So it is a closure operator, and the same argument works on $Y$. By part 4, $A^{\to}$ is closed in $Y$ for each $A \subseteq X$, and $B^{\gets}$ is closed in $X$ for each $B \subseteq Y$. If $A$ is closed, then $(A^{\to})^{\gets} = A$. If $B$ is closed, then $(B^{\gets})^{\to} = B$. So the two maps are inverse bijections between the closed sets, and both reverse inclusion by part 2.

*Part 6.* By part 5 and part 4 of @thm:ltc-closure-correspondence, the closed sets on each side form a complete lattice. By part 5, $A \mapsto A^{\to}$ is a bijection between them, and it and its inverse reverse inclusion. So it is an isomorphism onto the dual by @prop:ltc-order-iso.

*Part 7.* For $A \subseteq L$ let $a = \bigvee A$. The upper bounds of $A$ are the elements above $a$, so $A^{\to} = \mathord{\uparrow} a$. The elements below each element of $\mathord{\uparrow} a$ are the elements below $a$, so $A^{\to\gets} = \mathord{\downarrow} a$. So each closed set has the form $\mathord{\downarrow} a$. Conversely $\bigvee \mathord{\downarrow} a = a$, so $\mathord{\downarrow} a$ is closed. The map $a \mapsto \mathord{\downarrow} a$ is therefore onto the closed sets. Also $a \le b$ if and only if $\mathord{\downarrow} a \subseteq \mathord{\downarrow} b$, by transitivity and since $a \in \mathord{\downarrow} a$. So the map is an isomorphism by @prop:ltc-order-iso.
:::

Part 7 says that each complete lattice is the lattice of the closed sets of a polarity. Chapter 7 uses the relation "the identity holds in the algebra" between identities and algebras. Its closed sets are the equational theories and the varieties. Chapter 11 uses the relation "the operation preserves the relation" between operations and relations on a finite set.

::: example ex:ltc-divisibility-polarity (The polarity of divisibility)
Let $X = Y = \{1, 2, 3, \dots\}$, and let $x \mathrel{R} y$ mean that $x$ divides $y$. For a set $A$ of positive integers, $A^{\to}$ is the set of the common multiples of $A$, and $B^{\gets}$ is the set of the common divisors of $B$. Let $A$ be finite and not empty, with least common multiple $l$. Then $A^{\to}$ is the set of the multiples of $l$, and $A^{\to\gets}$ is the set of the divisors of $l$. For example, the closure of $\{4, 6\}$ is the set of the divisors of $12$. If $A$ is infinite, then $A$ has no common multiple, so $A^{\to} = \varnothing$ and $A^{\to\gets} = X$. The closed subsets of $X$ are the sets of the divisors of each $l \ge 1$, and $X$ itself.
:::

## The Dedekind-MacNeille completion

Let $P$ be a partially ordered set, and take $X = Y = P$ and the relation $\le$. Then $A^{\to}$ is the set $A^u$ of the upper bounds of $A$ in $P$, and $B^{\gets}$ is the set $B^l$ of the lower bounds of $B$. A set $A \subseteq P$ is a *cut* of $P$ when $A^{ul} = A$, that is, when $A$ is closed for the closure operator $A \mapsto A^{ul}$.

::: proposition prop:ltc-macneille (Dedekind-MacNeille completion) {lean="none: Mathlib has DedekindCut, DedekindCut.principalEmbedding and DedekindCut.principalIso at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $P$ be a partially ordered set, and let $\operatorname{DM}(P)$ be the set of the cuts of $P$, ordered by inclusion. This is the **Dedekind-MacNeille completion** of $P$.

1. $\operatorname{DM}(P)$ is a complete lattice, with $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$ and $\bigvee \mathcal{S} = (\bigcup \mathcal{S})^{ul}$.
2. For each $p \in P$, the set $\mathord{\downarrow} p$ is a cut, and $p \le q$ if and only if $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$.
3. If $S \subseteq P$ has a supremum $s$ in $P$, then $\mathord{\downarrow} s = \bigvee \{\mathord{\downarrow} a : a \in S\}$ in $\operatorname{DM}(P)$. If $S$ has an infimum $t$ in $P$, then $\mathord{\downarrow} t = \bigwedge \{\mathord{\downarrow} a : a \in S\}$.
4. For each cut $A$, $A = \bigvee \{\mathord{\downarrow} a : a \in A\} = \bigwedge \{\mathord{\downarrow} b : b \in A^u\}$ in $\operatorname{DM}(P)$.
5. If $P$ is a complete lattice, then $p \mapsto \mathord{\downarrow} p$ is an isomorphism from $P$ onto $\operatorname{DM}(P)$.
:::

::: proof
*Part 1.* This is part 5 of @thm:ltc-polarity together with part 4 of @thm:ltc-closure-correspondence.

*Part 2.* The upper bounds of $\{p\}$ form the set $\mathord{\uparrow} p$. An element $x$ is below each element of $\mathord{\uparrow} p$ if and only if $x \le p$, since $p \in \mathord{\uparrow} p$ and the order is transitive. So $\{p\}^{ul} = (\mathord{\uparrow} p)^l = \mathord{\downarrow} p$, and $\mathord{\downarrow} p$ is a cut by part 4 of @thm:ltc-polarity. If $p \le q$, then $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$ by transitivity. If $\mathord{\downarrow} p \subseteq \mathord{\downarrow} q$, then $p \in \mathord{\downarrow} q$, so $p \le q$.

*Part 3.* Let $s$ be the supremum of $S$. An element is an upper bound of $\bigcup_{a \in S} \mathord{\downarrow} a$ if and only if it is an upper bound of $S$, so this union has the upper bounds $\mathord{\uparrow} s$. By part 1 the join of the cuts $\mathord{\downarrow} a$ is $(\mathord{\uparrow} s)^l = \mathord{\downarrow} s$. Now let $t$ be the infimum of $S$. An element lies in each $\mathord{\downarrow} a$ with $a \in S$ if and only if it is a lower bound of $S$, that is, if and only if it lies in $\mathord{\downarrow} t$. So $\bigcap_{a \in S} \mathord{\downarrow} a = \mathord{\downarrow} t$.

*Part 4.* Let $A$ be a cut, and let $a \in A$. If $x \le a$, then $x$ is below each upper bound of $A$, so $x \in A^{ul} = A$. So $\mathord{\downarrow} a \subseteq A$, and $A = \bigcup_{a \in A} \mathord{\downarrow} a$. By part 1 the join of the cuts $\mathord{\downarrow} a$ is $A^{ul} = A$. For the meet, an element $x$ lies in $\mathord{\downarrow} b$ for each $b \in A^u$ if and only if $x \in A^{ul}$. So $\bigcap_{b \in A^u} \mathord{\downarrow} b = A^{ul} = A$. When $A^u$ is empty, both sides are $P$.

*Part 5.* The cuts of $P$ are the closed sets of the polarity of $\le$ on $P$. So this is part 7 of @thm:ltc-polarity.
:::

Parts 2 and 3 put $P$ inside $\operatorname{DM}(P)$ and keep each supremum and each infimum that exists in $P$. By part 4, each new element is a join of old elements and a meet of old elements. The completion carries the name of MacNeille, from his paper of 1937 [@macneille1937]. Burris and Sankappanavar ask for the completion of $\mathbb{Q}$ [@burrissankappanavar1981, Exercise I.5.4]. The next example gives it.

::: example ex:ltc-rationals-completion (The completion of the rationals)
Take $P = \mathbb{Q}$ with its usual order. The empty set is a cut, since $\varnothing^u = \mathbb{Q}$ and $\mathbb{Q}^l = \varnothing$. The set $\mathbb{Q}$ is a cut, since $\mathbb{Q}^u = \varnothing$ and $\varnothing^l = \mathbb{Q}$.

Now let $A$ be a cut other than $\varnothing$ and $\mathbb{Q}$. If $A^u$ were empty, then $A = A^{ul} = \mathbb{Q}$. So $A$ is not empty and it has an upper bound, and $r = \sup A$ exists in $\mathbb{R}$ (@def:reals-complete-field). A rational $q$ is an upper bound of $A$ if and only if $q \ge r$. If $q \le r$, then $q$ is below each rational upper bound of $A$, so $q \in A^{ul}$. If $q > r$, there is a rational $s$ with $r < s < q$ (@thm:reals-rationals-dense). Then $s$ is an upper bound of $A$ and $q \not\le s$, so $q \notin A^{ul}$. So
$$ A = \{q \in \mathbb{Q} : q \le r\} . $$ {#eq:ltc-rational-cut-r}
Each real number $r$ gives a cut. The set $A_r = \{q \in \mathbb{Q} : q \le r\}$ is not empty and has a rational upper bound (@thm:reals-archimedean), and its supremum is $r$ by density. The computation of $A^{ul}$ above used only these facts, so $A_r^{ul} = A_r$. Different $r$ give different cuts, since $\sup A_r = r$, and $r \le r'$ if and only if $A_r \subseteq A_{r'}$. So $\operatorname{DM}(\mathbb{Q})$ is isomorphic to the extended real line $\overline{\mathbb{R}} = [-\infty, +\infty]$, with $\varnothing$ for $-\infty$ and $\mathbb{Q}$ for $+\infty$.
:::

N1 builds $\mathbb{R}$ from Dedekind cuts (@def:reals-dedekind-cut), which use the sets of the $q < r$ in place of the sets of the $q \le r$.

## A finite completion

::: example ex:ltc-six-subsets (The completion of six subsets)
Let $P$ be the set of the six subsets of $\{1, 2, 3\}$ that are not empty and not all of $\{1, 2, 3\}$, ordered by inclusion. The empty set is a cut: each element of $P$ is an upper bound of $\varnothing$, and no element of $P$ is below all six, since $\{1\} \cap \{2\} = \varnothing$. The set $P$ is a cut, since no element is above both $\{1, 2\}$ and $\{1, 3\}$. With the six cuts $\mathord{\downarrow} p$ this gives eight cuts.

There are no more. Let $A$ be a cut other than $\varnothing$ and $P$. Then $A^u$ is not empty, since $A^u = \varnothing$ gives $A = P$. If $A$ has a largest element $a$, then $A^u = \mathord{\uparrow} a$ and $A = \mathord{\downarrow} a$. If not, $A$ contains two different maximal elements $a$ and $b$. Each element of $A^u$ is above both. Two different sets of size $2$, or a set of size $2$ and a point outside it, have no upper bound in $P$. So $a$ and $b$ are one-point sets $\{i\}$ and $\{j\}$, and $\{i, j\}$ is their only upper bound. So $A^u = \{\{i, j\}\}$, and $A = A^{ul} = \mathord{\downarrow} \{i, j\}$, which has a largest element. This contradiction shows that the eight cuts are all.

@fig:ltc-polarity shows $P$ and $\operatorname{DM}(P)$. The completion adds a least element and a largest element, and it is isomorphic to $\mathcal{P}(\{1, 2, 3\})$.
:::

::: figure fig:ltc-polarity {fig=a14-ltc-polarity width=0.8}
Left: the six nonempty proper subsets of $\{1, 2, 3\}$, ordered by inclusion. This ordered set is not a lattice: $\{1\}$ and $\{2\}$ have no meet. Right: its Dedekind-MacNeille completion. The six cuts $\mathord{\downarrow} p$ keep their places, and the two new cuts $\varnothing$ and $P$ are a new least and a new largest element.
:::

The program `completion.go` in `examples/A14/lattices/` tests each subset of $P$ and keeps those with $A^{ul} = A$. It finds the eight cuts of this example. It finds $n + 2$ cuts for an antichain with $n \ge 2$ elements, and $12$ cuts for the divisors of $60$, since that lattice is complete.

::: check chk:ltc-polarities

1. Let $X = Y = \{1, 2, 3\}$, and let $x \mathrel{R} y$ mean $x \ne y$. Find $A^{\to}$ for each $A \subseteq X$. Which sets are closed?
2. In @ex:ltc-divisibility-polarity, find the closure of $\{6, 10\}$.
3. Let $P$ be the chain $\{0, 1, 2\}$. Is $\varnothing$ a cut of $P$? Find $\operatorname{DM}(P)$.
:::
