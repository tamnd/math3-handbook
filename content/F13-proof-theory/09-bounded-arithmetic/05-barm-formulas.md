---
title: Quantifiers with short bounds
---

Is 99999 a composite number? If somebody gives you the numbers 123 and 813, you multiply them and you know the answer. To find 123 without help is harder. This is the picture of NP: a yes has a short witness, and it is easy to check. In this section we write such conditions as formulas, and we count quantifiers to see how hard a condition can be.

## The language

From now on our language has a sign for each definition in $\mathcal{C}$ of @def:barm-bounded-recursion. So there is a sign for each basic function, and when we have the signs of $g$, $h$ and $k$, there is a sign for the function that comes from them. The two relation signs are $=$ and $\le$, and $x < y$ means $\neg \, y \le x$. By the theorem of Cobham there are signs for $+$, for $\cdot$ and for the remainder $\mathrm{rem}(x, y)$ of $x$ by $y$, with $\mathrm{rem}(x, 0) = x$. The value of each term is a function in $\mathsf{FP}$, since $\mathsf{FP}$ is closed under composition.

This language is large. What is easy to compute needs no quantifiers in it. The graph $y = f(x)$ of *each* function in $\mathsf{FP}$ is an atomic formula. An open formula, that is a formula without quantifiers, defines a set in P, by part 2 of @cor:barm-tools. And each set in P is defined by an open formula $f(x) = \bar{1}$.

## Counting bounded quantifiers

What remains are the quantifiers. A quantifier without a bound can ask for a witness of any length, and then no program can go through all candidates. So we allow only bounds that are terms.

::: definition def:barm-sigma-b (The classes $\Sigma^b_i$ and $\Pi^b_i$) {lean="none: Mathlib has no classes of bounded formulas for this language"}
The formulas in $\Sigma^b_0 = \Pi^b_0$ are the open formulas. For $i \ge 0$:

1. a formula is in $\Sigma^b_{i + 1}$ if it is in $\Sigma^b_i$ or in $\Pi^b_i$, or if it is $\exists y \le t \; B$ with $B$ in $\Pi^b_i$;
2. a formula is in $\Pi^b_{i + 1}$ if it is in $\Sigma^b_i$ or in $\Pi^b_i$, or if it is $\forall y \le t \; B$ with $B$ in $\Sigma^b_i$.

Here $t$ is a term in which $y$ does not occur. As usual $\exists y \le t \, B$ means $\exists y \, (y \le t \wedge B)$, and $\forall y \le t \, B$ means $\forall y \, (y \le t \rightarrow B)$.
:::

So $\Sigma^b_1$ has at most one quantifier, $\Sigma^b_2$ has at most two, and the kinds alternate. If we push a negation inside, $\neg A$ is in $\Pi^b_i$ exactly if $A$ is in $\Sigma^b_i$.

