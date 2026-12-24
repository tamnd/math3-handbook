---
title: How many Liouville numbers there are
---

Liouville's constant is one number. In this section $\mathcal{L}$ is the set of all Liouville numbers. Is it large or small? Baire's theorem and Lebesgue's measure give opposite answers.

For $n \geq 1$ let
$$ U_n = \bigcup_{q \geq 2}\ \bigcup_{p \in \mathbb{Z}}\Bigl(\frac pq - \frac1{q^n}, \frac pq + \frac1{q^n}\Bigr) \setminus \Bigl\{\frac pq\Bigr\} . $$ {#eq:dliu-open-sets}
By the definition, $\mathcal{L} = \bigcap_{n \geq 1}U_n$. The sets become smaller when $n$ grows, $U_{n+1} \subseteq U_n$. @fig:dliu-covering shows how fast the intervals shrink.

::: figure fig:dliu-covering {fig=t8-dliu-covering width=0.95}
The intervals with the radius $q^{-n}$ around the fractions $p/q$ in $[0, 1]$ with $2 \leq q \leq 8$, for $n = 3$ and $n = 4$. Together they cover the lengths $0.792$ and $0.338$.
:::

::: theorem thm:dliu-residual-null (Large for Baire, small for Lebesgue) {lean="none: Mathlib has both halves, as eventually_residual_liouville and volume_setOfPred_liouville"}
The set $\mathcal{L}$ is residual in $\mathbb{R}$, and it has Lebesgue measure zero.
:::

A [[residual-set]] contains a countable intersection of dense open sets. The complement of $\mathcal{L}$ is therefore meagre, but almost every number is in it.

::: proof
Each $U_n$ is open. Each fraction can be written with a denominator $q \geq 2$, because $p/1 = 2p/2$. So all points near a given fraction, except the fraction itself, are in $U_n$. The fractions are dense, and hence $U_n$ is dense. By @prop:baire-residual-dense-open the set $\bigcap U_n = \mathcal{L}$ is residual.

For the measure let $n \geq 4$ and $x \in \mathcal{L} \cap [0, 1]$. There are $q \geq 2$ and $p$ with $\lvert x - p/q\rvert < q^{-n} \leq 1/q$. Then $-1 < p < q + 1$, so $p$ is one of the $q + 1$ numbers $0, \dots, q$. These intervals have the length $2q^{-n}$. So they cover $\mathcal{L} \cap [0, 1]$ with the total length
$$ \sum_{q=2}^{\infty}2(q+1)q^{-n} \leq 3\sum_{q=2}^{\infty}q^{1-n} \leq 3 \cdot 2^{2-n} . $$ {#eq:dliu-cover-sum}
We used $q + 1 \leq \frac32q$, and for $t \geq 3$ the bound
$$ \sum_{q=2}^{\infty}q^{-t} \leq 2^{-t} + \int_2^{\infty}\frac{dx}{x^t} = 2^{-t} + \frac{2^{1-t}}{t-1} \leq 2^{1-t} . $$ {#eq:dliu-tail}
The right side of @eq:dliu-cover-sum tends to $0$ for $n \to \infty$. So $\mathcal{L} \cap [0, 1]$ has measure zero. If $x \in \mathcal{L}$ and $k \in \mathbb{Z}$, then $x + k \in \mathcal{L}$ with the fractions $p/q + k$. So $\mathcal{L}$ is a countable union of translates of $\mathcal{L} \cap [0, 1]$, and it has measure zero.
:::

In @fig:dliu-baire the length shrinks, but each $U_n$ comes near every point. The same covers give more. The Hausdorff dimension of N6 measures a set of measure zero on a finer scale (@def:haus-dimension).

::: figure fig:dliu-baire {fig=t8-dliu-baire width=0.95}
The parts of $U_3$, $U_4$ and $U_6$ in $[0, 1]$ from the denominators $q \leq 30$. Each full set $U_n$ is open and dense, but the drawn parts have the lengths $0.821$, $0.344$ and $0.070$.
:::

::: theorem thm:dliu-dimension-zero (Dimension zero) {lean="none: Mathlib has dimH, but not this statement"}
The set $\mathcal{L}$ has Hausdorff dimension zero.
:::

::: proof
Let $s > 0$. For $n$ with $ns \geq 4$ use the intervals from the last proof. They cover $\mathcal{L} \cap [0, 1]$, and their diameters are at most $2 \cdot 2^{-n}$, which tends to $0$. By @eq:dliu-tail with $t = ns - 1$,
$$ \sum_{q=2}^{\infty}(q+1)\bigl(2q^{-n}\bigr)^s \leq \tfrac32 \cdot 2^s\sum_{q=2}^{\infty}q^{1-ns} \leq \tfrac32 \cdot 2^s \cdot 2^{2-ns} \longrightarrow 0 \qquad (n \to \infty) . $$
By @def:haus-measure, $\mathcal{H}^s(\mathcal{L} \cap [0, 1]) = 0$. This holds for each $s > 0$, so the dimension of $\mathcal{L} \cap [0, 1]$ is $0$. The countably many translates that make up $\mathcal{L}$ have the same dimension, and @prop:haus-countable-stability gives $\dim_H\mathcal{L} = 0$.
:::

So by covers $\mathcal{L}$ is as small as a countable set. It is not countable, because it is residual, and a countable set is meagre. @exr:dliu-tree gives a direct proof.

## Sums of two Liouville numbers

A set that is large for Baire meets each of its mirror images. This has a consequence that sounds impossible for a set of dimension zero.

::: theorem thm:dliu-erdos (Erdős) {lean="none: not in Mathlib"}
Every real number is the sum of two Liouville numbers.
:::

::: proof
Let $x \in \mathbb{R}$. The map $t \mapsto x - t$ is a homeomorphism of $\mathbb{R}$. It sends dense open sets to dense open sets, so it sends $\mathcal{L}$ to a residual set $x - \mathcal{L}$. The intersection of two residual sets is residual, and by @cor:baire-category it is not empty. Take $u \in \mathcal{L} \cap (x - \mathcal{L})$. Then $u$ and $v = x - u$ are Liouville numbers, and $u + v = x$.
:::

The number $x$ may be rational. The proof finds no pair. For a number with a known decimal expansion we can often write one down.

::: example ex:dliu-third (One third as a sum)
We split the digits of $\frac13 = 0.333\dots$ into blocks. The digit in the place $i$ goes to $u$ if $(2k-1)! \leq i < (2k)!$ for some $k \geq 1$. It goes to $v$ if $(2k)! \leq i < (2k+1)!$ for some $k \geq 1$. All other digits of $u$ and $v$ are $0$:
$$ u = 0.30000333333333333333333000\dots, \qquad v = 0.03333000000000000000000333\dots $$
Each place belongs to exactly one block, so $u + v = \frac13$.

To see that $u$ is a Liouville number, cut it after the place $N = (2k)! - 1$, and let $q = 10^N$. The next digit $3$ is in the place $(2k+1)!$, so
$$ 0 < u - \frac pq < 10^{1 - (2k+1)!} \leq q^{-2k}, \qquad\text{because}\quad (2k+1)! - 1 \geq 2k\bigl((2k)! - 1\bigr) . $$
Here $k$ is as large as we want. For $v$ cut after the place $(2k+1)! - 1$. The next digit $3$ is in the place $(2k+2)!$, and the error is below $q^{-(2k+1)}$.
:::

::: pitfall pit:dliu-generic
"Almost every number" and "every number in a residual set" are different statements. Almost every number is not a Liouville number, but a residual set of numbers consists of Liouville numbers.
:::

::: check chk:dliu-set
1. Why does the definition of $U_n$ remove the center $p/q$ from each interval?
2. Show that $\mathcal{L}$ contains no interval. Give two reasons.
3. Is every real number the sum of three Liouville numbers? Is every real number the difference of two?
:::
