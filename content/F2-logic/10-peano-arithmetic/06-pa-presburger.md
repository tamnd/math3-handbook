---
title: Presburger arithmetic
---

Leave out multiplication, and the picture changes. The theory of the natural numbers with addition has a simple set of axioms that decides each sentence. Chapter 9 stated its elimination of quantifiers and described its definable sets (@prop:dfn-presburger-periodic). This section gives the axioms and draws the consequences.

::: definition def:pa-presburger (Presburger arithmetic)
Let $\mathcal{L}_+ = \{0, S, +, <\}$. **Presburger arithmetic** $\mathsf{Pr}$ is the set of $\mathcal{L}_+$-sentences that consists of the axioms Q1 to Q5 and Q8 of @def:pa-robinson, and the induction axioms $\mathrm{I}_\varphi$ for all formulas $\varphi$ of $\mathcal{L}_+$.
:::

The structure $\mathfrak{N}_+ = (\mathbb{N}, 0, S, +, <)$ is a model of $\mathsf{Pr}$. The proofs of parts 1 to 3 of @prop:pa-add-commutative and parts 1 to 4 of @prop:pa-order use only these axioms. So $\mathsf{Pr}$ proves these laws, and with them division by each standard number $\bar{m}$, by the proof of @prop:pa-division with $y \cdot q$ replaced by the sum of $m$ copies of $q$.

::: theorem thm:pa-presburger-complete (Presburger's theorem, stated)
$\mathsf{Pr}$ is complete, so $\operatorname{Cn}(\mathsf{Pr}) = \operatorname{Th}(\mathfrak{N}_+)$. There is a program that decides, for each sentence $\sigma$ of $\mathcal{L}_+$, whether $\mathfrak{N}_+ \models \sigma$.
:::

The theorem goes back to M. Presburger, who proved it by an elimination of quantifiers [@presburger1929]. The method is the one of @sec:dfn-quantifier-elimination. One adds the congruences $x \equiv_m y$ for $m \geq 2$, each defined in $\mathsf{Pr}$ by $\exists z \, (x = y + m z \vee y = x + m z)$, where $m z$ is a sum of $m$ terms $z$. Then each formula is equivalent in $\mathsf{Pr}$ to a formula with no quantifiers. A sentence with no quantifiers compares numerals, and $\mathsf{Pr}$ decides it as in @prop:pa-numerals. The elimination is a program, so it gives the decision method. Completeness also gives one: the axioms of $\mathsf{Pr}$ can be listed, so @rem:dfn-complete-decidable applies.

For instance, the sentence $\forall x \, \exists y \, (x = y + y \vee x = S(y + y))$ is true in $\mathfrak{N}_+$. So $\mathsf{Pr}$ proves it, and each model of $\mathsf{Pr}$ satisfies it. In each nonstandard model of $\mathsf{Pr}$ each element is even or odd.

The proof of @thm:pa-order-type used only the laws of addition, the order and division by $\bar{2}$. So it applies to $\mathsf{Pr}$: a countable nonstandard model of $\mathsf{Pr}$ has the order type $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ as well.

## Multiplication is not definable

The definable subsets of $\mathbb{N}$ in $\mathfrak{N}_+$ are the sets that are periodic from some point on (@prop:dfn-presburger-periodic). @fig:pa-presburger-sets shows some of them. This is a strong restriction, and it excludes multiplication.

::: figure fig:pa-presburger-sets {fig=f2-pa-presburger-sets width=0.95}
Subsets of $\{0, 1, \dots, 29\}$, one per row, with the members drawn as filled squares. The first three rows are the even numbers, the numbers that leave remainder $1$ or $2$ when divided by $5$, and a finite set together with all numbers from $20$ on. Each is periodic from some point on, so it is definable in $\mathfrak{N}_+$. The squares are not: the gaps between them grow.
:::

::: proposition prop:pa-mul-not-definable (Multiplication is not definable from addition)
No formula $\varphi(x, y, z)$ of $\mathcal{L}_+$ defines the set $\{ (x, y, z) \in \mathbb{N}^3 : x \cdot y = z \}$ in $\mathfrak{N}_+$.
:::

::: proof
Assume that $\varphi$ does. Then $\exists x \, \varphi(x, x, z)$ defines the set of squares $\{0, 1, 4, 9, \dots\}$. Assume that it is periodic from $N$ with period $p$. Take $n \geq \max(N, p)$. Then $n^2 \geq N$ and $n^2$ is a square, so $n^2 + p$ is a square. But $n^2 < n^2 + p < n^2 + 2n + 1 = (n + 1)^2$, so it is not. This contradicts @prop:dfn-presburger-periodic.
:::

::: lean prop:pa-mul-not-definable
:::

So $\mathfrak{N}_+$ is a weaker structure than $\mathfrak{N}$. With multiplication added, the definable sets include the primes, the powers of $2$, and as Chapter 11 shows, each set that a program can list. The price is completeness. $\operatorname{Th}(\mathfrak{N})$ is not decidable, and no set of axioms that a program can list decides each sentence of $\mathcal{L}_A$. Chapter 11 states these theorems.

::: check chk:pa-presburger
1. Is the set $\{ x : x \equiv_3 1 \}$ definable in $\mathfrak{N}_+$? Give a formula of $\mathcal{L}_+$.
2. Is the set of prime numbers definable in $\mathfrak{N}_+$? Use @prop:dfn-presburger-periodic.
3. Why does the proof of @prop:pa-mul-not-definable need $n \geq p$?
:::