::: example ex:barm-composite (Composite numbers and roots)
The number $x$ is composite if it has a divisor other than 1 and $x$. This is the $\Sigma^b_1$ formula
$$ \exists y \le x \; \bigl( \bar{1} < y \; \wedge \; y < x \; \wedge \; \mathrm{rem}(x, y) = 0 \bigr) . $$ {#eq:barm-composite}
For $x = 99999$ the number 123 is a witness, since $99999 = 123 \cdot 813$. The square root of $x$ gives another $\Sigma^b_1$ formula:
$$ A(x) \; := \; \exists y \le x \;\, R(x, y) , \qquad R(x, y) \; := \; y \cdot y \le x \; \wedge \; x < S(y) \cdot S(y) . $$ {#eq:barm-root}
Here every $x$ has a witness, and exactly one. For 99999 it is 316, since $316^2 = 99856$ and $317^2 = 100489$.
:::

::: remark rem:barm-buss-language (The language of Buss)
S. Buss works with few signs: $0$, $S$, $+$, $\cdot$, $\lfloor x / 2 \rfloor$, $|x|$, $\#$ and $\le$. There a graph such as $y = \mathrm{rem}(x, z)$ needs a formula with quantifiers. For this reason he has a second kind of quantifier, with a bound of the form $|t|$. It runs over at most $|t| + 1$ numbers, and one does not count it. We do not need this kind: by part 3 of @cor:barm-tools the truth of $\exists u \le |t| \, B$ with an open $B$ is computed by a function that has a sign.

As sets of formulas our classes are larger, since our terms can say more. But for $i \ge 1$ the sets of numbers that one can define are the same in both languages [@buss1998fragments, Sections 1.3.3 and 3.2]. For $i = 0$ we claim nothing about his language.
:::

## The sets in NP

A set $A$ of numbers is in NP if the set of the binary words of its members is in NP (@def:pnp-np). So there are a machine $V$ that works in polynomial time and a polynomial $p$ such that $x \in A$ exactly if $V$ accepts $x$ with some word $v$ of at most $p(|x|)$ symbols.

::: theorem thm:barm-np ($\Sigma^b_1$ is NP) {lean="none: Mathlib has no classes defined by time"}
The sets that are defined by a $\Sigma^b_1$ formula with one free variable are the sets of numbers in $\mathrm{NP}$.
:::

::: proof
*From a formula to a machine.* An open formula defines a set in P, and such a set is in NP. Now let the formula be $\exists y \le t(x) \, B(x, y)$ with an open $B$. The machine $V$ gets $x$ and a word $v$. It checks that $v$ is the binary word of a number $y$, that $y \le t(x)$, and that $B(x, y)$ is true. This takes polynomial time. The word of a number $y \le t(x)$ has at most $|t(x)|$ symbols, and this is at most a polynomial in $|x|$, since the value of $t$ is a function in $\mathsf{FP}$.

*From a machine to a formula.* Let $V$ and $p$ belong to $A$. A word $v$ can begin with 0, so it is not always the binary word of a number. We put a 1 in front. Then $1v$ is the binary word of a number $y \ge 1$, and each number $y \ge 1$ comes from exactly one $v$. Let $f(x, y)$ be 1 if $y \ge 1$ and $V$ accepts $x$ with the word $v$ of $y$, and 0 otherwise. This function is in $\mathsf{FP}$, so it has a sign. If $v$ has at most $p(|x|)$ symbols, then $y$ has at most $p(|x|) + 1$ digits. By @prop:barm-growth there is a term $t(x)$ that is larger than all such numbers. If on the other hand $y \le t(x)$, then $v$ can be longer than $p(|x|)$. So we also ask that $|y| \le p(|x|) + 1$, and this is an open formula. Then
$$ x \in A \quad \text{if and only if} \quad \exists y \le t(x) \; \bigl( f(x, y) = \bar{1} \wedge |y| \le p(|x|) + \bar{1} \bigr) . $$
:::

So @eq:barm-composite puts the composite numbers in NP. In fact they are in P, by the test of M. Agrawal, N. Kayal and N. Saxena [@agrawal2004], but the formula does not show this. It gives an upper bound only.

The next classes behave in the same way. The polynomial hierarchy has levels $\Sigma_i^p$ and $\Pi_i^p$, with $i$ alternating quantifiers over words of polynomial length before a set in P (@def:phie-hierarchy). With the coding of the proof, a formula in $\Sigma^b_i$ with one free variable defines a set in $\Sigma_i^p$, and all these sets are defined in this way, for each $i \ge 1$. This link between bounded quantifiers and the hierarchy goes back to L. Stockmeyer and C. Wrathall [@stockmeyer1976; @wrathall1976]. @fig:barm-formulas puts the two ladders side by side.

::: figure fig:barm-formulas {fig=f13-barm-formulas width=0.95}
The classes of formulas on the left, and the sets that they define on the right. A line upward means that the lower class is contained in the upper one. It is not known whether any of the inclusions on the right is proper.
:::

So a question on P and NP becomes one on formulas: is each $\Sigma^b_1$ formula equivalent to an open one? In the next section we ask a similar question on proofs.

::: check chk:barm-formulas

1. In which class is $\exists y \le x \, \forall z \le y \; \mathrm{rem}(x, z + \bar{2}) \ne 0$, and in which class is its negation?
2. Why does the proof of @thm:barm-np put a 1 in front of $v$?
3. Write "$x$ is a sum of two squares" as a $\Sigma^b_1$ formula with one quantifier. The remainder and the square root have signs.
:::
