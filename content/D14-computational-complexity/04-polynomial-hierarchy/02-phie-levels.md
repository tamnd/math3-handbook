---
title: Quantifiers with a length bound
---

A set is on level $k$ if a machine checks in polynomial time a statement with $k$ alternating quantifiers, each over words of polynomial length. For several words of known lengths we write the tuple as one word: $\langle x, y_1 y_2 \cdots y_k \rangle$ is the pair of $x$ and of the word $y_1 y_2 \cdots y_k$ (@sec:tihi-machines). All words are over $\{0, 1\}$.

::: definition def:phie-hierarchy (The polynomial hierarchy) {lean="none: Mathlib has no classes defined by time"}
Let $k \geq 1$. A set $A$ is in $\Sigma_k^p$ if there are a polynomial $q$ and a set $D \in \mathrm{P}$ such that for every word $x$
$$ x \in A \iff \exists y_1 \, \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_k \; \langle x, y_1 y_2 \cdots y_k \rangle \in D . $$ {#eq:phie-sigma}
Here each $y_i$ runs through the words of length $q(|x|)$, the $k$ quantifiers alternate, and $\mathsf{Q}$ is $\exists$ for odd $k$ and $\forall$ for even $k$. The set $D$ is the *matrix*. A set is in $\Pi_k^p$ if it has the same form with the quantifiers starting with $\forall$. We put $\Sigma_0^p = \Pi_0^p = \mathrm{P}$. The [[polynomial-hierarchy|**polynomial hierarchy**]] is the class
$$ \mathrm{PH} = \bigcup_{k \geq 0} \Sigma_k^p . $$
:::

By @def:npc-verifier, $\Sigma_1^p = \mathrm{NP}$ (@exr:phie-sigma-one). Since $\neg \exists$ is $\forall \neg$ and the complement of a set in $\mathrm{P}$ is in $\mathrm{P}$, a set is in $\Pi_k^p$ exactly if its complement is in $\Sigma_k^p$. So $\Pi_1^p = \mathrm{coNP}$. The question 4 of @sec:phie-opening is in $\Pi_2^p$: $y_1$ is the circuit $D$, written with padding to a length that depends only on $|x|$, and $y_2$ is the input $a$.

## Rules for the quantifiers

Different lengths for the quantified words do not matter, as long as the matrix can tell how many letters of each word it must read. The same rule lets us merge two quantifiers of the same kind and put quantifiers in front of a set of the hierarchy.

::: proposition prop:phie-rules (Rules for the quantifiers) {lean="none: Mathlib has no classes defined by time"}
Let $k \geq 1$.

1. Let $p$ be a polynomial, and let $\ell_1, \dots, \ell_k$ be functions from words to numbers with $\ell_i(x) \leq p(|x|)$, such that a machine computes $1^{\ell_i(x)}$ from $x$ in polynomial time. If $D \in \mathrm{P}$ and $x \in A$ is equivalent to @eq:phie-sigma with $y_i$ running through the words of length $\ell_i(x)$, then $A \in \Sigma_k^p$. The same holds for $\Pi_k^p$.
2. $\Sigma_k^p \cup \Pi_k^p \subseteq \Sigma_{k+1}^p \cap \Pi_{k+1}^p$.
3. Let $B \in \Pi_k^p$ and let $p$ be a polynomial. Then the set of the words $x$ with $\exists y \in \{0, 1\}^{p(|x|)} \; \langle x, y \rangle \in B$ is in $\Sigma_{k+1}^p$. If $B \in \Sigma_k^p$, the same set is in $\Sigma_k^p$.
4. If $A \leq_p B$ and $B \in \Sigma_k^p$, then $A \in \Sigma_k^p$. The same holds for $\Pi_k^p$.
:::

::: proof
1. Let each $y_i$ run through the words of length $p(|x|)$, and let the new matrix $D'$ cut each $y_i$ to its first $\ell_i(x)$ letters and then ask $D$. A statement that depends only on the first $\ell$ letters of $y$ holds for some word $y$ of length $p(|x|)$ exactly if it holds for some word of length $\ell$, and the same holds for "all". So the value of the quantified statement does not change, from the innermost quantifier to the outermost. The matrix $D'$ computes $\ell_i(x)$, cuts the words and runs the machine for $D$ on a word of polynomial length, so $D' \in \mathrm{P}$.
2. Add a quantifier on a word $y_{k+1}$ that the matrix ignores, at the end or in front. At the end this gives a statement with $k + 1$ quantifiers that starts as before. In front it gives one that starts with the other quantifier.
3. Let $B$ have the polynomial $q$ and the matrix $E$, with the quantified words $z_1, \dots, z_k$. For $|y| = p(|x|)$ the pair $\langle x, y \rangle$ has the length $r(|x|) = 2|x| + 2 + p(|x|)$, so the words $z_i$ have the length $q(r(|x|))$. Then $x$ is in the set exactly if
$$ \exists y \, \forall z_1 \, \exists z_2 \cdots \; \langle \langle x, y \rangle, z_1 \cdots z_k \rangle \in E , $$
with $k + 1$ quantifiers that start with $\exists$. By Part 1 the set is in $\Sigma_{k+1}^p$. If $B \in \Sigma_k^p$, the quantifiers are $\exists y \, \exists z_1 \, \forall z_2 \cdots$. The word $y z_1$ has the length $p(|x|) + q(r(|x|))$, so $\exists y \, \exists z_1$ is one quantifier, and the set is in $\Sigma_k^p$ by Part 1.
4. Let $f$ be the reduction, computed in time $r(n)$, so that $|f(x)| \leq r(|x|)$. Let $B$ have the polynomial $q$, which we may take with nonnegative coefficients, so that it is nondecreasing. Then $x \in A$ is equivalent to @eq:phie-sigma for $f(x)$ with the matrix of $B$, and the words have the length $\ell(x) = q(|f(x)|) \leq q(r(|x|))$. Part 1 applies.
:::

Part 4 is the trap of the lengths: $|f(x)|$ need not be a function of $|x|$, so the length $q(|f(x)|)$ is not of the form $q'(|x|)$. Part 1 handles this. The proof only adds quantifiers, cuts words and runs machines, so it relativizes: it stays true when all machines have the same oracle (@sec:phie-oracles).

@fig:phie-levels shows the inclusions of Part 2. Since $\Sigma_k^p \subseteq \Sigma_{k+1}^p$ for each $k$, the polynomial hierarchy is also the union of the classes $\Pi_k^p$. The quantified words and the run of the matrix have polynomial length, so a machine checks all values one after the other in polynomial space, and $\mathrm{PH} \subseteq \mathrm{PSPACE}$ (@exr:phie-ph-pspace).

::: figure fig:phie-levels {fig=d14-phie-levels width=0.85}
The levels of the polynomial hierarchy, from $\mathrm{P}$ at the bottom to $\mathrm{PSPACE}$ at the top. A line from a class up to another class is an inclusion. Level $k$ has $\Sigma_k^p$ on the left and $\Pi_k^p$ on the right, and the class $\Delta_{k+1}^p$ of @sec:phie-oracles lies between level $k$ and level $k + 1$. On 25 December 2026 no inclusion of the figure is known to be proper.
:::

## When the hierarchy stops

::: theorem thm:phie-collapse (The hierarchy stops at a level) {lean="none: Mathlib has no classes defined by time; @exr:phie-lean proves the abstract step"}
Let $k \geq 1$ and $\Sigma_k^p \subseteq \Pi_k^p$. Then $\Sigma_k^p = \Pi_k^p = \mathrm{PH}$.
:::

One inclusion is enough, because complements turn it into the other one. Then a statement with $k + 1$ quantifiers turns its last $k$ quantifiers into a statement that starts with $\exists$. This $\exists$ merges with the first one.

::: proof
*The other inclusion.* Let $A \in \Pi_k^p$. Its complement is in $\Sigma_k^p \subseteq \Pi_k^p$. So $A$ is the complement of a set in $\Pi_k^p$, which is in $\Sigma_k^p$. Hence $\Sigma_k^p = \Pi_k^p$.

*One level up.* Let $A \in \Sigma_{k+1}^p$, with the polynomial $q$ and the matrix $D$. Let $B$ be the set of the pairs $\langle x, y \rangle$ with $|y| = q(|x|)$ and
$$ \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_{k+1} \; \langle x, y \, y_2 \cdots y_{k+1} \rangle \in D , $$
where the $y_i$ have the length $q(|x|)$. A machine finds $x$ and $1^{q(|x|)}$ from $\langle x, y \rangle$ in polynomial time, and $q(|x|) \leq q(|\langle x, y \rangle|)$ for a nondecreasing $q$. So $B \in \Pi_k^p$ by Part 1 of @prop:phie-rules. Now $x \in A$ exactly if $\langle x, y \rangle \in B$ for some $y$ of length $q(|x|)$. Since $B \in \Pi_k^p = \Sigma_k^p$, Part 3 of @prop:phie-rules gives $A \in \Sigma_k^p$. So $\Sigma_{k+1}^p = \Sigma_k^p$, and by complements $\Pi_{k+1}^p = \Pi_k^p = \Sigma_k^p$.

*All levels.* Now $\Sigma_{k+1}^p \subseteq \Pi_{k+1}^p$, so the same argument gives $\Sigma_{k+2}^p = \Sigma_{k+1}^p = \Sigma_k^p$, and so on by induction. Thus $\Sigma_j^p = \Sigma_k^p$ for all $j \geq k$, and $\mathrm{PH} = \Sigma_k^p$.
:::

We say that the hierarchy *stops* at level $k$, or *collapses* to it (@fig:phie-collapse). For $k = 1$ the theorem says: if $\mathrm{NP} = \mathrm{coNP}$, then $\mathrm{PH} = \mathrm{NP}$. The same proof with $k = 0$ shows that $\mathrm{P} = \mathrm{NP}$ implies $\mathrm{PH} = \mathrm{P}$ (@exr:phie-p-np). The proof relativizes.

::: figure fig:phie-collapse {fig=d14-phie-collapse width=0.85}
The levels after a collapse at level $2$. If $\Sigma_2^p = \Pi_2^p$, then every higher class is equal to $\Sigma_2^p$, and the hierarchy is the shaded part with the levels $0$, $1$ and $2$. The levels below $2$ can still be different.
:::

Many results of the later chapters have the form "if this happens, then the hierarchy stops". Chapter 6 proves that the hierarchy stops at level $2$ if $\mathrm{SAT}$ has circuits of polynomial size. Most researchers believe that the hierarchy does not stop. So such a result is read as evidence that the assumption is false.

::: check chk:phie-levels
1. Write the set of the pairs $\langle G, k \rangle$ with $\alpha(G) = k$ in the form @eq:phie-sigma. Which level does the form give?
2. Why does Part 1 of @prop:phie-rules need that $1^{\ell_i(x)}$ can be computed? Give a function $\ell$ for which the cut words are useless.
3. Suppose that $\Pi_3^p \subseteq \Sigma_3^p$. Which classes are then equal?
:::
