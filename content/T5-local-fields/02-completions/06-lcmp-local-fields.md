---
title: Local fields
---

## Finitely many digits

$\mathbb{Z}_p$ is compact. T2 proved it by the choice of digits: infinitely many numbers have the same first digit, infinitely many of these have the same second digit, and so on. The proof needs that there are finitely many digits. In $\mathbb{C}[[t]]$ it stops at the first step, and the constants $1, 2, 3, \ldots$ have no convergent subsequence. Their mutual distances are all equal to 1. @fig:lcmp-compact shows the two cases.

::: figure fig:lcmp-compact {fig=t5-lcmp-compact width=0.95}
(a) The residue field has $q = 3$ elements. The three discs of radius $\lvert \pi \rvert$ cover $\mathcal{O}_K$, and so do the nine discs of radius $\lvert \pi \rvert^2$. (b) The residue field is infinite. The discs of radius $\lvert \pi \rvert$ are an infinite cover by disjoint open sets, and no disc can be left out.
:::

The theorem says that compactness holds under three conditions, and that all of them are needed.

::: theorem thm:lcmp-locally-compact (Locally compact fields)
Let $K$ be a field with a nontrivial nonarchimedean absolute value. The following are equivalent.

1. $K$ is locally compact.
2. $\mathcal{O}_K$ is compact.
3. $K$ is complete, its valuation is discrete, and its residue field is finite.
:::

::: proof
The plan: from 1 to 2 we enlarge a small compact disc by a multiplication. From 2 to 3 we test $\mathcal{O}_K$ with one sequence, one cover and one continuous function. From 3 to 1 we count digits.

*From 1 to 2.* The point 0 has a compact set $C$ and an open set $U$ with $0 \in U \subseteq C$. So $C$ contains a disc of the $x$ with $\lvert x \rvert \leq r$ for some $r > 0$. The absolute value is nontrivial, so there is $a \neq 0$ with $\lvert a \rvert \leq r$. Then $a\mathcal{O}_K$ is a closed subset of the compact set $C$, so it is compact. Multiplication by $a^{-1}$ is a homeomorphism of $K$ and takes $a\mathcal{O}_K$ to $\mathcal{O}_K$.

*From 2 to 3, completeness.* A Cauchy sequence in $K$ is bounded. Since the absolute value is nontrivial, there is $b \in K^\times$ with $\lvert b \rvert$ larger than the bound. So the sequence lies in the compact set $b\mathcal{O}_K$ and has a convergent subsequence. A Cauchy sequence with a convergent subsequence converges.

*The residue field.* The classes $a + \mathfrak{m}_K$ in $\mathcal{O}_K$ are open and disjoint, and they cover $\mathcal{O}_K$. A compact set has only finitely many of them, so $k$ is finite.

*The valuation.* The set $\mathfrak{m}_K$ is closed in $\mathcal{O}_K$, so it is compact. The function $\lvert x \rvert$ is continuous and has a largest value on $\mathfrak{m}_K$, at $\pi$ say. Then $\lvert \pi \rvert < 1$, and $\pi \neq 0$ since the absolute value is nontrivial. Let $y \in K^\times$ and choose $n \in \mathbb{Z}$ with $\lvert \pi \rvert^{n + 1} < \lvert y \rvert \leq \lvert \pi \rvert^n$. Then $\lvert \pi \rvert < \lvert y\pi^{-n} \rvert \leq 1$. By the choice of $\pi$ the element $y\pi^{-n}$ is not in $\mathfrak{m}_K$, so its absolute value is 1. Hence $\lvert y \rvert = \lvert \pi \rvert^n$, and the valuation is discrete.

*From 3 to 1.* Let $S$ be a finite set of representatives with $0 \in S$. By @thm:lcmp-expansion each element of $\mathcal{O}_K$ is congruent modulo $\pi^n$ to one of the finitely many sums $s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1}$ with $s_i \in S$. So for each $n$ finitely many discs of radius $\lvert \pi \rvert^n$ cover $\mathcal{O}_K$, and $\mathcal{O}_K$ is [[totally-bounded|totally bounded]]. It is closed in the complete space $K$, so it is compact (@cor:cpt-closed-totally-bounded). Each $x \in K$ lies in the set $x + \mathcal{O}_K$, which is open and compact.
:::

::: lean thm:lcmp-locally-compact
:::

::: definition def:lcmp-local-field (Local field)
A **local field** is a field $K$ with a nontrivial nonarchimedean absolute value that satisfies the conditions of @thm:lcmp-locally-compact. So $K$ is complete, with a discrete valuation and a finite residue field. Equivalent absolute values give the same local field.
:::

::: lean def:lcmp-local-field
:::

$\mathbb{Q}_p$ is a local field, and so is $\mathbb{F}_q((t))$ for each finite field $\mathbb{F}_q$, by @prop:lcmp-laurent-field. The completion of $\mathbb{F}_3(t)$ in @ex:lcmp-f9 is one, with nine elements in its residue field. The field $\mathbb{C}((t))$ is not a local field, although it is complete with a discrete valuation.

The step from 1 to 2 and the proof of completeness work for an archimedean absolute value too, with the disc $\lvert x \rvert \leq 1$ in place of $\mathcal{O}_K$. By @thm:labs-archimedean a locally compact field with such an absolute value is $\mathbb{R}$ or $\mathbb{C}$. We call these two the *archimedean local fields*.

::: example ex:lcmp-not-local ($\mathbb{Q}$ with two absolute values)
With the 5-adic absolute value $\mathbb{Q}$ has a discrete valuation and the finite residue field $\mathbb{F}_5$, but it is not complete. So it is not locally compact. A sequence that shows it: let $x_n$ be the integer with $0 \leq x_n < 5^n$, $x_n \equiv 2 \pmod 5$ and $x_n^2 \equiv -1 \pmod{5^n}$. A limit in $\mathbb{Q}$ of a subsequence would be a rational square root of $-1$.

With the trivial absolute value $\mathbb{Q}$ is a discrete space: the disc of radius $\frac12$ around $x$ is $\{x\}$. This set is open and compact. So $\mathbb{Q}$ is locally compact, but the residue field is $\mathbb{Q}$, which is infinite, and the valuation is not discrete in our sense, since the value group is $\{1\}$. The theorem needs the word "nontrivial".
:::

Compactness turns infinitely many congruences into one equation.

::: corollary cor:lcmp-congruences (Solutions modulo all powers) {lean="none: the proof is long and is left to a later pass"}
Let $K$ be a local field and let $g_1, \ldots, g_r$ be polynomials in $m$ variables with coefficients in $\mathcal{O}_K$. They have a common zero in $\mathcal{O}_K^m$ exactly when for each $n \geq 1$ they have a common zero in $(\mathcal{O}_K/\pi^n\mathcal{O}_K)^m$.
:::

::: proof
A zero in $\mathcal{O}_K^m$ gives zeros modulo each $\pi^n$. Conversely let $x_n \in \mathcal{O}_K^m$ be a zero modulo $\pi^n$. The product $\mathcal{O}_K^m$ is compact (@thm:tcpt-finite-product), so a subsequence converges to a point $x$. The polynomials are continuous and $\lvert g_i(x_n) \rvert \leq \lvert \pi \rvert^n$, so $g_i(x) = 0$ for all $i$.
:::

## The normalized absolute value

Equivalent absolute values belong to one local field, and we want to choose one of them. The residue field offers the choice.

::: definition def:lcmp-normalized (Normalized absolute value)
Let $K$ be a local field whose residue field has $q$ elements. The **normalized absolute value** of $K$ is
$$ \lvert x \rvert_K = q^{-v_K(x)} \quad (x \neq 0) , \qquad \lvert 0 \rvert_K = 0 . $$ {#eq:lcmp-normalized}
:::

::: lean def:lcmp-normalized
:::

For $\mathbb{Q}_p$ it is the usual $\lvert x \rvert_p$, with $\lvert p \rvert_p = \frac1p$. In $\mathbb{F}_q((t))$ we have $\lvert t \rvert_K = \frac1q$. In the completion of $\mathbb{F}_3(t)$ at $P = t^2 + 1$ we have $\lvert P \rvert_K = \frac19$. This is the choice for which the product formula of $\mathbb{F}_q(t)$ holds without exponents (@prop:labs-product-formula). It also counts classes: for $x \in \mathcal{O}_K$ with $x \neq 0$ the number $\lvert x \rvert_K^{-1}$ is the index of $x\mathcal{O}_K$ in $\mathcal{O}_K$ (@exr:lcmp-index).

::: check chk:lcmp-local-fields
1. Which of these fields are locally compact: the completion of $\mathbb{F}_5(t)$ at infinity, the completion of $\mathbb{Q}(t)$ at $t$, the field $\mathbb{F}_5(t)$ with the absolute value of the place $t$?
2. Where does the step from 1 to 2 in the proof use that the absolute value is nontrivial?
3. Find $\lvert 50 \rvert_K$ for $K = \mathbb{Q}_5$ and $\lvert t^3 - t \rvert_K$ for $K = \mathbb{F}_3((t))$.
:::
